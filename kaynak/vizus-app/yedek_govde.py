"""Betik çalışmadan önce okunan sade gövdeler (arama motorları, yapay zekâ araçları): blogger/vizus-app/yedek/<sayfa>.html
Metin, ziyaretçinin gördüğü yeni gövdeden (blogger/gelisim/{ana,kitap}/<dil>.html) alınır; ayrı metin yazılmaz. tr.html temaya, öbürleri aynı adlı Blogger sayfasına konur.
gelisim.js gövdeyi yenisiyle değiştirir; sayfa başlığını tema korur (tema_yama.js)."""
import html, json, os, re
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = R + '/blogger/vizus-app/yedek'; os.makedirs(O, exist_ok=True)
DIL = 'tr en es de pt it ar az fr zh ja ko id ms hi'.split(); PLAY = 'https://play.google.com/store/apps/details?id=com.gulumser.vizus'
_j = open(R + '/blogger/gelisim/gelisim.js', encoding='utf8').read(); V = json.JSONDecoder().raw_decode(_j, _j.index('var V={') + 6)[0]
KES = {'svg', 'style', 'script', 'button', 'small', 'video', 'table', 'i'}; BLOK = {'h1': 'h1', 'h2': 'h2', 'h3': 'h3', 'p': 'p', 'li': 'li', 'summary': 'div', 'blockquote': 'blockquote', 'figcaption': 'p', 'ul': 'ul', 'ol': 'ol', 'section': 'section'}
class S(HTMLParser):
    def __init__(s, d): super().__init__(convert_charrefs=True); s.o = []; s.kes = 0; s.d = d; s.a = None; s.sec = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in KES: s.kes += 1
        if s.kes: return
        if t == 'a':
            s.a = a.get('href'); s.o.append(f'<a href="{html.escape(s.a)}">')
        elif t == 'img' and s.a and 'apps.apple.com' in s.a: s.o.append(html.escape(a['alt']) + '</a> · <a href="' + html.escape(PLAY) + '">' + html.escape(V[s.d]['pl']['ra']))
        elif t == 'br': s.o.append(' ')
        elif t in BLOK: s.o.append('<' + BLOK[t] + '>')
        elif t in ('b', 'strong'): s.o.append('<b>')
        elif t in ('div', 'span', 'i'): s.o.append(' ')
    def handle_endtag(s, t):
        if t in KES: s.kes -= 1; return
        if s.kes: return
        if t == 'a': s.o.append('</a> '); s.a = None
        elif t in BLOK: s.o.append('</' + BLOK[t] + '>')
        elif t in ('b', 'strong'): s.o.append('</b> ')
        elif t in ('div', 'span', 'i'): s.o.append(' ')
    def handle_data(s, x):
        if not s.kes: s.o.append(html.escape(x, quote=False))
L = json.load(open(R + '/kaynak/araclar/liste.json', encoding='utf8'))
def araclar(d):
    o = []
    for g, ad in L[d]['grup'].items():
        a = [x for x in L[d]['arac'].values() if x['grup'] == g]
        if a: o.append(f'<h3>{html.escape(ad, quote=False)}</h3><ul>' + ''.join(f"<li><b>{html.escape(x['ad'], quote=False)}</b>{' (PRO)' if x['pro'] else ''}: {html.escape(x['kisa'], quote=False)}</li>" for x in a) + '</ul>')
    return ''.join(o)
def sade(t, d):
    # hekim sözü (izne bağlı, kaldırılabilir) ve sık değişen mağaza puanı konmaz
    t = re.sub(r'<!--soz-->.*?<!--/soz-->', '', t, flags=re.S); t = re.sub(r'<section(?:(?!</section>).)*data-video(?:(?!</section>).)*</section>', '', t, flags=re.S)
    p = S(d); p.feed('<section>' + t[t.index('<h1'):]); x = re.sub(r'\s+', ' ', ''.join(p.o))
    for _ in range(4): x = re.sub(r'<(a|b|p|li|ul|ol|div|section)(?: [^>]*)?>\s*</\1>', ' ', x)
    x = re.sub(r'\s*(</?(?:h\d|p|li|ul|ol|div|section|blockquote)>)\s*', r'\1', x).replace('</section>', '</section>\n'); x = re.sub(r' +(</a>)', r'\1', x)
    x = re.sub(r'<section><h2>[^<]*</h2></section>\n', '', x)
    x = re.sub(r'(<a [^>]*>) +', r'\1', x); x = re.sub(r'</a>\s*<a', '</a> · <a', x); x = re.sub(r'([^\s>])<a ', r'\1 · <a ', x); x = re.sub(r'</?section>', lambda m: '', x); x = x.replace('</p></a> · ', '</p></a>'); return '<article class="metin">' + x.strip() + '</article>'
if __name__ == '__main__':
    for d in DIL:
        for k, ad in (('ana', d), ('kitap', {'tr': 'kitap', 'en': 'book'}.get(d))):
            if not ad: continue
            x = sade(open(f'{R}/blogger/gelisim/{k}/{d}.html', encoding='utf8').read(), d)
            if k == 'ana': g = re.search(r'(?:<a href="/p/arac\.html\?(?:lang=\w+&amp;)?grup=\w+">[^<]*</a>(?: · )?){6,}', x); assert g, d; x = x.replace(g[0], araclar(d))
            open(f'{O}/{ad}.html', 'w', encoding='utf8').write(x + '\n'); print(ad, len(x), x.count('<section'), x.count('</section>'))
