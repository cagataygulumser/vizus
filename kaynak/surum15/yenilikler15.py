"""1.5 Yenilikler kartı: canlı TR/EN gövdeleri + repo whats-new-xx dosyalarının başına 1.5 kartı ekler.
Çıktı blogger/surum-1.5/. Kaynak notlar: uygulamadaki SurumYenilikleri.swift + Localizable.xcstrings (notlar15.json)."""
import json, re, html, os
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K))
N = json.load(open(os.path.join(K, 'notlar15.json')))
e = lambda s: html.escape(s, quote=False)
def kart(t, notlar, lang):
    m = re.search(r'<details class="sk" open><summary>.*?</summary>', t, re.S)
    assert m, lang
    s = m.group(0).replace('1.4', '1.5')
    s = re.sub(r'(<small>[^<]*?)16', lambda x: x.group(1) + '8', s)
    if lang == 'ar': s = s.replace('8 تغييرًا', '8 تغييرات')
    s = re.sub(r'<em>.*?</em>', '<em>' + ' · '.join(e(a) for a, _ in notlar[:3]) + '</em>', s)
    ul = '<ul class="arac sk-liste">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in notlar) + '</ul></details>'
    t = t.replace('<details class="sk" open>', '<details class="sk">', 1)
    return t[:m.start()] + s + ul + t[m.start():], s
os.makedirs(os.path.join(R, 'blogger/surum-1.5'), exist_ok=True)
isler = [('tr', os.path.join(K, 'canli/yenilikler.html'), 'yenilikler.html'),
         ('en', os.path.join(K, 'canli/whats-new.html'), 'whats-new.html')]
for l in 'es de pt it ar az fr zh ja ko id ms hi'.split():
    isler.append((l, os.path.join(R, f'blogger/sayfalar/whats-new-{l}.html'), f'whats-new-{l}.html'))
for l, kay, ad in isler:
    t, s = kart(open(kay).read(), N[l], l)
    open(os.path.join(R, 'blogger/surum-1.5', ad), 'w').write(t)
    print(ad, re.sub('<[^>]+>', ' ', s)[:110])
