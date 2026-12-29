"""2.1 yenilikleri, 15 dil. Platform ayrımı yapılmaz (Çağatay Bey, 30 Aralık 2026): yalnız iki uygulamada da bulunan notlar, tek listede.
Yenilikler: blogger/surum-2.0 gövdesinden → blogger/surum-2.1/; 13 dil ayrıca blogger/sayfalar/ (birleşince yayında). TR ve EN gövdesi iki blogda Blogger'a konur.
Ana sayfa: blogger/gelisim/ana/<dil>.html içindeki sürüm düğmesi ve "2.1 ile gelenler" bölümü. ana20.py yeniden çalışırsa ardından bu çalışır. Tekrar çalıştırılabilir."""
import os, re, sys
from html import escape
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'surum20'))
from ortak20 import K, KAYNAK, DIL, YEREL, Y, yaz
e = lambda s: escape(s, quote=False)
oku = lambda y: open(y, encoding='utf-8').read()
def notlar():
    i = oku(os.path.join(KAYNAK, 'Vizus/Model/SurumYenilikleri.swift')); assert 'surum = "2.1"' in i
    i = i[i.index('static let notlar'):]; i = re.findall(r'\("[^"]+", "([^"]+)", "([^"]+)"\)', i[:i.index('\n    ]')])
    a = oku(os.path.join(KAYNAK, 'android/Vizus-Android/app/src/main/java/com/gulumser/vizus/arayuz/AyarVerisi.kt')); assert 'YENI_SURUM = "2.1"' in a
    a = a[a.index('val buSurum'):]; a = re.findall(r'YenilikNotu\([\w.]+, "([^"]+)", "([^"]+)", false\)', a[:a.index('\n    )')])
    print('yalnız birinde:', [x[0] for x in i if x not in a] + [x[0] for x in a if x not in i])
    return [x for x in i if x in a]
N = notlar(); NOT = dict(N)
OZET = ['Kapsamlı Defterim', 'Televizyonda gösterin', 'Yeni 3B Göz Modeli']
ANA = [('defter', 'Kapsamlı Defterim'), ('sunum', 'Televizyonda gösterin'), ('prentice', 'Prizmalı Reçete Atölyesi'), ('guneskat', 'Yeni Güneş Gözlüğü Rehberi'),
       ('atlas3b', 'Yeni 3B Göz Modeli'), ('studyo', "Stüdyo'da yeni sahneler"), ('formuller', 'Hesap sonucunu anlayın'), ('kalinlikkarsi', 'Eski ve yeni numara yan yana'),
       ('gorus', "Böyle Görüyor'da yedi yeni durum"), ('sikayet', "Şikâyet Çözücü'de canlandırmalar"), ('gunler', "Önemli Günler'de takvim"), ('musteri', 'Araçlar birbirine bağlandı')]
GIRIS = {}
for d in DIL:
    ad = {'tr': 'yenilikler', 'en': 'whats-new'}.get(d, f'whats-new-{d}')
    t = oku(os.path.join(K, f'blogger/surum-2.0/{ad}.html'))
    m = re.search(r'<details class="sk" open><summary>.*?</summary>', t, re.S); s = m.group(0)
    assert s.count('2.0') == 2, d; s = s.replace('2.0', '2.1')
    s, n = re.subn(r'(<small>[^<]*?[^\d<])17(?=\D)', lambda x: x.group(1) + str(len(N)), s); assert n == 1, (d, s)
    s = re.sub(r'<em>.*?</em>', lambda _: '<em>' + ' · '.join(e(Y(a, d)) for a in OZET) + '</em>', s)
    ul = '<ul class="arac sk-liste">' + ''.join(f'<li><b>{e(Y(a, d))}</b><span>{e(Y(b, d))}</span></li>' for a, b in N) + '</ul></details>'
    assert not re.search(r'iPhone|iPad|iOS|Android|Google|Apple|App Store|Türkiye', ul), d
    t = t.replace('<details class="sk" open>', '<details class="sk">', 1); t = t[:m.start()] + s + ul + t[m.start():]
    yaz(f'blogger/surum-2.1/{ad}.html', t)
    if d not in ('tr', 'en'): yaz(f'blogger/sayfalar/{ad}.html', t)
    # ana sayfa
    y = f'blogger/gelisim/ana/{d}.html'; h = oku(os.path.join(K, y))
    h, n = re.subn(r'(<a class="hap"[^>]*><b>[^<]*</b>Vizus )2\.[01]</a>', r'\g<1>2.1</a>', h); assert n == 1, d
    li = ''.join(f'<li class="kart"><span class="sim"><img src="https://cagataygulumser.github.io/vizus/img/ikon/{i}.webp" alt="" width="96" height="96" loading="lazy"></span><h3>{e(Y(b, d))}</h3><p>{e(Y(NOT[b], d))}</p></li>' for i, b in ANA)
    g = re.search(r'\nVizus 2\.1\s*[:：]\s*(.+)', oku(os.path.join(KAYNAK, f'_devir/surum-2.1/play/{YEREL.get(d, d)}.txt'))).group(1).strip(); GIRIS[d] = g[0].upper() + g[1:]
    def bol(x): return x.group(1) + x.group(2).replace('2.0', '2.1') + '</h2><p class="buyuk-yazi">' + e(GIRIS[d]) + '</p></div><ul class="yeni2">' + li + '</ul>'
    h, n = re.subn(r'(<div class="baslik-orta"><h2>)([^<]*2\.[01][^<]*)</h2><p class="buyuk-yazi">[^<]*</p></div><ul class="yeni2">.*?</ul>', bol, h, flags=re.S); assert n == 1, d
    yaz(y, h); print(d, len(N), re.sub('<[^>]+>', ' ', s)[:110], '|', GIRIS[d])
