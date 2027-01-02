"""Kullanım koşullarına 08 numaralı "Satıcı ve satış bilgileri" bölümünü ekler (15 dil).

Önizleme:  python3 kaynak/yasal/satici.py onizleme <klasör>
Yayın:     python3 kaynak/yasal/satici.py yaz "<telefon>" "<adres>" GG.AA.2027
Telefon ve adresi yalnız Çağatay Bey verir. Yazılan dosyalar Blogger'a elle işlenir (terms-*, kosullar).
Aynı betik ikinci kez çalışınca bölümü yeniden yazar, numaraları kaydırmaz.
"""
import html, json, os, re, sys
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(KOK)
M = json.load(open('kaynak/yasal/satici.json', encoding='utf-8'))
AY = {'tr': ('Ocak', 'Şubat'), 'en': ('January', 'February'), 'es': ('enero', 'febrero'), 'de': ('Januar', 'Februar'), 'pt': ('janeiro', 'fevereiro'), 'it': ('gennaio', 'febbraio'),
      'ar': ('يناير', 'فبراير'), 'az': ('yanvar', 'fevral'), 'fr': ('janvier', 'février'), 'id': ('Januari', 'Februari'), 'ms': ('Januari', 'Februari'), 'hi': ('जनवरी', 'फ़रवरी')}


def dosya(d): return {'tr': 'blogger/surum-2.0/kosullar.html', 'en': 'blogger/surum-2.0/terms.html', 'ms': 'blogger/surum-2.1-canli/terms-ms.html'}.get(d, f'blogger/surum-2.0/terms-{d}.html')


def tarih(d, g, a, y):
    if d == 'zh': return f'{y} 年 {a} 月 {g} 日'
    if d == 'ja': return f'{y}年{a}月{g}日'
    if d == 'ko': return f'{y}년 {a}월 {g}일'
    ay = AY[d][a - 1]
    return {'es': f'{g} de {ay} de {y}', 'pt': f'{g}{"º" if g == 1 else ""} de {ay} de {y}', 'de': f'{g}. {ay} {y}', 'fr': f'{g}{"er" if g == 1 else ""} {ay} {y}'}.get(d, f'{g} {ay} {y}')


def bolum(d, tel, adr):
    if d != 'tr' and re.search(r'\d', tel): tel = '+90 ' + tel.lstrip('0'); adr += ', Türkiye'
    m = M[d]; e = 'destek@vizus.app' if d == 'tr' else 'support@vizus.app'; h = lambda s: html.escape(s, quote=False).replace('{e}', f'<a href="mailto:{e}">{e}</a>')
    iki = '：' if d in ('zh', 'ja') else ' : ' if d == 'fr' else ': '
    u = re.sub(r'[^+\d]', '', tel); u = '+9' + u if u.startswith('0') else u
    s = [(m['satici'], 'Seviye Gülümser'), (m['eposta'], h('{e}')), (m['adres'], f'<bdi>{html.escape(adr, quote=False)}</bdi>'), (m['telefon'], f'<a href="tel:{u}"><bdi dir="ltr">{html.escape(tel)}</bdi></a>' if u else html.escape(tel))]
    p = '<p>' + '<br>'.join(f'<b>{h(a)}</b>{iki}{b}' for a, b in s) + '</p>'
    return (f'<details class="sk yk" id="satici"><summary><span class="sk-no">08</span><span class="sk-bas"><h2>{h(m["baslik"])}</h2></span><span class="sk-ok" aria-hidden="true"></span></summary><div class="yk-ic">'
            + p + ''.join(f'<p style="margin-top:.8em"><b>{h(a)}</b><br>{h(b)}</p>' for a, b in m['p']) + '</div></details>')


def sayfa(d, tel, adr, tar):
    t = open(dosya(d), encoding='utf-8', newline='').read(); yeni = bolum(d, tel, adr)
    if 'id="satici"' in t: t = re.sub(r'<details class="sk yk" id="satici">.*?</details>', lambda _: yeni, t, flags=re.S)
    else:
        t = re.sub(r'(<span class="sk-no">)(\d\d)(</span>)', lambda m: m[1] + (m[2] if int(m[2]) < 8 else '%02d' % (int(m[2]) + 1)) + m[3], t)
        i = t.index('<span class="sk-no">09</span>'); i = t.rindex('<details', 0, i); t = t[:i] + yeni + t[i:]
        t, n = re.subn(r'(class="yk-arac"><span>)15', r'\g<1>16', t); assert n == 1, d
    t = t.replace('vizus@cagataygulumser.com', 'destek@vizus.app' if d == 'tr' else 'support@vizus.app')
    t, n = re.subn(r'(<p class="not">[^<:：]*[:：]\s*)[^<]*', lambda m: m[1] + tarih(d, *tar), t, count=1); assert n == 1, d
    no = re.findall(r'class="sk-no">(\d\d)', t); assert no == ['%02d' % i for i in range(1, 17)], (d, no)
    return t


if __name__ == '__main__':
    if sys.argv[1] == 'onizleme':
        for d in M: open(os.path.join(sys.argv[2], f'{d}.html'), 'w', encoding='utf-8').write(sayfa(d, '…', '…', (2, 1, 2027)))
    elif sys.argv[1] == 'yaz':
        tel, adr = sys.argv[2], sys.argv[3]; tar = tuple(map(int, sys.argv[4].split('.')))
        assert len(re.sub(r'\D', '', tel)) >= 10 and len(adr) > 15, 'telefon ya da adres eksik'
        for d in M: t = sayfa(d, tel, adr, tar); open(dosya(d), 'w', encoding='utf-8', newline='').write(t)
