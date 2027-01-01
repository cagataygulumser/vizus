"""On beş destek gövdesi: Android artık Google Play'de. CANLI gövde alınır → blogger/vizus-app/yedek/<sayfa>.html
Kullanım: python3 destek_android.py <canlı gövdeler json>. Cümleler gelisim.js'teki pl.s ve pl.c ile aynıdır (betik aynısını yazar)."""
import html, json, re, sys
from yedek_govde import V, O, PLAY, R
P = json.load(open(sys.argv[1], encoding='utf8')); D = {'destek': 'tr', 'support': 'en', 'soporte': 'es', 'hilfe': 'de', 'suporte': 'pt', 'assistenza': 'it', 'daam': 'ar', 'destek-az': 'az'}
S = {f'support-{d}': d for d in 'fr zh ja ko id ms hi'.split()}  # bu yedisi depodan yüklenir (blogger/sayfalar)
Y = lambda ad: f'{R}/blogger/sayfalar/{ad}.html'
for ad, d in (D | S).items():
    t = P[ad + '.html'] if ad in D else open(Y(ad), encoding='utf8').read(); eski = len(t); pl = V[d]['pl']; e = lambda x: html.escape(x, quote=False); A = ['destek', 'support'][d != 'tr'] + '@vizus.app'
    m = re.search(r'(<details id="[^"]+"><summary><span>([^<]*)</span></summary><p>)((?:(?!</p>).)*)(</p></details>\s*<details id="android"><summary><span>([^<]*)</span></summary><p>)(.*?)</p>', t, re.S); assert m and 'apps.apple.com/app' in m[3], ad
    c = pl['c'].split('{}'); t = t.replace(m[0], f"{m[1]}{m[3]} {e(c[0])}<a href=\"{html.escape(PLAY)}\">Google Play</a>{e(c[1])}{m[4]}{e(pl['s'])}</p>")
    def ld(j):
        x = json.loads(j[2]); q = x['mainEntity']; n = 0
        for i, k in enumerate(q):
            if re.search('Android|安卓', k['name']): k['acceptedAnswer']['text'] = pl['s']; q[i - 1]['acceptedAnswer']['text'] += ' ' + 'Google Play'.join(c); n += 1
        assert n == 1, ad; return j[1] + json.dumps(x, ensure_ascii=False).replace('</', '<\\/') + j[3]
    t, n = re.subn(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, t, flags=re.S); assert n == (ad in D) or ad in S, (ad, n)
    t = t.replace('vizus@cagataygulumser.com', A); assert 'vizus@cagat' not in t
    open(f'{O}/{ad}.html' if ad in D else Y(ad), 'w', encoding='utf8').write(t); print(ad, eski, len(t))
