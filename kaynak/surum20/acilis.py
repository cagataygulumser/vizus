"""Ana sayfanın açılış sahnesi: iPad + iPhone görseli, çevresine fırlayan araç simgeleri, arkada silik optik formülleri.
python3 acilis.py → hazır blogger/gelisim/ana/<dil>.html dosyalarında yalnız açılış bölümünü yeniler (uygulama kaynağı gerekmez).
Görseller img/site20/acilis/: cihaz-<dil>.webp (1500), cihaz-<dil>-k.webp (900), <simge>.webp. Desenler acilis-desen.json."""
import json, math, os, re
S = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(S))
P = 'https://cagataygulumser.github.io/vizus/img/site20/acilis/'
DIL = 'tr en es de pt it ar az fr zh ja ko id ms hi'.split()
_D = json.load(open(os.path.join(S, 'acilis-desen.json'), encoding='utf-8')); T, V = _D['tx'], _D['svg']
# içerik, sol %, üst %, boy, açı, saydamlık; g = geniş ekran, t = telefon, o = yalnız 961 px ve üstü
GENIS = [(T[0], 8, 6.5, 21, -4, .17, 'o'), (V[4], 30.5, 10, .27, -3, .16, 'o'), (T[4], 50.5, 8, 21, 5, .17, ''), (V[2], 3.2, 33, .24, -8, .13, 'o'), (T[3], 40, 36, 25, -6, .17, ''), (T[8], 41, 90, 25, 5, .18, 'o'),
         (V[0], 96, 33, .27, 6, .15, ''), (T[2], 69, 3.6, 20, 3, .17, ''), (V[1], 7, 91, .27, 4, .16, ''), (T[1], 24.5, 93, 22, -5, .17, 'o'), (V[5], 95, 66, .24, -5, .15, ''), (T[9], 93.5, 92, 21, 5, .17, ''),
         (V[6], 98, 7, .24, 8, .13, ''), (T[10], 56, 90, 19, -3, .17, 'o'), (T[7], 87, 4.5, 18, 4, .16, 'o'), (V[3], 77, 88, .2, 3, .13, '')]
TELEFON = [(T[0], 78, 3.5, 16, -4, .16, ''), (V[4], 85, 9.5, .18, -3, .14, ''), (T[8], 62, 96, 17, 3, .17, ''), (V[1], 13, 88, .18, 4, .14, ''), (V[0], 93, 55, .16, 6, .14, ''), (V[5], 90, 80, .17, -5, .13, '')]
# simge: sol %, üst %, en %, boy % (sahne kutusuna göre)
SIMGE = [('formul', (11.26, 33.19, 5.83, 7.81)), ('iol', (82.23, 38.00, 6.55, 8.94)), ('simulator', (33.25, 5.31, 8.35, 11.00)), ('kamera', (46.26, 86.69, 9.13, 11.12)), ('esel', (81.26, 7.06, 11.80, 14.62)), ('kalinlik', (78.59, 75.75, 13.06, 17.31)), ('kitap', (9.66, 11.38, 13.35, 18.25))]

def desen(liste, c):
    def bir(x, sol, ust, boy, aci, say, o):
        svg = x.startswith('<svg')
        b = f'transform:translate(-50%,-50%) rotate({aci}deg) scale({boy})' if svg else f'font-size:{boy}px;transform:translate(-50%,-50%) rotate({aci}deg)'
        return f'<span class="fr{" o" if o else ""}" style="left:{sol}%;top:{ust}%;opacity:{say};{b}">{x}</span>'
    return f'<div class="{c}">' + ''.join(bir(*x) for x in liste) + '</div>'

def dalga():
    W = 1600; yo = lambda x: 290 + 46 * math.sin(x / 1600 * math.pi * 2 * 1.1 + .5) - x * .05
    def yol(f, adim, ters=None):
        p = ''.join(f'{"L" if x else "M"}{x} {f(x):.0f}' for x in range(0, W + 1, adim))
        return p + (''.join(f'L{x} {ters(x):.0f}' for x in range(W, -1, -adim)) + 'Z' if ters else '')
    bant = lambda a, o: f'<path d="{yol(lambda x: yo(x) - a * (1 + .25 * math.sin(x / 210)), 40, lambda x: yo(x) + a * (1 + .2 * math.cos(x / 260)))}" fill="#8FC2FA" opacity="{o}"/>'
    isin = ''.join(f'<path d="{yol(lambda x: yo(x) + k * 22 * abs(math.sin(x / 400 * math.pi)) + k * 1.2, 20)}"/>' for k in range(-3, 4))
    sv = lambda c, i: f'<svg class="dalga{c}" viewBox="0 0 1600 580" preserveAspectRatio="none">{i}</svg>'
    return sv('', bant(150, .13) + bant(92, .15)) + sv(' isin', isin)

ZEMIN = '<div class="zem" aria-hidden="true">' + dalga() + desen(GENIS, 'g') + desen(TELEFON, 't') + '</div>'

def sahne(d):
    o = [f'<img class="c" src="{P}cihaz-{d}.webp" srcset="{P}cihaz-{d}-k.webp 900w, {P}cihaz-{d}.webp 1500w" sizes="(max-width:640px) 100vw, 56vw" alt="" width="1500" height="1165" fetchpriority="high">']
    for i, (n, (x, y, w, h)) in enumerate(SIMGE):
        cx, cy = x + w / 2, y + h / 2; hx = 30 if cx < 44 else 60  # telefonun ya da tabletin ortasından çıkar
        o.append(f'<img class="ic i-{n}" src="{P}{n}.webp" alt="" style="left:{x}%;top:{y}%;width:{w}%;--dx:{(hx - cx) / w * 100:.0f}%;--dy:{(50 - cy) / h * 100:.0f}%;--r:{-50 if cx < 44 else 50}deg;--g:{.1 + i * .11:.2f}s;--t:{5.2 + i * .5}s;--s:{-9 if i % 2 else 8}px;--q:{1.6 if i % 2 else -1.6}deg">')
    return '<div class="tut" aria-hidden="true">' + ''.join(o) + '</div>'

if __name__ == '__main__':
    for d in DIL:
        y = os.path.join(K, f'blogger/gelisim/ana/{d}.html'); t = open(y, encoding='utf-8').read()
        i = t.index('</section>'); b = t[:i]
        b = re.sub(r'<section class="acilis( sahne)?">(<div class="zem".*?</div></div>)?(?=<div><a class="hap")', lambda m: '<section class="acilis sahne">' + ZEMIN, b, count=1, flags=re.S)
        b, n = re.subn(r'<div class="(?:nesne|tut)"[^>]*><img .*?</div>$', lambda m: sahne(d), b, count=1, flags=re.S)
        assert n == 1 and 'class="zem"' in b, d
        open(y, 'w', encoding='utf-8').write(b + t[i:]); print(d, len(b))
