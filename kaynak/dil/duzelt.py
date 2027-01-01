"""Dil düzeltmelerini (Ocak 2027 denetimi) canlı site dosyalarına uygular.

Her üreticiden (uret_araclar, uret_gelisim, yedek_govde, sayfa21 ...) SONRA çalıştırılır:
    python3 kaynak/dil/duzelt.py            # uygula
    python3 kaynak/dil/duzelt.py dene       # yalnız say, yazma
Kurallar kaynak/dil/<dil>.json içinde: [eski, yeni] ya da [eski, yeni, {"r":1,"yalniz":"düzenli ifade","haric":"..."}].
"r": eski bir düzenli ifadedir. Aynı betik ikinci kez çalışınca hiçbir şey değişmez.
"""
import glob, html, json, os, re, sys
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DILLER = 'tr en es de pt it ar az fr zh ja ko id ms hi'.split()
DS = {'es': 'soporte', 'de': 'hilfe', 'pt': 'suporte', 'it': 'assistenza', 'ar': 'daam', 'az': 'destek-az', 'tr': 'destek', 'en': 'support'}


def dosyalar(d):
    """Bir dilin canlı dosyaları ve o dilin tek dilli kaynakları."""
    F = glob.glob(f'blogger/gelisim/*/{d}.html') + glob.glob(f'blogger/araclar/{d}/*.html')
    if d == 'tr':
        F += ['blogger/surum-2.1/yenilikler.html', 'blogger/surum-2.1-canli/gizlilik.html', 'blogger/surum-2.0/kosullar.html', 'blogger/vizus-app/yedek/kitap.html'] + [f'blogger/gelisim/sayfa-{x}.html' for x in ('hesap', 'kitap-oku', 'android', 'okullar', 'pro-kod')]
    elif d == 'en':
        F += ['blogger/surum-2.1/whats-new.html', 'blogger/surum-2.1-canli/privacy.html', 'blogger/surum-2.0/terms.html', 'blogger/vizus-app/yedek/book.html']
    else:
        F += [f'blogger/surum-2.1/whats-new-{d}.html', f'blogger/sayfalar/whats-new-{d}.html', f'blogger/surum-2.1-canli/privacy-{d}.html',
              ('blogger/surum-2.1-canli/' if d == 'ms' else 'blogger/surum-2.0/') + f'terms-{d}.html']
    F += [f'blogger/vizus-app/yedek/{d}.html', f'blogger/vizus-app/yedek/{DS[d]}.html' if d in DS else f'blogger/sayfalar/support-{d}.html']
    F += [f'blogger/arama/{d}.json', f'kaynak/araclar/metin/{d}.json', f'kaynak/gelisim/bolum1/{d}.json']
    return sorted({f for f in F if os.path.exists(f)})


def bicimler(s):
    """Aynı yazının dosyalardaki yazılışları: düz, HTML ve JSON kaçışlı."""
    h = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    o = [s, h, h.replace('"', '&quot;'), h.replace('"', '&quot;').replace("'", '&#x27;'), h.replace('"', '&quot;').replace("'", '&#39;'),
         h.replace("'", '&#x27;'), h.replace("'", '&#39;'), json.dumps(s, ensure_ascii=False)[1:-1], json.dumps(h, ensure_ascii=False)[1:-1]]
    return o


def uygula(d, yaz=True):
    K = json.load(open(f'kaynak/dil/{d}.json', encoding='utf-8'))
    say = [0] * len(K); deg = []
    for f in dosyalar(d):
        t = e = open(f, encoding='utf-8', newline='').read()
        for i, k in enumerate(K):
            a, b, s = k[0], k[1], (k[2] if len(k) > 2 else {})
            if s.get('yalniz') and not re.search(s['yalniz'], f): continue
            if s.get('haric') and re.search(s['haric'], f): continue
            if s.get('r'):
                t, n = re.subn(a, b, t); say[i] += n
            else:
                gor = set()
                for x, y in zip(bicimler(a), bicimler(b)):
                    if x in gor: continue
                    gor.add(x)
                    if x in y:  # yeni biçim eskisini içeriyorsa, zaten düzeltilmiş olana dokunma
                        o = y.index(x); n = 0; c = []; son = 0
                        for m in re.finditer(re.escape(x), t):
                            if m.start() < son or t[max(0, m.start() - o):m.start() - o + len(y)] == y: continue
                            c += [t[son:m.start()], y]; son = m.end(); n += 1
                        t = ''.join(c) + t[son:]
                    else:
                        n = t.count(x)
                        if n: t = t.replace(x, y)
                    say[i] += n
        if t != e:
            deg.append(f)
            if f.endswith('.json'): json.loads(t)
            if yaz: open(f, 'w', encoding='utf-8', newline='').write(t)
    return K, say, deg


def gizlilik(d):
    """Gizlilik sayfasının 9. bölümü (yedekleme): İngilizce aslıyla aynı tek paragraf ve güncelleme tarihi."""
    Y = json.load(open('kaynak/dil/gizlilik-yedek.json', encoding='utf-8')).get(d)
    if not Y: return
    f = f'blogger/surum-2.1-canli/privacy-{d}.html'; t = e = open(f, encoding='utf-8', newline='').read()
    i = t.index('<span class="sk-no">09</span>'); a = t.index('<div class="yk-ic">', i) + len('<div class="yk-ic">'); b = t.index('</div>', a)
    t = t[:a] + '<p>' + html.escape(Y['metin'], quote=False) + '</p>' + t[b:]
    t = re.sub(r'(<p class="not">[^<]*?)' + re.escape(Y['tarih'][0]), lambda m: m[1] + Y['tarih'][1], t)
    if t != e: open(f, 'w', encoding='utf-8', newline='').write(t); print(d, 'gizlilik yedek bölümü')


def ortak():
    """gelisim.js içindeki çok dilli metinler (V) ve kılavuz bağlantısının adı."""
    f = 'blogger/gelisim/gelisim.js'; t = e = open(f, encoding='utf-8', newline='').read()
    i = t.index('var V={') + 6; V, n = json.JSONDecoder().raw_decode(t[i:])
    def uy(d, s, K):
        for k in K:
            o = k[2] if len(k) > 2 else {}
            if o.get('yalniz'): continue
            if o.get('r'): s = re.sub(k[0], k[1], s)
            elif k[0] in s and k[1] not in s: s = s.replace(k[0], k[1])
        return s
    gez = lambda d, x, K: uy(d, x, K) if isinstance(x, str) else [gez(d, y, K) for y in x] if isinstance(x, list) else {a: gez(d, y, K) for a, y in x.items()} if isinstance(x, dict) else x
    Y = {d: gez(d, x, json.load(open(f'kaynak/dil/{d}.json', encoding='utf-8'))) for d, x in V.items()}
    if Y != V:
        h = t[i:i + n]
        for d in V:
            for a, b in zip(duz(V[d]), duz(Y[d])):
                if a != b: h = h.replace(json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False))
        assert json.loads(h) == Y
        t = t[:i] + h + t[i + n:]
    if t != e: open(f, 'w', encoding='utf-8', newline='').write(t); print('gelisim.js')


def duz(x): return [x] if isinstance(x, str) else [y for z in (x.values() if isinstance(x, dict) else x) for y in duz(z)] if isinstance(x, (dict, list)) else []


if __name__ == '__main__':
    os.chdir(KOK); A = sys.argv[1:]; dene = 'dene' in A
    if not dene:
        for d in DILLER: gizlilik(d)
        ortak()
    for d in [x for x in A if x in DILLER] or DILLER:
        if not os.path.exists(f'kaynak/dil/{d}.json'): continue
        K, say, deg = uygula(d, not dene)
        print(d, 'kural', len(K), 'değişiklik', sum(say), 'dosya', len(deg))
        if 'bos' in A:
            for k, n in zip(K, say):
                if not n: print('   0:', k[0][:110])
