#!/usr/bin/env python3
"""26 Aralık 2026: site ile yayındaki 2.0 arasındaki farkların düzeltmesi (kaynak ve çıktı birlikte).
1) PRO tablosu: eşel uzaktan kumandası PRO'suz günde 2 kez denenir (ProMagaza.kumanda).
2) App Store puanı: değerlendirme sayısı (guncelle_puan.py ile aynı kaynak).
3) Kırmızı-Yeşil (Duokrom) Testi: uygulamada harf değil halka var, mesafe 1–2 metre; 15 dil.
4) Optisyenlik 101, 1. bölüm (Türkçe): "banko" geçen dört paragraf uygulamadaki güncel metinle.
Bir kez çalıştırılır; ikinci çalıştırmada değişecek yer bulamazsa durur."""
import json, os, re, sys, zlib
from html import escape
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIL = "tr en es de pt it ar az fr zh ja ko id ms hi".split()
oku = lambda p: open(os.path.join(K, p), encoding='utf-8').read()
def yaz(p, t): open(os.path.join(K, p), 'w', encoding='utf-8').write(t)
def degis(p, ciftler, en_az=1):
    t = oku(p); n = 0
    for a, b in ciftler:
        for x, y in {(a, b), (escape(a, quote=False), escape(b, quote=False)), (escape(a), escape(b)),
                     (json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])}:
            if x in t: n += t.count(x); t = t.replace(x, y)
    assert n >= en_az, (p, n)
    yaz(p, t); return n

# 1) PRO tablosu
p = 'kaynak/surum20/ana20.py'
degis(p, [("[(a[k], 0, 1) for k in ('defter', 'kumanda', 'marka', 'kaydet', 'reklamsiz')]",
           "[(a[k], a['gunde'] if k == 'kumanda' else 0, 1) for k in ('defter', 'kumanda', 'marka', 'kaydet', 'reklamsiz')]")])
for d in DIL:
    p = f'blogger/gelisim/ana/{d}.html'; t = oku(p)
    satir = re.findall(r'<tr><th scope="row">.*?</tr>', re.search(r'<tbody>(.*?)</tbody>', t, re.S).group(1), re.S)
    assert len(satir) == 8, (d, len(satir))
    gunde = re.search(r'</th><td>(.*?)</td>', satir[1]).group(1)
    assert '<td>–</td>' in satir[4] and gunde != '–', d
    yaz(p, t.replace(satir[4], satir[4].replace('<td>–</td>', f'<td>{gunde}</td>', 1)))

# 2) Puan
ADET, TARIH = 15, '26 Aralık 2026'
P = json.loads(oku('kaynak/gelisim/puan.json')); eski = P['tr']['adet']
P['tr']['adet'] = ADET; P['tr']['tarih'] = TARIH
yaz('kaynak/gelisim/puan.json', json.dumps(P, ensure_ascii=False, indent=1))
degis('blogger/gelisim/ana/tr.html', [(P['tr']['say'].replace('{n}', str(eski)), P['tr']['say'].replace('{n}', str(ADET)))])

# 3) Duokrom
DUO = {
 'tr': [('zemin üzerindeki harflerden hangisinin', 'zemin üzerindeki halkalardan hangisinin'), ('Harfler iki renkte yan yana.', 'Halkalar iki renkte yan yana.'),
        ('Gözlükle, ekrana birkaç metre uzaktan bakın.', 'Ekrana 1–2 metre uzaktan bakın; gözlükle ya da gözlüksüz yapılabilir.'), ('hangi taraftaki harflerin daha net', 'hangi taraftaki halkaların daha net')],
 'en': [('Seeing whether the letters look sharper', 'Seeing whether the rings look sharper'), ('Letters in two colours side by side.', 'Rings on two colours side by side.'),
        ('Wearing glasses, look at the screen from a few metres away.', 'Look at the screen from 1–2 metres away, with or without glasses.')],
 'es': [('Ver si las letras se ven más nítidas sobre', 'Ver si los anillos se ven más nítidos sobre'), ('Letras en dos colores lado a lado.', 'Anillos sobre dos colores, lado a lado.'),
        ('Con las gafas puestas, mire la pantalla desde unos metros.', 'Mire la pantalla desde 1–2 metros, con o sin gafas.')],
 'de': [('Ob die Buchstaben auf rotem', 'Ob die Ringe auf rotem'), ('Buchstaben in zwei Farben nebeneinander.', 'Ringe auf zwei Farben nebeneinander.'),
        ('Schauen Sie mit Brille aus einigen Metern auf den Bildschirm.', 'Schauen Sie aus 1–2 Metern auf den Bildschirm, mit oder ohne Brille.')],
 'pt': [('Ver se as letras ficam mais nítidas no fundo', 'Ver se os anéis ficam mais nítidos no fundo'), ('Letras em duas cores, lado a lado.', 'Anéis em duas cores, lado a lado.'),
        ('De óculos, olhe para a tela a alguns metros.', 'Olhe para a tela a 1–2 metros, com ou sem óculos.')],
 'it': [('Vedere se le lettere sono più nitide sullo sfondo', 'Vedere se gli anelli sono più nitidi sullo sfondo'), ('Lettere su due colori affiancati.', 'Anelli su due colori affiancati.'),
        ('Con gli occhiali, guarda lo schermo da qualche metro.', 'Guarda lo schermo da 1–2 metri, con o senza occhiali.')],
 'ar': [('رؤية ما إذا كانت الحروف أوضح', 'رؤية ما إذا كانت الحلقات أوضح'), ('حروف على لونين جنبًا إلى جنب.', 'حلقات على لونين جنبًا إلى جنب.'),
        ('بالنظارة، انظر إلى الشاشة من بضعة أمتار.', 'انظر إلى الشاشة من 1–2 متر، بالنظارة أو بدونها.')],
 'az': [('Hərflərin qırmızı və ya yaşıl fonda', 'Halqaların qırmızı və ya yaşıl fonda'), ('İki rəngdə yan-yana hərflər.', 'İki rəngdə yan-yana halqalar.'),
        ('Eynəklə ekrana bir neçə metrdən baxın.', 'Ekrana 1–2 metrdən baxın; eynəklə və ya eynəksiz.')],
 'fr': [('Voir si les lettres sont plus nettes sur le fond rouge', 'Voir si les anneaux sont plus nets sur le fond rouge'), ('Lettres sur deux couleurs côte à côte.', 'Anneaux sur deux couleurs côte à côte.'),
        ("Avec les lunettes, regardez l'écran à quelques mètres.", "Regardez l'écran à 1–2 mètres, avec ou sans lunettes.")],
 'zh': [('看字母在红色还是绿色背景上更清晰', '看圆环在红色还是绿色背景上更清晰'), ('两种颜色上的字母并排显示。', '两种颜色上的圆环并排显示。'),
        ('戴着眼镜，从几米外看屏幕。', '从 1–2 米外看屏幕，戴不戴眼镜均可。')],
 'ja': [('文字が赤い背景と緑の背景のどちらで', 'リングが赤い背景と緑の背景のどちらで'), ('2 色の背景に文字を並べて表示します。', '2 色の背景にリングを並べて表示します。'),
        ('眼鏡をかけて、数メートル離れて画面を見ます。', '1〜2メートル離れて画面を見ます。眼鏡はかけても外してもかまいません。')],
 'ko': [('글자가 빨간 바탕과 초록 바탕 중', '고리가 빨간 바탕과 초록 바탕 중'), ('두 색 바탕의 글자를 나란히 보여 줍니다.', '두 색 바탕의 고리를 나란히 보여 줍니다.'),
        ('안경을 쓰고 몇 미터 떨어져 화면을 봅니다.', '1–2미터 떨어져 화면을 봅니다. 안경은 써도 되고 벗어도 됩니다.')],
 'id': [('Melihat apakah huruf lebih tajam', 'Melihat apakah cincin lebih tajam'), ('Huruf pada dua warna berdampingan.', 'Cincin pada dua warna berdampingan.'),
        ('Dengan kacamata, lihat layar dari beberapa meter.', 'Lihat layar dari jarak 1–2 meter, dengan atau tanpa kacamata.')],
 'ms': [('Melihat apakah huruf lebih tajam', 'Melihat apakah cincin lebih tajam'), ('Huruf pada dua warna bersebelahan.', 'Cincin pada dua warna bersebelahan.'),
        ('Dengan cermin mata, lihat skrin dari beberapa meter.', 'Lihat skrin dari jarak 1–2 meter, dengan atau tanpa cermin mata.')],
 'hi': [('अक्षर लाल या हरी पृष्ठभूमि पर', 'वलय लाल या हरी पृष्ठभूमि पर'), ('दो रंगों पर अक्षर साथ-साथ।', 'दो रंगों पर वलय साथ-साथ।'),
        ('चश्मा पहनकर कुछ मीटर दूर से स्क्रीन देखें।', 'स्क्रीन को 1–2 मीटर दूर से देखें; चश्मे के साथ या बिना।')],
}
for d in DIL:
    for p in (f'kaynak/araclar/metin/{d}.json', f'blogger/araclar/{d}/t-duokrom.html'):
        n = degis(p, DUO[d], en_az=len(DUO[d])); assert n >= len(DUO[d]), (p, n)
if os.path.exists(os.path.join(K, 'kaynak/araclar/yazim/tr2.txt')): degis('kaynak/araclar/yazim/tr2.txt', DUO['tr'], en_az=0)

# 4) 1. bölüm, Türkçe: uygulamadaki güncel kitap dosyasından
kitap = sys.argv[1] if len(sys.argv) > 1 else None
if kitap:
    g = json.loads(zlib.decompress(open(kitap, 'rb').read(), -15).decode('utf-8'))
    def duz(o, out):
        if isinstance(o, str): out.append(o)
        elif isinstance(o, list): [duz(x, out) for x in o]
        elif isinstance(o, dict): [duz(x, out) for x in o.values()]
        return out
    s = json.loads(oku('kaynak/gelisim/bolum1/tr.json'))
    yeni = [x for x in duz([b for b in g['bolumler'] if b['id'] == s['id']][0], []) if len(x) > 25]
    eski = [x for x in duz(s['kesitler'], []) if len(x) > 25 and 'banko' in x.lower()]
    import difflib
    cift = []
    for e in eski:
        m = difflib.get_close_matches(e, yeni, 1, 0.8); assert m and 'banko' not in m[0].lower(), e[:60]
        cift.append((e, m[0])); print('  1. bölüm:', e[:50], '→', [m[0][i1:i2] for t_, _, _, i1, i2 in difflib.SequenceMatcher(None, e, m[0]).get_opcodes() if t_ != 'equal'])
    degis('kaynak/gelisim/bolum1/tr.json', cift, en_az=len(cift))
    for p in ('blogger/gelisim/kitap-oku/tr.html', 'blogger/gelisim/kitap/tr.html'):
        t = oku(p)
        for e, y in cift:
            # çıktıda paragraf parçalanmış olabilir: cümle cümle değiştir
            for ec, yc in zip(re.split(r'(?<=[.!?…]) ', e), re.split(r'(?<=[.!?…]) ', y)) if len(re.split(r'(?<=[.!?…]) ', e)) == len(re.split(r'(?<=[.!?…]) ', y)) else [(e, y)]:
                if ec != yc:
                    for x, z in {(ec, yc), (escape(ec, quote=False), escape(yc, quote=False)), (escape(ec), escape(yc))}: t = t.replace(x, z)
        yaz(p, t)
print('tamam')
