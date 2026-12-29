#!/usr/bin/env python3
"""/p/android.html (15 dil, ?lang=): Vizus Google Play'de. Test ekibi için dağıtılmış bağlantılar (?k=..., /#android-...) buraya gelir; Android cihazda mağaza kendiliğinden açılır.
Başvuru formunun üreticisi eski/ klasöründedir. Metinler: play.py. ana20.py ya da kitap20.py çalışırsa bundan sonra yeniden çalıştırılır; tekrar çalıştırmak zararsızdır.
Çıktı: blogger/gelisim/android/<dil>.html, indir/<dil>.html (/p/indir.html: vizus.app/indir karekodunun sayfası; telefonu mağazaya geçiren parça yeni temanın başında, kaynak/vizus-app/indir.html), sayfa-android.html (Blogger gövdesi), android-test.js; ana/ ve kitap/ sayfalarında düğme altındaki satır."""
import json, os, re, sys
from html import escape
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K)); C = os.path.join(R, 'blogger/gelisim')
sys.path.insert(0, K); from play import P, URL
G = 'https://cagataygulumser.github.io/vizus/'
h = lambda x: escape(x, quote=True)
def oku(y): return open(os.path.join(C, y), encoding='utf-8').read()
def yaz(y, t): open(os.path.join(C, y), 'w', encoding='utf-8').write(t)
CSS = re.sub(r'\n\s*', '', open(os.path.join(K, 'play.css'), encoding='utf-8').read())
def sayfa(d, indir=0):
    m = P[d]; tr = d == 'tr'; dugme = f'<div class="indir at-play"><a class="as-rozet" href="https://apps.apple.com/{"tr/" if tr else ""}app/id6839302205">' + re.search(r'<a class="as-rozet"[^>]*>(<img[^>]*>)</a>', oku(f'ana/{d}.html'))[1] + '</a></div>'
    return (f'<style>{CSS}</style><div class="v2"><section class="at" id="{"indir" if indir else "android"}"><div class="kart at-kart"><div class="nesne"><img src="{G}img/site20/android.webp" alt="" width="1000" height="1000"></div>'
        f'<div class="at-sag"><h1>{h(m["ib" if indir else "b"])}</h1>' + ('' if indir else f'<p class="buyuk-yazi">{h(m["t"])}</p>') + dugme
        + (f'<p class="at-y">{h(m["y"])}</p>' if indir else '<ul>' + ''.join(f'<li>{h(x)}</li>' for x in m['m']) + '</ul>') + '</div></div></section></div>\n')
os.makedirs(os.path.join(C, 'indir'), exist_ok=True)
for d in P:
    yaz(f'android/{d}.html', sayfa(d)); yaz(f'indir/{d}.html', sayfa(d, 1))
    if d == 'tr': yaz('sayfa-android.html', f'<div id="vizus-gelisim"><div class="sayfa-govde">{sayfa(d)}</div></div>\n')
    y = f'ana/{d}.html'; t = re.sub('<!--at-bag-->.*?<!--/at-bag-->', '<!--at-bag--><!--/at-bag-->', oku(y), flags=re.S)
    t = re.sub(r'(<span class="android">.*?</span>)(?!<!--at-bag-->)', r'\1<!--at-bag--><!--/at-bag-->', t)
    t, n = re.subn(r'<p class="kucuk">[^<]*(?:<span class="android">.*?</span>)?<!--at-bag-->', lambda x: f'<p class="kucuk">{h(P[d]["y"])}<!--at-bag-->', t); assert n == 2, (d, n); yaz(y, t)
    y = f'kitap/{d}.html'; t, n = re.subn(r'<p class="kucuk">[^<]*</p></div></section></div>\s*$', lambda x: f'<p class="kucuk">{h(P[d]["y"])}</p></div></section></div>\n', oku(y)); assert n == 1, (d, n); yaz(y, t)
yaz('android-test.js', open(os.path.join(K, 'play.js.in'), encoding='utf-8').read().replace('@@PLAY@@', json.dumps(URL))); print('tamam', len(P), 'dil')
