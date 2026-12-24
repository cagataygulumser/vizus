"""Optisyenlik 101 sayfası (kitap/book): python3 kitap20.py <basliklar.json> <dil…> → blogger/gelisim/kitap/<dil>.html
basliklar.json uygulamadaki kitap-<dil>.bin dosyalarından çıkar: kısım adı ve açıklaması, bölüm ve ek adları (sitede elle yazılmaz)."""
import html, json, os, re, sys
from acilis import ZEMIN
S = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(S)); e = html.escape
P = 'https://cagataygulumser.github.io/vizus/img/site20/kitap/'
M = json.load(open(os.path.join(S, 'kitap20.json'), encoding='utf-8'))
NESNE = ['gozluk', 'goz', 'olcu', 'lens', 'atolye', 'soru', 'magaza', 'liste']
# açılışta kitabın çevresine çıkan nesneler: sol %, üst %, en %, dönüş
SAHNE = [('goz', 74, 1, 23, 9), ('gozluk', -1, 9, 28, -10), ('lens', 81, 47, 17, 8), ('atolye', 1, 72, 14, -8), ('liste', 77, 75, 16, 9)]

def sahne(d, m):
    o = [f'<img class="c tb" src="{P}tablet-{d}.webp" alt="{e(m["tablet"])}" width="1100" height="1438" fetchpriority="high">', f'<img class="kp" src="{P}kitap.webp" alt="" width="640" height="792">']
    for i, (n, x, y, w, r) in enumerate(SAHNE):
        o.append(f'<img class="ic" src="{P}{n}.webp" alt="" style="left:{x}%;top:{y}%;width:{w}%;--dx:{(48 - x - w / 2) / w * 100:.0f}%;--dy:{(52 - y - 8) / w * 90:.0f}%;--r:{-r * 4}deg;--g:{.25 + i * .12:.2f}s;--t:{5.4 + i * .5}s;--s:{-8 if i % 2 else 8}px;--q:{1.4 if i % 2 else -1.4}deg">')
    return '<div class="tut">' + ''.join(o) + '</div>'

def sayfa(d, B):
    m, b = M[d], B[d]; bol = [x for x in b['b'] if not x['gizli']]
    oku = '/p/kitap-oku.html' + ('' if d == 'tr' else '?lang=' + d)
    roz = re.search(r'<a class="as-rozet.*?</a>', open(os.path.join(K, f'blogger/gelisim/ana/{d}.html'), encoding='utf-8').read(), re.S).group(0)
    n = lambda f: f'<img src="{P}{f}.webp" alt="" loading="lazy">'
    asil = [x for x in bol if re.fullmatch(r'b\d+', x['id'])]; ekler = [x for x in bol if x['id'].startswith('ek')]
    kart = []
    for i, k in enumerate(b['kisim']):
        L = [x for x in asil if x['kisim'] == k['no']]
        kart.append((k['ad'], k['x'], [(x['id'][1:], x['ad']) for x in L]))
    kart.append((m['ekler'], m['ekler_x'], [(x['id'][2:], x['ad']) for x in ekler]))
    kisim = ''.join(f'<details class="kart kk" open><summary class="kk-ust"><span class="kk-n">{n(NESNE[i])}</span><div><h3>{e(a)}</h3><p>{e(x)}</p></div></summary><ol>' + ''.join(f'<li><b>{s}</b><span>{e(t)}</span></li>' for s, t in L) + '</ol></details>' for i, (a, x, L) in enumerate(kart))
    bir = open(os.path.join(K, f'blogger/gelisim/kitap-oku/{d}.html'), encoding='utf-8').read()
    bas = re.search(r'<h1>(.*?)</h1>', bir).group(1); par = re.findall(r'<p>(.*?)</p>', bir, re.S)[:3]
    o = ['<div class="v2 k1">',
      f'<section class="acilis sahne">{ZEMIN}<div><span class="hap"><b>{e(m["hap"])}</b>{e(m["icinde"])}</span><h1>{e(b["ad"])}</h1><p class="buyuk-yazi">{e(m["giris"])}</p><p class="sayi">{e(m["sayi"])}</p><div class="indir">{roz}<a class="ikinci gl-kitapbag" href="{oku}">{e(m["oku"])}</a></div><p class="kucuk yz">{e(m["yazar"])}</p></div>{sahne(d, m)}</section>',
      f'<section><div class="baslik-orta"><h2>{e(m["ic_b"])}</h2><p class="buyuk-yazi">{e(m["ic_t"])}</p></div><div class="kk-iz">{kisim}</div></section>',
      f'<section class="kul"><div class="baslik-orta"><h2>{e(m["kul_b"])}</h2></div><div class="uc">' + ''.join(f'<div class="kart ku ku{i}"><div class="ku-g"><img src="{P}{g}-{d}.webp" alt="" loading="lazy"></div><h3>{e(a)}</h3><p>{e(x)}</p></div>' for i, (g, (a, x)) in enumerate(zip(('okuma', 'sinav', 'form'), m['kul']))) + '</div>'
      + '<ul class="kucukler">' + ''.join(f'<li><b>{e(a)}</b>{e(x)}</li>' for a, x in m['kucuk']) + '</ul></section>',
      f'<section class="ilk"><div><h2>{e(m["ilk_b"])}</h2><p class="buyuk-yazi">{e(m["ilk_t"])}</p><a class="ikinci dolu" href="{oku}">{e(m["oku"])}</a></div><a class="kagit" href="{oku}" tabindex="-1" aria-hidden="true"><small>{e(asil[0]["e"])}</small><strong>{bas}</strong>' + ''.join(f'<span>{re.sub("<[^>]+>", "", p)}</span>' for p in par) + '</a></section>',
      f'<section><div class="baslik-orta"><h2>{e(m["uc_b"])}</h2><p class="buyuk-yazi">{e(m["uc_t"])}</p></div><div class="uc fiyat">' + ''.join(f'<div class="kart{" one" if i == 1 else ""}"><h3>{e(a)}</h3><strong>{e(f)}</strong><p>{e(x)}</p></div>' for i, (a, f, x) in enumerate(m['fiyat'])) + f'</div><p class="kucuk not2">{e(m["not"])}</p></section>',
      f'<section><div class="kart katki2"><span class="kk-n">{n("defter")}</span><div><h2>{e(m["kat_b"])}</h2><p>{e(m["kat_t"])}</p></div><a class="ikinci" href="mailto:vizus@cagataygulumser.com?subject={m["konu"]}">{e(m["kat_d"])}</a></div></section>',
      f'<section class="kapanis"><img class="son-k" src="{P}kitap.webp" alt="" loading="lazy" width="640" height="792"><h2>{e(m["son"])}</h2><div class="indir">{roz}<p class="kucuk">{e(m["alt"])}</p></div></section></div>']
    return '\n'.join(o)

if __name__ == '__main__':
    B = json.load(open(sys.argv[1], encoding='utf-8')); os.makedirs(os.path.join(K, 'blogger/gelisim/kitap'), exist_ok=True)
    for d in sys.argv[2:] or M:
        t = sayfa(d, B); open(os.path.join(K, f'blogger/gelisim/kitap/{d}.html'), 'w', encoding='utf-8').write(t); print(d, len(t))
