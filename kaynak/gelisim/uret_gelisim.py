#!/usr/bin/env python3
"""Site geliştirmeleri (22 Aralık 2026): 1.5 ana sayfa, tanıtım videosu, Ücretsiz/PRO tablosu, hesaplayıcı, kitap 1. bölüm, okullar sayfası.
Kaynak: metin.py (siteye özgü metin, 15 dil), app.json (uygulama metni), bolum1/<dil>.json (yalnız ücretsiz 1. bölüm), ../surum15/notlar15.json
Çıktı: blogger/gelisim/gelisim.js (canlı temada </body> önünde tek satırla yüklenir), blogger/gelisim/<sayfa>/<dil>.html,
blogger/gelisim/sayfa-<sayfa>.html (Blogger sayfalarının gövdesi)."""
import json, os, re, sys
from html import escape as h
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K)); C = os.path.join(R, 'blogger/gelisim')
sys.path.insert(0, K); from metin import M
def oku(p): return json.load(open(p, encoding='utf-8'))
A = oku(os.path.join(K, 'app.json')); N = oku(os.path.join(K, '../surum15/notlar15.json')); L = oku(os.path.join(K, '../araclar/liste.json'))
P = 'https://cagataygulumser.github.io/vizus/'; E = 'vizus@cagataygulumser.com'
KART = [(0, 'simulator', 'simulator'), (1, 'miyopikontrol', 'miyopikontrol'), (2, 'kalinlikkarsi', 'kalinlikkarsi'), (3, 'defter', ''), (4, 'musteridosya', 'musteridosya'), (6, 'gorselsoru', '')]
AYRAC = {'ar': '، ', 'zh': '、', 'ja': '、'}; NOKTA = {'zh': '。', 'ja': '。', 'hi': '।'}
def arac(l, i): return '/p/arac.html' + ('?id=' + i if l == 'tr' else f'?lang={l}&id={i}')
def rozet(l, ek=''):
    tr = l == 'tr'
    return (f'<a class="as-rozet buyuk" href="https://apps.apple.com/{"tr/" if tr else ""}app/id6839302205">'
            f'<img alt="{"App Store&#39;dan indirin" if tr else "Download on the App Store"}" height="58" src="{P}img/rozet/black-{"tr-tr" if tr else "en-us"}.svg"></a>')
def yaz(p, t):
    p = os.path.join(C, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(t)

# ---------- hesaplayıcı ----------
def alan(a, ad, etiket, deger, adim, enaz, encok, ond, isaret=0, not_=''):
    b = lambda y, t, e: f'<button type="button" data-y="{y}" aria-label="{h(etiket)}: {h(e)}">{t}</button>'
    return (f'<label>{h(etiket)}{f" <small>{h(not_)}</small>" if not_ else ""}<span class="gl-gir">{b("-1", "−", a["azalt"])}'
            + (b('s', '±', '±') if isaret else '')
            + f'<input name="{ad}" value="{deger}" inputmode="decimal" autocomplete="off" aria-label="{h(etiket)}" data-a="{adim}" data-k="{enaz}" data-b="{encok}" data-o="{ond}" data-i="{isaret or ""}">'
            + f'{b("1", "+", a["artir"])}</span></label>')
def sonuc(*s): return '<dl class="gl-son" aria-live="polite">' + ''.join(f'<div><dt>{h(e)}</dt><dd><bdi dir="ltr" data-s="{k}">–</bdi>{x}</dd></div>' for e, k, x in s) + '</dl>'
def hesap(l):
    a, m = A[l], M[l]
    rec = alan(a, 's', a['sfr'], '-2.00', .25, -30, 30, 2, 1), alan(a, 'c', a['sil'], '-1.00', .25, -10, 10, 2, 1), alan(a, 'x', a['aks'], '180', 5, 0, 180, 0)
    rec2 = alan(a, 's', a['sfr'], '-8.00', .25, -30, 30, 2, 1), alan(a, 'c', a['sil'], '-1.00', .25, -10, 10, 2, 1), alan(a, 'x', a['aks'], '180', 5, 0, 180, 0)
    t = lambda k, ad, al, so, no, ek='': f'<div class="gl-kart" data-hesap="{k}"{ek}><h2>{h(ad)}</h2><div class="gl-al">{al}</div>{so}{no}</div>'
    f = lambda x: f'<p class="gl-for">{x}</p>'
    return (f'<section class="gl-sayfa"><h1>{h(a["hesap"])}</h1><p class="giris">{h(m["hes"])}</p><div class="gl-hes">'
        + t('trans', a['trans'], ''.join(rec), sonuc((a['sonuc'], 'r', ''), (a['se'], 'se', '')), f(f'<bdi dir="ltr"><bdi>{h(a["sfr"])}</bdi> + <bdi>{h(a["sil"])}</bdi> · ± <bdi>{h(a["sil"])}</bdi> · <bdi>{h(a["aks"])}</bdi> ± 90°</bdi>'))
        + t('vertex', a['verteks'], ''.join(rec2) + alan(a, 'v', a['vmm'], '12', 1, 0, 30, 0) + alan(a, 'y', a['yeniv'], '0', 1, 0, 30, 0, 0, f'(0 = {a["kl"]})'),
            sonuc((a['sonuc'], 'r', ''), (a['se'], 'se', '')), f('<bdi dir="ltr">F′ = F ÷ (1 − d × F)</bdi> · ' + h(a['v4'])))
        + t('desat', a['desat'], alan(a, 'a', a['a'], '52', 1, 20, 80, 0) + alan(a, 'b', a['dbl'], '18', 1, 5, 40, 0) + alan(a, 'p', a['pd'], '62', .5, 30, 90, 1) + alan(a, 'e', a['ed'], '54', 1, 20, 100, 0),
            sonuc((a['des'], 'r', ' <span data-s="y"></span>'), (a['ham'], 'o', '')), f(h(a['fdes']) + '<br>' + h(a['ham']) + ' = ' + h(a['fham'])),
            f' data-ice="{h(a["ice"])}" data-disa="{h(a["disa"])}" data-yok="{h(a["yok"])}"')
        + f'</div><p class="not">{h(m["hnot"])}</p>'
        + f'<div class="gl-kart gl-uygulama"><div><p>{h(m["happ"])}</p><a class="ok" href="{h(arac(l, "formuller"))}">{h(L[l]["arac"]["formuller"]["ad"])}</a></div>{rozet(l)}</div></section>')

# ---------- okullar ----------
def okullar(l):
    from urllib.parse import quote
    _, b, g, k, d, konu, n = M[l]['ok']
    return (f'<section class="gl-sayfa"><h1>{h(b)}</h1><p class="giris">{h(g)}</p><div class="gl-uclu">'
        + ''.join(f'<div class="gl-kart"><h2>{h(x)}</h2><p>{h(y)}</p></div>' for x, y in k)
        + f'</div><a class="gl-dugme" href="mailto:{E}?subject={quote(konu)}">{h(d)}</a><p class="not">{h(n)}<br><bdi>{E}</bdi></p></section>')

# ---------- kitap 1. bölüm ----------
RENK = dict(sahadan='#B04A26', dikkat='#B45309', hekim='#B91C1C', sinir='#475569', kontrol='#15803D', atolye='#0F766E', bilgi='#0A5FD1', kisaca='#0A5FD1')
def satir(t):
    t = h(t, quote=False)
    t = re.sub(r'\[(\d+)\]\(not:(\d+)\)', r'<sup><a href="#not-\2" id="d-\2">\1</a></sup>', t)
    t = re.sub(r'\[([^\]]+)\]\((?:bolum|sekil|arac):[^)]+\)', r'\1', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', t)
    assert '](' not in t and '**' not in t, t[:200]
    return t
def blok(l, x):
    a, t = A[l], x['t']
    if t == 'p': return f'<p>{satir(x["x"])}</p>'
    if t == 'h': return f'<h3>{satir(x["x"])}</h3>'
    if t in ('ul', 'ol', 'ck'):
        g = ''.join(f'<li>{satir(y)}</li>' for y in x['m']); return f'<ol>{g}</ol>' if t == 'ol' else f'<ul{" class=ck" if t == "ck" else ""}>{g}</ul>'
    if t == 'box':
        ad = a[x['k']] + (': ' + x['a'] if x.get('a') else '')
        return f'<div class="gl-b" style="--r:{RENK[x["k"]]}"><b>{satir(ad)}</b>' + ''.join(blok(l, y) for y in x['b']) + '</div>'
    if t == 'tbl':
        return ('<div class="gl-kay" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{satir(y)}</th>' for y in x['h']) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{satir(y)}</td>' for y in r) + '</tr>' for r in x['r']) + '</tbody></table></div>' + (f'<p class="tb">{satir(x["a"])}</p>' if x.get('a') else ''))
    if t == 'quiz':
        return f'<h3>{h(a["quiz"])}</h3>' + ''.join(f'<p><strong>{i}.</strong> {satir(s)}</p><details><summary>{h(a["cevap"])}</summary><p>{satir(c)}</p></details>' for i, (s, c) in enumerate(zip(x['m'], x['c']), 1))
    raise SystemExit('bilinmeyen blok ' + t)
def kitap(l):
    b, m = oku(os.path.join(K, f'bolum1/{l}.json')), M[l]
    g = [f'<article class="gl-sayfa gl-okuma"><p class="gl-ust">{h(b["kitap"])} · {h(b["e"])}</p><h1>{h(b["ad"])}</h1>']
    for k in b['kesitler']:
        if k['ad']: g.append(f'<h2>{h(k["ad"])}</h2>')
        g += [blok(l, x) for x in k['b']]
    if b['n']: g.append('<hr><ol class="dn">' + ''.join(f'<li id="not-{i}" value="{i}">{satir(t)}</li>' for i, t in b['n'].items()) + '</ol>')
    g.append(f'<div class="gl-kart gl-dev"><h2>{h(m["dev"][0])}</h2><p>{h(m["dev"][1])}</p>{rozet(l)}</div></article>')
    return '\n'.join(g)

V = {}
DUZ = oku(os.path.join(K, 'duzeltme.json'))  # ana başlık + destek sayfasındaki reklam yanıtları (cümleler gizlilik metninden)
PUAN = oku(os.path.join(K, 'puan.json'))  # App Store puanı + izinli yorumlar; puanı olmayan dilde bölüm çıkmaz
def puan(l):
    p = PUAN.get(l)
    if not p: return None
    for y in p['yorumlar']: assert y.get('izin'), ('izinsiz yorum', y['ad'])
    return {'p': p['puan'], 'b': p['baslik'], 's': p['say'].format(n=p['adet']), 'y': p['yildiz'].format(p=p['puan']), 'n': p['not'].format(t=p['tarih']), 'g': p['bag'],
            'i': p['izinli'], 'k': [[y['m'], y['ad'], y.get('is', '')] for y in p['yorumlar']]}
for l, m in M.items():
    a, n = A[l], N[l]; b1 = oku(os.path.join(K, f'bolum1/{l}.json'))
    PRO = ['defter', 'kumanda', 'marka', 'kaydet', 'reklamsiz']
    V[l] = {'y15': m['y15'], 'haber': AYRAC.get(l, ', ').join(n[i][0] for i in range(4)) + NOKTA.get(l, '.'), 'and': m['and_'], 'slogan': a['slogan'], 'vid': m['vid'], 'ses': m['ses'], 'oku': m['oku'],
        'y': [[ik, ar, n[i][0], n[i][1]] for i, ik, ar in KART],
        't': {'u': a['ucretsiz'], 'd': a['tumu'], 's': [[m['ucr'], a['sinirsiz'], a['sinirsiz']], [a['proarac'], a['gunde'], a['sinirsiz']]] + [[a[k], 0, 1] for k in PRO]},
        'dz': DUZ[l],
        **({'pu': puan(l)} if PUAN.get(l) else {}),
        'h': [a['hesap'], m['hes']], 'o': [m['ok'][0], m['ok'][2]],
        'sayfa': {'hesap': [a['hesap'], m['hes']], 'okullar': [m['ok'][0], m['ok'][2]], 'kitap-oku': [b1['ad'] + ' · ' + b1['kitap'], m['okg'] + ' ' + m['dev'][1]]}}
    for ad, f in (('hesap', hesap), ('okullar', okullar), ('kitap-oku', kitap)):
        g = f(l) + '\n'; yaz(f'{ad}/{l}.html', g)
        if l == 'tr': yaz(f'sayfa-{ad}.html', f'<div id="vizus-gelisim"><div class="sayfa-govde">{g}</div></div>\n')
    metin = json.dumps(V[l], ensure_ascii=False) + hesap(l) + okullar(l)
    for y in ('optomet', 'yönlendir', 'HOYA', 'Essilor', 'ZEISS'): assert y.lower() not in metin.lower(), (l, y)
    if l != 'tr': assert not re.search(r'Türkiye|\bTL\b', metin), l
    for _, ik, ar in KART:
        assert os.path.exists(os.path.join(R, f'img/ikon/{ik}.webp')); assert not ar or ar in L[l]['arac'], (l, ar)
    for u in ('mp4', 'jpg'): assert os.path.exists(os.path.join(R, f'img/tanitim/tanitim-{l}.{u}'))
css = re.sub(r'\s*\n\s*', '', open(os.path.join(K, 'gelisim.css'), encoding='utf-8').read())
js = open(os.path.join(K, 'gelisim.js.in'), encoding='utf-8').read()
js = js.replace('@@V@@', json.dumps(V, ensure_ascii=False, separators=(',', ':'))).replace('@@CSS@@', json.dumps(css, ensure_ascii=False))
yaz('gelisim.js', js)
yaz('tema-ek-gelisim.html', "<!-- vizus-gelisim (kaynak/gelisim/uret_gelisim.py) -->\n<script defer='defer' src='https://cagataygulumser.github.io/vizus/blogger/gelisim/gelisim.js'></script>\n")
print('tamam', len(V), 'dil', len(js) // 1024, 'KB')
