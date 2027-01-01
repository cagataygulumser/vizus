#!/usr/bin/env python3
"""Yazı kapakları: her konu için yazısız 3B sahne (Blender/Cycles, `pip install bpy`).

  python3 kaynak/yazilar/kapak.py <geçici klasör> [ad ...]
      img/yazilar/kapak/ altına <ad>.webp (1280), <ad>-k.webp (640), <ad>.jpg (1200x630, paylaşım) yazar.
      TASLAK=1: küçük ve hızlı, yalnız geçici klasöre.
  VIZUS_CIHAZ=<glb klasörü>   cihaz modelleri (proje dosyaları, depoda değil)

Sahne adı = yazilar.json'daki `kapak_ad`. Ölçü birimi cm. Optik çizimler hesaplanır, göz kararı değildir.
"""
import math, os, random, sys
import bpy
from mathutils import Vector, Matrix

CIHAZ = os.environ.get('VIZUS_CIHAZ', '/mnt/project-files/duet/cihazlar-30-uygulama/modeller-duzeltilmis')
TASLAK = bool(os.environ.get('TASLAK'))
S = {}


def sahne(f):
    S[f.__name__.replace('_', '-')] = f
    return f


# ---------- malzeme ----------
def renk(h):
    h = h.lstrip('#')
    return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)


def mal(r, pur=.35, metal=0, parla=0, kat=0):
    m = bpy.data.materials.new('m'); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']; i = p.inputs
    i['Base Color'].default_value = renk(r); i['Roughness'].default_value = pur; i['Metallic'].default_value = metal
    i['Coat Weight'].default_value = kat
    if parla:
        i['Emission Color'].default_value = renk(r); i['Emission Strength'].default_value = parla
    return m


def cam_mal(r='#dcebff', n=1.5, golge=.86, pur=0):
    """Cam. Gölgesi kara çıkmasın diye gölge ışınına yarı saydam davranır."""
    m = bpy.data.materials.new('cam'); m.use_nodes = True; t = m.node_tree; N = t.nodes; p = N['Principled BSDF']; i = p.inputs
    i['Base Color'].default_value = renk(r); i['Roughness'].default_value = pur; i['Transmission Weight'].default_value = 1; i['IOR'].default_value = n
    s = N.new('ShaderNodeBsdfTransparent'); c = renk(r); s.inputs[0].default_value = tuple(x * golge for x in c[:3]) + (1,)
    l = N.new('ShaderNodeLightPath'); x = N.new('ShaderNodeMixShader')
    t.links.new(l.outputs['Is Shadow Ray'], x.inputs[0]); t.links.new(p.outputs[0], x.inputs[1]); t.links.new(s.outputs[0], x.inputs[2])
    t.links.new(x.outputs[0], N['Material Output'].inputs[0])
    return m


def isik_mal(r, guc=1.0, ort=1.0):
    m = bpy.data.materials.new('isik'); m.use_nodes = True; t = m.node_tree; N = t.nodes
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = renk(r); e.inputs[1].default_value = guc
    s = N.new('ShaderNodeBsdfTransparent'); x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = ort
    t.links.new(s.outputs[0], x.inputs[1]); t.links.new(e.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], N['Material Output'].inputs[0])
    return m


# ---------- biçim ----------
def nesne(ad, v, f, m, duz=False):
    d = bpy.data.meshes.new(ad); d.from_pydata(v, [], f); d.update(); o = bpy.data.objects.new(ad, d)
    bpy.context.scene.collection.objects.link(o); d.materials.append(m)
    if not duz:
        d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
        e = o.modifiers.new('k', 'EDGE_SPLIT'); e.split_angle = math.radians(32)
    return o


def don(prof, m, n=160, kapali=True):
    """(yarıçap, y) kesitini Y ekseni çevresinde döndürür; cam yüzü kameraya (-Y) bakar."""
    v, f, hal = [], [], []
    for r, y in prof:
        if abs(r) < 1e-6:
            hal.append([len(v)] * n); v.append((0, y, 0))
        else:
            hal.append(list(range(len(v), len(v) + n))); v += [(r * math.cos(2 * math.pi * k / n), y, r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    c = len(prof)
    for a in range(c if kapali and abs(prof[0][0]) > 1e-6 else c - 1):
        p, q = hal[a], hal[(a + 1) % c]
        for k in range(n):
            g = []
            for x in (p[k], q[k], q[(k + 1) % n], p[(k + 1) % n]):
                if x not in g: g.append(x)
            if len(g) > 2: f.append(g)
    o = nesne('don', v, f, m)
    bpy.context.view_layer.objects.active = o
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    return o


def mercek(cap, mk, r1, r2, m, n=40):
    """r1 ön (kameraya bakan), r2 arka yüz yarıçapı; merkez -Y yönünde kalan işaretli: + dışbükey ön / içbükey arka."""
    R = cap / 2; seh = lambda r, x: 0 if not r else math.copysign(abs(r) - math.sqrt(r * r - x * x), r)
    on = [(R * k / n, seh(r1, R * k / n)) for k in range(n + 1)]
    ar = [(R * k / n, mk + seh(r2, R * k / n)) for k in range(n, -1, -1)]
    return don(on + ar, m, kapali=False)


def kenar(cap, mk, r1, r2, m=None):
    """Camın buzlu kenarı: kalınlık gözle okunsun."""
    R = cap / 2 + .004; seh = lambda r: math.copysign(abs(r) - math.sqrt(r * r - R * R), r)
    return don([(R, seh(r1)), (R, mk + seh(r2))], m or mal('#f4f9ff', .55, parla=.12), kapali=False)


def yarim_cam(R, r1, r2, mk, z, x0=0):
    """Ortadan kesilmiş cam: kesit yüzü kameraya, ön yüzü sola bakar."""
    seh = lambda r, x: r - math.sqrt(r * r - x * x); n = 48; v, f = [], []
    xs = [R * (k / n * 2 - 1) for k in range(n + 1)]
    kes = [(x, seh(r1, abs(x))) for x in xs] + [(x, mk + seh(r2, abs(x))) for x in reversed(xs)]
    c = mal(MAVI, .45, kat=.3); nesne('kesit', [(x0 + y, 0, x + z) for x, y in kes], [[k, k + 1, 2 * n - k, 2 * n + 1 - k] for k in range(n)], c, True)
    M = 48; cm = cam_mal('#d3e5ff'); v = []; f = []                      # arka yarım
    for yz, r0, e in ((0, r1, 0), (1, r2, mk)):
        for k in range(n // 2 + 1):
            q = R * k / (n // 2); v += [(x0 + e + seh(r0, q), q * math.sin(math.pi * a / M) + .002, z + q * math.cos(math.pi * a / M)) for a in range(M + 1)]
    W = M + 1; T = W * (n // 2 + 1)
    for o in (0, T): f += [[o + k * W + a, o + k * W + a + 1, o + (k + 1) * W + a + 1, o + (k + 1) * W + a] for k in range(n // 2) for a in range(M)]
    b = (n // 2) * W; f += [[b + a, b + a + 1, T + b + a + 1, T + b + a] for a in range(M)]
    nesne('yarim', v, f, cm)


def egri(nk, kal, m, kapali=False, yumusak=True, coz=24):
    c = bpy.data.curves.new('e', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = kal; c.bevel_resolution = 8; c.use_fill_caps = True; c.resolution_u = coz
    if yumusak:
        s = c.splines.new('BEZIER'); s.bezier_points.add(len(nk) - 1)
        for b, p in zip(s.bezier_points, nk): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    else:
        s = c.splines.new('POLY'); s.points.add(len(nk) - 1)
        for b, p in zip(s.points, nk): b.co = (*p, 1)
    s.use_cyclic_u = kapali
    o = bpy.data.objects.new('egri', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m)
    return o


cizgi = lambda a, b, kal, m: egri([a, b], kal, m, yumusak=False)


def kutu(b, m, yum=.1, yer=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=yer); o = bpy.context.object; o.scale = b; bpy.ops.object.transform_apply(location=False, scale=True)
    o.data.materials.append(m); e = o.modifiers.new('y', 'BEVEL'); e.width = yum; e.segments = 8; e.limit_method = 'NONE'
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o


def kure(r, yer, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=yer, segments=64, ring_count=32); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def grup(ob, yer=(0, 0, 0), aci=(0, 0, 0), olc=1):
    e = bpy.data.objects.new('grup', None); bpy.context.scene.collection.objects.link(e)
    for o in ob:
        if o.parent is None: o.parent = e
    e.location = yer; e.rotation_euler = [math.radians(a) for a in aci]; e.scale = (olc,) * 3
    return e


def cerceve_bicim(w, h, n=120, us=2.6, alt=.88):
    """Çerçeve cam biçimi: üstte geniş, altta daralan yumuşak biçim (x, z)."""
    p = []
    for k in range(n):
        a = 2 * math.pi * k / n; c, s = math.cos(a), math.sin(a)
        x = math.copysign(abs(c) ** (2 / us), c) * w / 2; z = math.copysign(abs(s) ** (2 / us), s) * h / 2
        p.append((x * (1 - (1 - alt) * (.5 - z / h)), z))
    return p


def levha(bic, kal, m, kavis=0.0, mx=0, mz=0):
    """Kesilmiş cam: biçim noktaları (x,z), kavisli ince levha."""
    hal = 14; v, f = [], []; n = len(bic); y = lambda x, z: ((x - mx) ** 2 + (z - mz) ** 2) * kavis
    for yz in (0, kal):
        v.append((mx, yz, mz))
        for h in range(1, hal + 1):
            for x, z in bic:
                X, Z = mx + (x - mx) * h / hal, mz + (z - mz) * h / hal; v.append((X, yz + y(X, Z), Z))
    T = 1 + hal * n
    for t in (0, 1):
        o = t * T
        for k in range(n):
            f.append([o, o + 1 + k, o + 1 + (k + 1) % n])
            for h in range(hal - 1):
                a = o + 1 + h * n; f.append([a + k, a + n + k, a + n + (k + 1) % n, a + (k + 1) % n])
    a = 1 + (hal - 1) * n
    for k in range(n): f.append([a + k, T + a + k, T + a + (k + 1) % n, a + (k + 1) % n])
    o = nesne('levha', v, f, m)
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    return o


def gozluk(r='#14305f', camr='#e4f0ff', w=5.0, h=4.1, kop=1.8, sap=True, camlar=True, acik=1.0, cam=None):
    """Ölçülü gözlük: w cam eni, h cam yüksekliği, kop köprü, sap 14 cm. Merkez köprüde, ön yüz -Y."""
    g = mal(r, .22, kat=.6); met = mal('#c9d3e2', .2, 1); ob = []; kal = .17; c = cam or cam_mal(camr)
    for y in (-1, 1):
        mx = y * (kop / 2 + w / 2); bic = [((x if y > 0 else -x) + mx, z) for x, z in cerceve_bicim(w, h)]
        kv = lambda x: .012 * x * x
        ob.append(egri([(x, kv(x), z) for x, z in bic], kal, g, kapali=True, yumusak=False))
        if camlar:
            o = levha([(x, z) for x, z in bic], .16, c, .004, mx, 0); o.location.y = kv(mx) - .1; o.rotation_euler.z = 0; ob.append(o)
        ux = y * (kop / 2 + w); uy = kv(ux); z = h * .27
        if sap:
            ob.append(egri([(ux - y * .05, uy, z), (ux + y * .28, uy + .12, z), (ux + y * .42, uy + .6, z)], .16, g))
            ob.append(kure(.1, (ux + y * .42, uy + .62, z + .15), met))
            ob.append(egri([(ux + y * .42, uy + .55, z), (ux + y * .5 * acik, uy + 5, z), (ux + y * .35 * acik, uy + 9.3, z), (ux + y * .1, uy + 11.6, z - 1.0), (ux - y * .15, uy + 13.4, z - 3.0)], .16, g))
        ob.append(egri([(y * (kop / 2 + .05), .12, -.35), (y * (kop / 2 - .1), .5, -.45)], .05, met)); k = kure(.22, (y * (kop / 2 - .12), .55, -.5), cam_mal('#f4f8ff', 1.3)); k.scale = (.45, .8, 1.5); ob.append(k)
    ob.append(egri([(-kop / 2 - .1, .03, .55), (-kop / 4, .0, .95), (kop / 4, .0, .95), (kop / 2 + .1, .03, .55)], kal * .95, g))
    return grup(ob)


def goz(r=1.2, bakis=(0, 0, 0), yer=(0, 0, 0), iris='#2f7fe0'):
    a0 = math.radians(29); N = 60; sk = mal('#fbfcff', .18, kat=.8)
    ob = [don([(r * math.sin(a0 + (math.pi - a0) * k / N), -r * math.cos(a0 + (math.pi - a0) * k / N)) for k in range(N + 1)], sk, kapali=False)]
    ri = r * math.sin(a0) * 1.04; yi = -r * math.cos(a0) + .1 * r
    im = bpy.data.materials.new('iris'); im.use_nodes = True; t = im.node_tree; L = t.links.new; N_ = t.nodes; p = N_['Principled BSDF']; p.inputs['Roughness'].default_value = .4
    tc = N_.new('ShaderNodeTexCoord'); ss = N_.new('ShaderNodeSeparateXYZ'); at = N_.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; nz = N_.new('ShaderNodeTexNoise'); nz.noise_dimensions = '1D'; nz.inputs['Scale'].default_value = 16; nz.inputs['Detail'].default_value = 5
    cr = N_.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].position = .72; cr.color_ramp.elements[0].color = renk('#124a9c'); cr.color_ramp.elements[1].color = renk('#7db8f7'); e = cr.color_ramp.elements.new(.5); e.color = renk(iris)
    L(tc.outputs['Object'], ss.inputs[0]); L(ss.outputs['X'], at.inputs[0]); L(ss.outputs['Z'], at.inputs[1]); L(at.outputs[0], nz.inputs['W']); L(nz.outputs[0], cr.inputs[0]); L(cr.outputs[0], p.inputs['Base Color'])
    ob.append(don([(ri * .4, yi + .05 * r), (ri, yi)], im, kapali=False)); ob.append(don([(0, yi + .07 * r), (ri * .43, yi + .055 * r)], mal('#050a14', .5), kapali=False))
    ob.append(egri([(ri * .985 * math.cos(x / 32 * math.pi), yi - .012 * r, ri * .985 * math.sin(x / 32 * math.pi)) for x in range(64)], .02 * r, mal('#1b3f7c', .5), kapali=True, yumusak=False))
    rk = .66 * r; ak = math.asin(min(.999, r * math.sin(a0) * 1.0 / rk)); mky = -r * math.cos(a0) + rk * math.cos(ak)
    dis = [(rk * math.sin(ak * k / 30), mky - rk * math.cos(ak * k / 30)) for k in range(31)]; ic = [(x * .97, y + .035 * r) for x, y in reversed(dis)]
    ob.append(don(dis + ic, cam_mal('#ffffff', 1.376, 1), kapali=False))
    return grup(ob, yer, bakis)


def deneme_cami(r, aks=None, acik='#eaf3ff', R=1.9):
    """Deneme camı: boyalı halka, tutamak, aks çizgileri. aks: TABO derecesi (karşıdan, sağdan saat yönünün tersine)."""
    b = mal(r, .3, kat=.5); ob = [egri([(R * math.cos(k / 64 * math.pi), 0, R * math.sin(k / 64 * math.pi)) for k in range(128)], .17, b, kapali=True, yumusak=False), mercek(2 * R, .28, 14, -14, cam_mal(acik))]
    ob[1].location.y = -.1
    t = kutu((.75, .16, 1.0), b, .07, (0, 0, R + .55)); ob.append(t)
    if aks is not None:
        a = math.radians(aks)
        for s in (-1, 1):
            c = Vector((math.cos(a), 0, math.sin(a))) * s; ob.append(cizgi(c * R * .6 + Vector((0, -.2, 0)), c * R * .95 + Vector((0, -.2, 0)), .05, mal('#0c2146', .4)))
    return grup(ob)


def cihaz(ad, boy, yer=(0, 0, 0), aci=(0, 0, 0), yatik=None):
    once = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(CIHAZ, ad + '.glb')); y = [o for o in bpy.data.objects if o not in once]
    kok = [o for o in y if o.parent is None]; bpy.context.view_layer.update()
    k = [o.matrix_world @ Vector(c) for o in y if o.type == 'MESH' for c in o.bound_box]; mn = Vector([min(p[i] for p in k) for i in range(3)]); mx = Vector([max(p[i] for p in k) for i in range(3)])
    ic = grup(kok); ic.location = -Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z if yatik is None else (mn.z + mx.z) / 2)); return grup([ic], yer, aci, boy / max(mx - mn))


# ---------- stüdyo ----------
def studyo(hedef, uzak, yon=0, yuk=14, odak=70, kay=(0, 0), zemin=True, fon='#eff5fe'):
    """Ortak açık zemin, ışık ve kamera. yon/yuk derece; uzak = görüş eninin sahnede kapladığı cm."""
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = renk('#f2f7ff'); bg.inputs[1].default_value = .9
    h = Vector(hedef); d = uzak / (36 / odak); a, e = math.radians(yon), math.radians(yuk)
    cd = bpy.data.cameras.new('c'); cd.lens = odak; cd.shift_x, cd.shift_y = kay; cd.clip_end = 5000; c = bpy.data.objects.new('c', cd); sc.collection.objects.link(c); sc.camera = c
    c.location = h + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * d; c.rotation_euler = (h - c.location).to_track_quat('-Z', 'Y').to_euler()
    u = uzak / 20
    def alan(yer, boy, guc, r):
        l = bpy.data.lights.new('l', 'AREA'); l.size = boy * u; l.energy = guc * u * u; l.color = renk(r)[:3]; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o)
        o.location = h + Vector(yer) * u; o.rotation_euler = (h - o.location).to_track_quat('-Z', 'Y').to_euler()
    alan((-14, -10, 20), 8, 1300, '#ffffff'); alan((16, -6, 12), 14, 420, '#e6f0ff'); alan((0, 18, 16), 14, 300, '#f4f8ff')
    if zemin:
        # dönen fon: zemin arkada yumuşakça duvara döner
        U = uzak; pr = [(-6 * U, 0), (2.2 * U, 0)] + [(2.2 * U + 1.4 * U * math.sin(t / 20 * math.pi / 2), 1.4 * U * (1 - math.cos(t / 20 * math.pi / 2))) for t in range(1, 21)] + [(3.6 * U, 9 * U)]
        v = [(x, y, z) for x in (-9 * U, 9 * U) for y, z in pr]; n = len(pr); nesne('fon', v, [[k, k + 1, n + k + 1, n + k] for k in range(n - 1)], mal(fon, .85))
    sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.samples = 24 if TASLAK else 96; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 40; cy.transmission_bounces = 40; cy.glossy_bounces = 16; cy.transparent_max_bounces = 16
    cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = 0
    sc.render.resolution_x, sc.render.resolution_y = (640, 360) if TASLAK else (1440, 810); sc.render.image_settings.file_format = 'PNG'


AMBER = '#f5a300'; MAVI = '#0a5fd1'; LAC = '#14305f'


# ---------- sahneler ----------
@sahne
def recete():
    """Reçete kâğıdı (iki göz, dört sütun) ve üstünde gözlük."""
    k = [kutu((15, 20, .08), mal('#ffffff', .7), .03, (0, 0, .05))]; g = mal('#c9daf3', .6); b = mal(MAVI, .5); l = mal('#8fb0e0', .6)
    for s, r in ((7.6, b),): k.append(kutu((4.2, .8, .05), r, .02, (-4.3, s, .1)))
    k.append(kutu((6, .42, .05), g, .02, (3.4, 7.75, .1)))
    for y in (4.6, 2.2):
        k.append(kutu((1.3, 1.3, .05), b, .02, (-6, y, .1)))
        for i in range(4): k.append(kutu((2.35, 1.5, .05), g, .02, (-3.6 + i * 2.75, y, .1)))
    for i in range(4): k.append(kutu((1.4, .34, .05), l, .02, (-3.6 + i * 2.75, 6.1, .1)))
    for i, e in enumerate((9, 11, 6)): k.append(kutu((e, .36, .05), g, .02, (-6.6 + e / 2, -6 - i * 1.0, .1)))
    grup(k, (0, 0, 0), (0, 0, 8))
    gozluk().matrix_world = Matrix.Translation((1.8, -4.4, 2.12)) @ Matrix.Rotation(math.radians(-14), 4, 'Z')
    studyo((0.9, -1.0, .3), 38, -10, 50, fon='#dae7fa')


@sahne
def transpoze():
    """Aynı cam, iki yazım: silindir işareti değişir, aks 90 derece döner. Kırmızı halka eksi, mavi halka artı."""
    a = deneme_cami('#d63a3a', 30); b = deneme_cami(MAVI, 120); a.location = (-2.75, 0, 2.1); b.location = (2.75, .0, 2.1)
    studyo((0, 0, 2.35), 15.5, 9, 9)


@sahne
def verteks():
    """Gözlük camının arka yüzü ile kornea arası."""
    goz(1.2, (0, 0, -90), (1.875, 0, 2.52))          # -X'e bakar; kornea tepesi x = 0,57
    yarim_cam(2.5, 12, 8, .22, 2.52, -.95)
    m = mal(AMBER, .4, parla=.25); x1, x2 = -.73, .57; z = 2.52     # 13 mm
    cizgi((x1, -.0, z), (x2, 0, z), .045, m)
    for x in (x1, x2): cizgi((x, 0, z - .42), (x, 0, z + .42), .045, m)
    studyo((.65, 0, 2.4), 12.5, -30, 7)


@sahne
def pd():
    """İki göz bebeği arası, 63 mm; cetvelin sıfırı bir göz bebeğinin altında."""
    for s in (-1, 1): goz(1.2, (0, 0, 0), (s * 3.15, 0, 3.6))
    k = [kutu((11.5, .14, 1.5), mal(MAVI, .3, kat=.5), .06, (.6, -.9, 1.15))]; c = mal('#ffffff', .5)
    for i in range(0, 91, 1):
        h = .5 if i % 10 == 0 else .36 if i % 5 == 0 else .22; k.append(cizgi((-3.15 + i / 10, -.985, 1.84), (-3.15 + i / 10, -.985, 1.84 - h), .016 if i % 10 else .026, c))
    m = mal(AMBER, .4, parla=.3)
    for s in (-1, 1): cizgi((s * 3.15, -1.0, 1.95), (s * 3.15, -1.25, 3.0), .035, m)
    studyo((0, 0, 2.5), 16, 0, 5)


@sahne
def fokometre():
    cihaz('el-fokometresi', 20, (0, 0, 0), (0, 0, -50)); studyo((0, 0, 9.3), 44, 0, 12)


@sahne
def prizma():
    """Işık prizmada tabana doğru sapar (n = 1,523; Snell ile hesaplandı)."""
    h, t = 5.2, 3.4; n = 1.523; A, B, C = Vector((0, 0, h)), Vector((-t / 2, 0, 0)), Vector((t / 2, 0, 0)); d = 1.9
    v = [(p.x, y, p.z) for y in (-d, d) for p in (A, B, C)]; p = nesne('pr', v, [[0, 1, 2], [3, 5, 4], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]], cam_mal('#d3e6ff', n), True)
    e = p.modifiers.new('b', 'BEVEL'); e.width = .07; e.segments = 4
    def kir(i, nr, a, b):
        c = -nr.dot(i); r = a / b; k = 1 - r * r * (1 - c * c); return (r * i + (r * c - math.sqrt(k)) * nr).normalized()
    def kes(o, i, P, Q):
        e = Q - P; dt = i.x * -e.z + e.x * i.z; w = P - o; return o + i * ((w.x * -e.z + e.x * w.z) / dt)
    m = mal(AMBER, .4, parla=1.1); n1 = Vector((B.z - A.z, 0, A.x - B.x)).normalized(); n2 = Vector((A.z - C.z, 0, C.x - A.x)).normalized(); n1 = n1 if n1.x < 0 else -n1; n2 = n2 if n2.x > 0 else -n2
    o = Vector((-16, 0, 3.1)); i = Vector((1, 0, 0)); p1 = kes(o, i, A, B); i2 = kir(i, n1, 1, n); p2 = kes(p1, i2, A, C); i3 = kir(i2, -n2, n, 1)
    son = p2 + i3 * 5.6; cizgi(o, p1, .07, m); cizgi(p1, p2, .07, m); cizgi(p2, son, .07, m)
    k = mal('#9db7dd', .5)
    for q in range(14): cizgi(p2 + Vector((.35 + q * .46, 0, p1.z - p2.z)), p2 + Vector((.35 + q * .46 + .24, 0, p1.z - p2.z)), .03, k)
    studyo((.9, 0, 2.6), 18, 12, 9)


@sahne
def desantrasyon():
    """Yuvarlak ham cam, içindeki çerçeve biçimi ve iki merkez: camın optik merkezi biçim merkezinden buruna doğru kayık."""
    w, h, d = 5.0, 4.1, .42; R = 3.45; z = R + .05
    o = mercek(2 * R, .3, 16, 15, cam_mal('#d3e6ff')); o.location = (0, 0, z)
    bic = [(x + d, zz) for x, zz in cerceve_bicim(w, h)]
    egri([(x, -.0 + (x * x + zz * zz) / 32 - .1, zz + z) for x, zz in bic], .13, mal(LAC, .25, kat=.6), True, False)
    m = mal(AMBER, .4, parla=.5); y = -.12
    for a in ((1, 0), (0, 1)): cizgi((-a[0] * .3, y, z - a[1] * .3), (a[0] * .3, y, z + a[1] * .3), .045, m)
    kure(.1, (d, y, z), mal(LAC, .3))
    studyo((0, 0, z - .1), 17.5, 16, 7)


@sahne
def sferik_esdeger():
    """Torik camın iki odak çizgisi; aradaki daire (en az bulanıklık) sferik eşdeğerin odağı: 2·f1·f2/(f1+f2)."""
    a = 1.9; f1, f2 = 6.0, 11.0; fs = 2 * f1 * f2 / (f1 + f2); z = 2.6; x0 = -5.6
    o = mercek(4.3, .5, 9, -14, cam_mal('#d3e6ff')); o.rotation_euler = (0, 0, math.radians(-90)); o.location = (x0 - .25, 0, z)
    n, K = 96, 120; v = []; son = 13.0
    for k in range(K + 1):
        x = son * k / K; rz, ry = a * (1 - x / f2), a * (1 - x / f1)
        v += [(x0 + x, ry * math.cos(2 * math.pi * q / n), z + rz * math.sin(2 * math.pi * q / n)) for q in range(n)]
    nesne('demet', v, [[k * n + q, k * n + (q + 1) % n, (k + 1) * n + (q + 1) % n, (k + 1) * n + q] for k in range(K) for q in range(n)], isik_mal(AMBER, 1.15, .3))
    m = mal(AMBER, .4, parla=.6)
    for q in range(8):
        t = 2 * math.pi * q / 8; cizgi((x0, a * math.cos(t), z + a * math.sin(t)), (x0 + son, a * (1 - son / f1) * math.cos(t), z + a * (1 - son / f2) * math.sin(t)), .026, m)
    l = mal(LAC, .3); h1 = a * (1 - f1 / f2); h2 = a * abs(1 - f2 / f1)
    cizgi((x0 + f1, 0, z - h1), (x0 + f1, 0, z + h1), .07, l); cizgi((x0 + f2, -h2, z), (x0 + f2, h2, z), .07, l)
    rs = a * abs(1 - fs / f1); egri([(x0 + fs, rs * math.cos(q / 32 * math.pi), z + rs * math.sin(q / 32 * math.pi)) for q in range(64)], .075, mal(MAVI, .3, parla=.3), True, False)
    studyo((.7, 0, 2.3), 20.5, -30, 15)


@sahne
def lars():
    """Torik kontakt lens: 6 yönündeki çizgi dikeyden kaymış. Kesikli çizgi dikeyi gösterir."""
    R = 3.1; r = 4.3; z = 3.4; N = 50; t = .09; seh = lambda q, rr: rr - math.sqrt(rr * rr - q * q)
    dis = [(R * k / N, seh(R * k / N, r)) for k in range(N + 1)]; ic = [(R * k / N, t + seh(R * k / N, r)) for k in range(N, -1, -1)]
    o = don(dis + ic, cam_mal('#b9d8ff', 1.42, .95), kapali=False); k = [o]
    k.append(egri([(R * math.cos(q / 64 * math.pi), seh(R, r) + t / 2, R * math.sin(q / 64 * math.pi)) for q in range(128)], .05, mal('#5b9bea', .25, kat=.5), True, False))
    m = mal(LAC, .4)
    for b in (-8, 0, 8):
        c = math.radians(-90 + b); k.append(egri([(q * math.cos(c), seh(q, r) - .05, q * math.sin(c)) for q in (R * .78, R * .86, R * .95)], .05, m))
    grup(k, (0, 0, z), (0, -18, 0))
    am = mal(AMBER, .4, parla=.5)
    yz = lambda q, a: (q * math.cos(a), seh(q, r) - .07, z + q * math.sin(a))
    for y in (-1, 1):
        for q in range(7): egri([yz(.15 + q * .42 + e, y * math.pi / 2) for e in (0, .12, .24)], .045, am)
    egri([yz(R * .6, math.radians(-90 + a)) for a in range(0, 19, 2)], .05, am, yumusak=False)
    studyo((0, 0, 3.2), 16.5, 13, 7)


@sahne
def duokrom():
    """Kırmızı ve yeşil zeminde siyah halkalar."""
    z = 3.3; kutu((10.6, .5, 6.0), mal('#22314e', .35, kat=.4), .22, (0, .1, z)); kutu((.5, .5, 1), mal('#aebbd0', .3), .1, (0, .3, .4)); kutu((4, 2, .22), mal('#22314e', .35, kat=.4), .1, (0, .3, .12))
    for s, r in ((-1, '#d92b2b'), (1, '#17a04a')):
        kutu((4.95, .06, 5.35), mal(r, .5, parla=.55), .02, (s * 2.5, -.17, z))
        for q, e in ((1.55, .17), (.95, .17), (.35, .17)): egri([(s * 2.5 + q * math.cos(k / 48 * math.pi), -.2, z + q * math.sin(k / 48 * math.pi)) for k in range(96)], e / 2 * 1.5, mal('#0a0f1c', .6), True, False).scale.y = 1
    studyo((0, 0, 3.05), 18, 14, 8)


@sahne
def worth():
    """Worth 4 nokta: üstte kırmızı, yanlarda yeşil, altta beyaz."""
    z = 3.4; kutu((6.2, .9, 6.2), mal('#1a2742', .35, kat=.4), .5, (0, 0, z)); kutu((.6, .5, 1), mal('#aebbd0', .3), .1, (0, .1, .4)); kutu((3.6, 2.2, .22), mal('#1a2742', .35, kat=.4), .1, (0, .1, .12))
    for x, h, r in ((0, 1.75, '#ff3030'), (-1.75, 0, '#1fd060'), (1.75, 0, '#1fd060'), (0, -1.75, '#ffffff')):
        o = don([(0, -.2), (.5, -.16), (.72, 0), (.72, .1)], mal(r, .25, parla=1.3), kapali=False); o.location = (x, -.45, z + h)
        egri([(x + .78 * math.cos(q / 32 * math.pi), -.46, z + h + .78 * math.sin(q / 32 * math.pi)) for q in range(64)], .07, mal('#8ea0bd', .25, 1), True, False)
    studyo((0, 0, 3.2), 17.5, 18, 8)


@sahne
def gonyoskopi():
    cihaz('biyomikroskop', 20, (0, 0, 0), (0, 0, 0)); studyo((0, 0, 9.6), 46, 32, 12)


@sahne
def indeks():
    """Aynı eksi numara, dört kırma indisi: kenar giderek incelir (-6,00 D, 60 mm, ön yüz düz değil 2 D)."""
    for i, n in enumerate((1.5, 1.6, 1.67, 1.74)):
        r1 = 100 * (n - 1) / 2; r2 = 100 * (n - 1) / 8; mk = .2 * .5 / (n - 1)
        o = mercek(5.6, mk, r1, r2, cam_mal('#d3e5ff', n)); kenar(5.6, mk, r1, r2, mal(MAVI, .45, kat=.3)).parent = o; o.rotation_euler = (0, 0, math.radians(-58)); o.location = (-5.1 + i * 3.3, 0, 2.82)
    studyo((.1, 0, 2.6), 20, 0, 9)


@sahne
def kalinlik():
    """Ortadan kesilmiş -6,00 D cam (n = 1,5, 60 mm): merkez ve kenar kalınlığı."""
    R, r1, r2, mk = 3.0, 25.0, 100 * .5 / 8, .2; z = R + .05; seh = lambda r, x: r - math.sqrt(r * r - x * x); yarim_cam(R, r1, r2, mk, z)
    m = mal(AMBER, .4, parla=.4); ke = (seh(r1, R), mk + seh(r2, R))
    for (a, b), zz in ((ke, 2 * R + .45), ((0, mk), z)):
        y = 0 if zz > z + 1 else -.06; cizgi((a, y, zz), (b, y, zz), .05, m)
        for x in (a, b): cizgi((x, y, zz - .22), (x, y, zz + .22), .05, m)
    studyo((.8, 0, 3.2), 13.6, 30, 8)


@sahne
def ekartman():
    """Önden gözlük: cam eni, köprü ve sap ölçüleri (52, 18, 140)."""
    w, k = 5.2, 1.8; gozluk(w=w, h=4.1, kop=k).location = (0, 0, 3.3); m = mal(AMBER, .4, parla=.35); b = mal(MAVI, .4, parla=.2)
    for x1, x2, mm in ((-k / 2 - w, -k / 2, b), (-k / 2, k / 2, m), (k / 2, k / 2 + w, b)):
        cizgi((x1 + .08, 0, .6), (x2 - .08, 0, .6), .055, mm)
        for x in (x1 + .08, x2 - .08): cizgi((x, 0, .35), (x, 0, .85), .055, mm)
    studyo((0, 2, 2.6), 21, 0, 15)


@sahne
def genel():
    """Yedek kapak: konusunun sahnesi henüz çizilmemiş yazı kapaksız kalmasın."""
    gozluk().location = (0, 0, 2.2); studyo((1.2, 3, 1.9), 22, -26, 20)


@sahne
def gunes():
    """Koyu camlı güneş gözlüğü."""
    gozluk('#1b2434', cam=cam_mal('#4a5060', 1.5, 1), w=5.6, h=4.6, kop=1.7).location = (0, 0, 2.45); studyo((1.2, 3, 2.0), 23, -28, 20)


if __name__ == '__main__':
    cik = os.path.abspath(sys.argv[1]); os.makedirs(cik, exist_ok=True)
    for ad in sys.argv[2:] or list(S):
        bpy.ops.wm.read_factory_settings(use_empty=True); S[ad]()
        bpy.context.scene.render.filepath = os.path.join(cik, ad + '.png'); bpy.ops.render.render(write_still=True); print('BİTTİ', ad, flush=True)
        if not TASLAK:
            from PIL import Image
            h = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'img', 'yazilar', 'kapak'); os.makedirs(h, exist_ok=True)
            g = Image.open(os.path.join(cik, ad + '.png')).convert('RGB'); k = lambda a, b: g.resize((a, b), Image.LANCZOS)
            k(1280, 720).save(f'{h}/{ad}.webp', quality=82, method=6); k(640, 360).save(f'{h}/{ad}-k.webp', quality=80, method=6)
            k(1200, 675).crop((0, 22, 1200, 652)).save(f'{h}/{ad}.jpg', quality=86, optimize=True, progressive=True)
