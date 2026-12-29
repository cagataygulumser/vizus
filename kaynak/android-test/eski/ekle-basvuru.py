#!/usr/bin/env python3
"""Android test ekibi başvuru sayfası /p/android.html (15 dil, ?lang=) ve ana sayfadaki bağlantısı. ana20.py her çalıştığında bundan sonra yeniden çalıştırılır; tekrar çalıştırmak zararsızdır.
Çıktı: blogger/gelisim/android/<dil>.html (gelisim.js yükler), blogger/gelisim/sayfa-android.html (Blogger sayfasının gövdesi), blogger/gelisim/android-test.js, blogger/gelisim/ana/<dil>.html içinde bağlantı."""
import json, os, re, sys
from html import escape
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K)); C = os.path.join(R, 'blogger/gelisim')
sys.path.insert(0, K); from metin import M, OKB
P = 'https://cagataygulumser.github.io/vizus/'; E = 'vizus@cagataygulumser.com'
h = lambda x: escape(x, quote=True)
MES, CIH = ['Optisyen', 'Göz doktoru', 'Öğrenci', 'Göz sağlığında başka meslek', 'Alan dışı'], ['Telefon', 'Tablet', 'İkisi de']  # yanıt tablosuna giden değerler, her dilde aynı
def bolum(d):
    m = M[d]; giz = '/p/gizlilik.html' if d == 'tr' else '/p/privacy.html' if d == 'en' else f'/p/privacy-{d}.html'
    sec = lambda ad, et, de: f'<label><span>{h(et)}</span><select name="{ad}" required><option value="">{h(m["se"])}</option>' + ''.join(f'<option value="{h(a)}">{h(b)}</option>' for a, b in de) + '</select></label>'
    return (f'<div class="v2"><section class="at" id="android"><div class="kart at-kart"><div class="at-sol"><div class="nesne"><img src="{P}img/site20/android.webp" alt="" width="1000" height="1000" loading="lazy"></div>'
        f'<ol class="at-ad">' + ''.join(f'<li>{h(x)}</li>' for x in m['ad']) + '</ol></div>'
        f'<div class="at-sag"><h1>{h(m["b"])}</h1><p class="buyuk-yazi">{h(m["t"])}</p><form novalidate>'
        f'<label class="gen"><span>{h(m["e"])}</span><input name="eposta" type="email" inputmode="email" autocomplete="email" dir="ltr" maxlength="120" required aria-describedby="at-en"><small id="at-en">{h(m["en"])}</small></label>'
        + sec('meslek', m['m'], zip(MES, m['ms'])) + sec('ulke', m['u'], []) + sec('cihaz', m['c'], zip(CIH, m['cs']))
        + f'<label><span>{h(m["md"])}</span><input name="model" maxlength="60" autocomplete="off"></label>'
        f'<input class="at-bos" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<p class="kucuk gen">{h(m["ay"])} <a href="mailto:{E}"><bdi>{E}</bdi></a> · <a href="{giz}">{h(m["gz"])}</a></p>'
        f'<p class="at-hata gen" role="alert" data-ha="{h(m["ha"])}" data-hg="{h(m["hg"])}"></p><button class="gen" type="submit">{h(m["d"])}</button></form>'
        f'<div class="at-tamam" tabindex="-1" hidden><h3>{h(m["ok"])}</h3><p data-on="{h(OKB[d])}">{h(m["okt"])}</p><ol>' + ''.join(f'<li>{h(x)}</li>' for x in m['k'])
        + f'</ol><div class="at-dug"><a data-at="grup" target="_blank" rel="noopener">{h(m["kb"][0])}</a><a data-at="play" target="_blank" rel="noopener">{h(m["kb"][1])}</a></div></div>'
        f'<p class="kucuk at-tm">{h(m["tm"])}</p></div></div></section></div>')
CSS = re.sub(r'\n\s*', '', open(os.path.join(K, 'android-test.css'), encoding='utf-8').read())
BCSS = '<style>' + re.sub(r'\n\s*', '', open(os.path.join(K, 'baglanti.css'), encoding='utf-8').read()) + '</style>'  # ana sayfadaki bağlantı
B, S, BB, BS = '<!--android-test-->', '<!--/android-test-->', '<!--at-bag-->', '<!--/at-bag-->'
for d in M:
    y = os.path.join(C, 'ana', d + '.html'); t = open(y, encoding='utf-8').read()
    t = re.sub(re.escape(B) + '.*?' + re.escape(S) + r'\n?', '', t, flags=re.S); t = re.sub(re.escape(BB) + '.*?' + re.escape(BS), '', t, flags=re.S)
    bag = f'{BB}<a class="at-bag" href="/p/android.html{"" if d == "tr" else "?lang=" + d}">{h(M[d]["bag"])}</a>{BS}'
    t, n = re.subn(r'(<span class="android">.*?</span>)', lambda x: x[1] + bag, t); assert n == 2, (d, n)
    t = t.replace(BB, BB + BCSS, 1)
    open(y, 'w', encoding='utf-8').write(t)
    g = f'<style>{CSS}</style>{bolum(d)}\n'; os.makedirs(os.path.join(C, 'android'), exist_ok=True)
    open(os.path.join(C, 'android', d + '.html'), 'w', encoding='utf-8').write(g)
    if d == 'tr': open(os.path.join(C, 'sayfa-android.html'), 'w', encoding='utf-8').write(f'<div id="vizus-gelisim"><div class="sayfa-govde">{g}</div></div>\n')
js = open(os.path.join(K, 'android-test.js.in'), encoding='utf-8').read().replace('@@AYAR@@', json.dumps(json.load(open(os.path.join(K, 'ayar.json'))), separators=(',', ':')))
open(os.path.join(C, 'android-test.js'), 'w', encoding='utf-8').write(js); print('tamam', len(M), 'dil')
