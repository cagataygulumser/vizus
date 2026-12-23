"""2.0 Yenilikler kartı, 15 dil. Notlar uygulamadaki SurumYenilikleri.swift + Localizable.xcstrings.
TR/EN: blogger/surum-1.5 gövdesinden → blogger/surum-2.0/{yenilikler,whats-new}.html (Blogger'a elle).
13 dil: aynı gövdeden → blogger/sayfalar/whats-new-xx.html (birleşince kendiliğinden yayına girer). Tekrar çalıştırılabilir."""
import json, os, re
from html import escape
from ortak20 import K, S, KAYNAK, DIL, Y, yaz
e = lambda s: escape(s, quote=False)
def notlar():
    s = open(os.path.join(KAYNAK, 'Vizus/Model/SurumYenilikleri.swift'), encoding='utf-8').read()
    assert 'surum = "2.0"' in s
    omur = re.search(r'omurBoyuNotu = \("[^"]+", "([^"]+)", "([^"]+)"\)', s).groups()
    blok = s[s.index('temelNotlar: ['):]; blok = blok[:blok.index('\n    ]')]
    return [(a, b) for a, b in re.findall(r'\("[^"]+", "([^"]+)", "([^"]+)"\)', blok)] + [omur]
N = notlar()
OZET = ['Baştan sona yenilenen görünüm', 'Yenilenen Cam Gösterim Stüdyosu', 'Yeni klinik araçlar']
json.dump({d: [[Y(a, d), Y(b, d)] for a, b in N] for d in DIL}, open(os.path.join(S, 'notlar20.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for d in DIL:
    ad = {'tr': 'yenilikler', 'en': 'whats-new'}.get(d, f'whats-new-{d}')
    t = open(os.path.join(K, f'blogger/surum-1.5/{ad}.html'), encoding='utf-8').read()
    m = re.search(r'<details class="sk" open><summary>.*?</summary>', t, re.S); s = m.group(0)
    assert s.count('1.5') == 2, d; s = s.replace('1.5', '2.0')
    s, n = re.subn(r'(<small>[^<]*?[^\d<])8(?=\D)', lambda x: x.group(1) + str(len(N)), s); assert n == 1, (d, s)
    if d == 'ar': s = s.replace('تغييرات', 'تغييرًا')
    s = re.sub(r'<em>.*?</em>', '<em>' + ' · '.join(e(Y(a, d)) for a in OZET) + '</em>', s)
    ul = '<ul class="arac sk-liste">' + ''.join(f'<li><b>{e(Y(a, d))}</b><span>{e(Y(b, d))}</span></li>' for a, b in N) + '</ul></details>'
    t = t.replace('<details class="sk" open>', '<details class="sk">', 1); t = t[:m.start()] + s + ul + t[m.start():]
    yaz(f'blogger/surum-2.0/{ad}.html', t)
    if d not in ('tr', 'en'): yaz(f'blogger/sayfalar/{ad}.html', t)
    print(d, len(N), re.sub('<[^>]+>', ' ', s)[:90])
