"""2.1 araç sayfaları (31 Aralık 2026): liste.json ve metin/<dil>.json'u yayındaki 2.1 ile eşitler, araçların "2.1 ile gelenler" notlarını yeni21.json'a yazar.
Çeviriler uygulamanın kendi metinlerinden (Localizable.xcstrings) gelir. Tekrar çalıştırılabilir. Ardından: araclar/uret_araclar.py, arama/uret_arama.py."""
import json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(B)); KD = os.environ.get('VIZUS_KAYNAK', '/home/user/vizus-kaynak')
S = json.load(open(KD + '/Vizus/Localizable.xcstrings', encoding='utf8'))['strings']; YEREL = {'pt': 'pt-BR', 'zh': 'zh-Hans'}
def Y(k, d): return k if d == 'tr' else S[k]['localizations'][YEREL.get(d, d)]['stringUnit']['value']
oku = lambda y: json.load(open(os.path.join(R, y), encoding='utf8'))
def yaz(y, v):
    p = os.path.join(R, y); ham = open(p, encoding='utf8').read() if os.path.exists(p) else ''
    gir = 1 if ham[:3] == '{\n ' and ham[3] != ' ' else 2 if ham[:2] == '{\n' else None
    open(p, 'w', encoding='utf8').write(json.dumps(v, ensure_ascii=False, indent=gir) + ('\n' if ham.endswith('\n') else ''))
L = oku('kaynak/araclar/liste.json'); T = open(KD + '/Vizus/Model/Katalog.swift', encoding='utf8').read()
AD = {i: (a, k) for i, a, k in re.findall(r'Arac\(id: "([a-z0-9-]+)", ad: "([^"]*)", kisa: "([^"]*)"', T)}
SONRAKI = {'atolye'}  # yeni adı 2.2 ile çıkar
PRO = ('sikayet', 'bilgikarti', 'lensmetre', 'defter')
YENI = [('prizmali', 'egitim', 'atolye'), ('boslukdoldur', 'oyun', 'transpozekosu'), ('optikcark', 'oyun', 'kelime'), ('terimmerdiven', 'oyun', 'optikcark'),
        ('buyukgoster', 'erisim', None), ('yazarakkonus', 'erisim', 'buyukgoster'), ('telefonkolay', 'erisim', 'yazarakkonus')]
DISI = {'optikcark': 'ar zh ja ko hi'.split(), 'terimmerdiven': 'zh ja ko hi'.split()}  # uygulamada bu dillerde yok (dilUygun)
NOT = {'defter': ['Kapsamlı Defterim', 'Notları sesle yazın'], 'sunum': ['Televizyonda gösterin'], 'studyo': ["Stüdyo'da yeni sahneler", 'Eski ve yeni numara yan yana', 'Televizyonda gösterin'],
       'musteridosya': ['Alınmayan gözlükler', 'Araçlar birbirine bağlandı', 'Notları sesle yazın'], 'muayenenotu': ['Notları sesle yazın'], 'guneskat': ['Yeni Güneş Gözlüğü Rehberi'],
       'formuller': ['Hesap sonucunu anlayın'], 'pdolcer': ['PD Ölçer daha dikkatli'], 'atlas3b': ['Yeni 3B Göz Modeli'], 'gorus': ["Böyle Görüyor'da yedi yeni durum"],
       'sikayet': ["Şikâyet Çözücü'de canlandırmalar", 'Müşterinin sözüyle arama'], 'gunler': ["Önemli Günler'de takvim"], 'prizmali': ['Prizmalı Reçete Atölyesi']}
i = open(KD + '/Vizus/Model/SurumYenilikleri.swift', encoding='utf8').read(); i = i[i.index('static let notlar'):]
N = dict(re.findall(r'\("[^"]+", "([^"]+)", "([^"]+)"\)', i[:i.index('\n    ]')]))
YIRMIBIR = {'tr': 'Yirmi bir farklı fundus tablosu.', 'en': 'Twenty-one different fundus pictures.', 'es': 'Veintiún cuadros de fondo de ojo distintos.', 'de': 'Einundzwanzig verschiedene Fundusbilder.',
 'pt': 'Vinte e uma imagens diferentes de fundo de olho.', 'it': 'Ventuno diversi quadri del fondo.', 'ar': 'إحدى وعشرون صورة مختلفة لقاع العين.', 'az': 'İyirmi bir fərqli göz dibi şəkli.',
 'fr': "Vingt et une images de fond d'œil différentes.", 'zh': '二十一种不同的眼底图像。', 'ja': '21 種類の眼底像。', 'ko': '스물한 가지 안저 그림.', 'id': 'Dua puluh satu gambaran fundus berbeda.',
 'ms': 'Dua puluh satu gambaran fundus berbeza.', 'hi': 'इक्कीस अलग-अलग फ़ंडस चित्र।'}
nokta = lambda s, d: s if s[-1] in '.。।!?؟？' else s + {'zh': '。', 'ja': '。', 'hi': '।'}.get(d, '.')
yeni21 = {}
for d, v in L.items():
    A = v['arac']; v['grup'].setdefault('erisim', Y('Erişilebilirlik', d))
    for j, a in A.items():
        ad = Y(AD[j][0], d)
        if j not in SONRAKI and a['ad'] != ad: print('ad', d, j, a['ad'], '->', ad); a['ad'] = ad
        if j in PRO: a['pro'] = True
    for j, g, once in YENI:
        if d in DISI.get(j, []) or j in A: continue
        a = {'ad': Y(AD[j][0], d), 'kisa': Y(AD[j][1], d), 'grup': g, 'pro': False}
        if g == 'oyun' and j == 'boslukdoldur': a['sinirli'] = True
        s = list(A.items()); k = next((n + 1 for n, x in enumerate(s) if x[0] == once), len(s)); s.insert(k, (j, a)); A = v['arac'] = dict(s)
    M = oku(f'kaynak/araclar/metin/{d}.json'); y = lambda k: nokta(Y(k, d), d)
    M['fundusavci']['ozellik'][0][1] = YIRMIBIR[d]
    ek = y('Beş kısa soru, fotoğrafın sonucunu denetler.'); o = M['yuzsekli']['ozellik'][0]
    if ek not in o[1]: o[1] += ('' if d in ('zh', 'ja') else ' ') + ek
    if 'yeni21' not in M['t-kornokta']:
        M['t-kornokta'] = {'yeni21': 1, 'ne': y('Nokta yana kayar. Işığı görme sinirinin çıktığı yere düşünce kaybolur. Bu olağandır ve herkeste vardır.'), 'ozellik': M['t-kornokta']['ozellik'][1:],
            'nasil': [y(k) for k in ('Telefonu yan çevirin; test o zaman başlar.', 'Bakış artıda kalsın.', 'Nokta kaybolunca ekrana dokunun', 'Geri gelince yine dokunun')]}
        M['t-ardil'] = {'yeni21': 1, 'ne': y('Yorulan renk hücreleri kısa süre karşıt rengi gösterir. Olağandır.'), 'ozellik': [M['t-ardil']['ozellik'][0], M['t-ardil']['ozellik'][2]],
            'nasil': [y('20 saniye ortadaki noktaya bakın. Sonra resim siyah beyaza döner; yine de kısa süre renkli görünebilir.'), y('Göz kırpabilirsiniz; bakış noktadan ayrılmasın.')]}
        M['t-baskin'] = {'yeni21': 1, 'ne': y('Baskın göz bilgisi; fotoğraf, atıcılık ve monovizyon kontakt lens ya da göz içi mercek planlamasında kullanılır.'),
            'nasil': [y('Karttaki delikten uzaktaki feneri ortalayın.'), y('Hangi göz açıkken hedef delikte kaldı?')]}
    M['buyukgoster'] = {'ne': nokta(Y(AD['buyukgoster'][1], d), d)}; yaz(f'kaynak/araclar/metin/{d}.json', M)
    h = open(f'{R}/blogger/gelisim/ana/{d}.html', encoding='utf8').read(); b = re.search(r'<h2>([^<]*2\.1[^<]*)</h2><p class="buyuk-yazi">', h).group(1)
    yeni21[d] = {'b': b, 'n': {j: [[Y(k, d), Y(N[k], d)] for k in x] for j, x in NOT.items()}}
    assert not re.search(r'iPhone|iPad|iOS|Android', json.dumps(yeni21[d])), d
    print(d, len(A), v['grup']['erisim'], '|', b)
yaz('kaynak/araclar/liste.json', L); open(R + '/kaynak/araclar/yeni21.json', 'w', encoding='utf8').write(json.dumps(yeni21, ensure_ascii=False, indent=1) + '\n')
# Ana sayfa: "PRO araçları:" cümlesi ve bölüm sayıları
SIRA = 'studyo sunum simulator sikayet kalinlikkarsi pdolcer tarayici deneme miyopikontrol camkatalog lensmetre bilgikarti iol evre reksis indirekt kamera cizim'.split()
from html import escape
for d, v in L.items():
    p = f'{R}/blogger/gelisim/ana/{d}.html'; h = open(p, encoding='utf8').read(); A = v['arac']
    assert all(A[j]['pro'] for j in SIRA) and {j for j in A if A[j]['pro']} - set(SIRA) == {'musteridosya', 'defter'}, {j for j in A if A[j]['pro']} ^ set(SIRA)
    h, n = re.subn(r'(</table><p class="kucuk"[^>]*><b>[^<]*</b> )[^<]*(</p>)', lambda m: m[1] + ', '.join(escape(A[j]['ad'], quote=False) for j in SIRA) + '.' + m[2], h); assert n == 1, d
    m0 = re.search(r'<tr><th scope="row">' + re.escape(escape(A['musteridosya']['ad'], quote=False)) + r'</th>.*?</tr>', h, re.S)[0]; m1 = m0.replace(escape(A['musteridosya']['ad'], quote=False), escape(A['defter']['ad'], quote=False))
    if m1 not in h: h = h.replace(m0, m0 + m1, 1)
    say = lambda g: sum(1 for a in A.values() if a['grup'] == g and not a.get('ic'))
    h, n = re.subn(r'(\?(?:lang=\w+&amp;)?grup=(\w+)"><span class="sim">.*?<small>\D*)(\d+)', lambda m: (print(d, m[2], m[3], '->', say(m[2])) if int(m[3]) != say(m[2]) else None) or m[1] + str(say(m[2])), h); assert n >= 8, (d, n)
    open(p, 'w', encoding='utf8').write(h)
