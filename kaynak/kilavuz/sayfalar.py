"""PDF'lerden site okuyucusunun dosyalarını üretir: kilavuz/okur/<k|h>-<no>-<1000|2000>.webp ve kilavuz/okur/icerik.json
Çalıştır: python3 kaynak/kilavuz/sayfalar.py <kılavuz.pdf> <hızlı başlangıç.pdf>   (netlik için küçültülmemiş PDF'ler verilir; pip install pymupdf pillow)
PDF yenilenince yeniden çalıştırılır; SURUM değiştirilir ki tarayıcılar eski görseli saklamasın."""
import json, os, re, sys, io
from concurrent.futures import ThreadPoolExecutor
import pymupdf
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); C = os.path.join(R, 'kilavuz/okur'); os.makedirs(C, exist_ok=True)
SURUM = '1'
AD = {'ı': 'i', 'ğ': 'g', 'ü': 'u', 'ş': 's', 'ö': 'o', 'ç': 'c', 'â': 'a', 'î': 'i'}
def adres(t):
    t = t.replace('İ', 'i').replace('I', 'ı').lower()
    return re.sub(r'[^a-z0-9]+', '-', ''.join(AD.get(c, c) for c in t)).strip('-')
def duz(t): return re.sub(r'\s+', ' ', t).strip()
def yuzde(r, s): return [round(100 * v, 2) for v in (r.x0 / s.width, r.y0 / s.height, r.width / s.width, r.height / s.height)]
is_ = []
def belge(yol, on):
    d = pymupdf.open(yol); say = []
    for p in d:
        sp = [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['size'] > 13]
        m = max(s['size'] for s in sp); ad = duz(' '.join(s['text'] for s in sp if s['size'] > m * .95))
        say.append({'ad': ad, 'm': duz(p.get_text()), 'b': []})
        for w in (2000, 1000): is_.append((p.get_pixmap(matrix=pymupdf.Matrix(w / p.rect.width, w / p.rect.width)).tobytes('ppm'), f'{on}-{p.number + 1}-{w}.webp'))
    return d, say
d, k = belge(sys.argv[1], 'k'); _, h = belge(sys.argv[2], 'h')
# içindekiler (4. sayfa): "ad, sayfa" çiftleri; kalın satırlar bölüm başlığıdır
sat = [t.strip() for t in d[3].get_text().split('\n') if t.strip()][3:-2]
cift = [(sat[i], int(sat[i + 1])) for i in range(0, len(sat), 2)]
BOLUM = ('Başlarken', 'Mağazada gösterin', 'Ölçü ve hesap', 'Eğitim ve sınav', 'Mevzuat ve Rehber', 'Mağazanıza göre ayarlayın', 'Sık sorulanlar ve iletişim')
no = {}; ic = []
for a, n in cift:
    assert 1 <= n <= len(d), (a, n)
    no.setdefault(a, n)
    if a in BOLUM: ic.append([a, n, adres(a), []])
    else: ic[-1][3].append([a, n, adres(a)])
assert [x[0] for x in ic] == list(BOLUM), [x[0] for x in ic]
yok = []
for p in d:
    for l in p.get_links():
        e = yuzde(l['from'], p.rect)
        if l.get('uri'): k[p.number]['b'].append(e + [l['uri'], l['uri'].replace('mailto:', '').replace('https://', '')]); continue
        t = re.sub(r'\s*\d+$', '', duz(p.get_textbox(l['from'] + (0, 3, 0, -3)))); s = re.search(r'(\d+)$', duz(p.get_textbox(l['from'] + (0, 3, 0, -3))))
        n = no.get(t) or (int(s.group(1)) if s else None)
        if n: k[p.number]['b'].append(e + [n, t])
        else: yok.append((p.number + 1, t))
print('bağlanan', sum(len(x['b']) for x in k), 'eşleşmeyen', yok)
def yaz(x):
    im = Image.open(io.BytesIO(x[0])); im.save(os.path.join(C, x[1]), quality=78, method=6); return im.size
with ThreadPoolExecutor(4) as t: boy = set(t.map(yaz, is_))
print(boy, sum(os.path.getsize(os.path.join(C, f)) for f in os.listdir(C)) // 1000000, 'MB')
json.dump({'s': SURUM, 'k': k, 'h': h, 'ic': ic}, open(os.path.join(C, 'icerik.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# indirilen PDF: içindekiler satırları doğru sayfaya gitsin (kaynak PDF'de hedefler kayıp), kenar çubuğunda içindekiler çıksın
y = os.path.join(R, 'kilavuz/vizus-kullanim-kilavuzu.pdf'); w = pymupdf.open(y); assert len(w) == len(d)
for p in w:
    hedef = [x for x in k[p.number]['b'] if isinstance(x[4], int)]; bag = [l for l in p.get_links() if not l.get('uri')]; assert len(hedef) == len(bag), p.number
    for l in bag:
        e = yuzde(l['from'], p.rect); x = min(hedef, key=lambda x: abs(x[0] - e[0]) + abs(x[1] - e[1]))
        w.xref_set_key(l['xref'], 'A', f'<</S/GoTo/D[{w.page_xref(x[4] - 1)} 0 R/XYZ 0 842 0]>>')
w.set_toc([s for a, n, _, alt in ic for s in [[1, a, n]] + [[2, b, m] for b, m, _ in alt]]); w.set_metadata({'title': 'Vizus Kullanım Kılavuzu', 'author': 'Vizus'})
w.save(y + '.yeni', garbage=3, deflate=True); w.close(); os.replace(y + '.yeni', y)
w = pymupdf.open(y); print('PDF', os.path.getsize(y), [(l['page'] + 1) for l in w[3].get_links()][:12], len(w.get_toc()))
