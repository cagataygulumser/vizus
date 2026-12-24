"""Ana sayfa açılışına "Vizus PRO, 7 gün ücretsiz" düğmesini ekler (15 dil). ana20.py her çalıştığında ekle.py'den sonra yeniden çalıştırılır; tekrar çalıştırmak zararsızdır.
Metin formun başlığıdır (uret.py M[dil]["h1"]). Düğmeyi kaldırmak için: python3 ana_dugme.py kaldir"""
import os, re, sys
from html import escape as h
from uret import M, R
B, S = '<!--pro-dugme-->', '<!--/pro-dugme-->'
CSS = ('.v2 .sahne .indir{gap:14px 12px}.v2 .sahne .indir .kucuk{flex-basis:100%}'
       '.v2 a.pkd{display:inline-flex;align-items:center;gap:12px;height:54px;box-sizing:border-box;padding:0 18px;border-radius:9px;background:#0A5FD1;color:#fff;text-decoration:none;box-shadow:0 10px 22px -12px rgba(10,95,209,.7)}'
       '.v2 a.pkd:hover{background:#084FB0}.v2 a.pkd:focus-visible{outline:3px solid #FFD60A;outline-offset:2px}'
       '.pkd span{display:grid;gap:3px;line-height:1.1;white-space:nowrap}.pkd small{font-size:12.5px;font-weight:600}.pkd b{font-size:19px;font-weight:700;letter-spacing:-.01em}'
       '.pkd i{width:9px;height:9px;border:solid #fff;border-width:2.5px 2.5px 0 0;transform:rotate(45deg);flex:none}[dir=rtl] .pkd i{transform:rotate(-135deg)}'
       '@media(max-width:1100px){.v2 .sahne .indir{gap:12px 10px}.v2 .sahne .as-rozet{line-height:0}.v2 .sahne .as-rozet img{height:44px}.v2 a.pkd{height:44px;padding:0 13px;border-radius:8px}.pkd i{display:none}.pkd span{gap:2px}.pkd small{font-size:11px}.pkd b{font-size:16px}}')
for d in M:
    y = os.path.join(R, 'blogger/gelisim/ana', d + '.html'); t = open(y, encoding='utf-8').read()
    t = re.sub(re.escape(B) + '.*?' + re.escape(S), '', t, flags=re.S)
    if sys.argv[1:] != ['kaldir']:
        a, b = M[d]['h1']; b = b[0].upper() + b[1:]
        k = f'{B}<style>{CSS}</style><a class="pkd" href="/p/pro-kod.html{"" if d == "tr" else "?lang=" + d}#ana"><span><small dir="ltr">{h(a)}</small><b>{h(b)}</b></span><i aria-hidden="true"></i></a>{S}'
        i = t.index('<div class="indir">'); assert i < t.index('class="tut"'), d; j = t.index('</a>', i) + 4; t = t[:j] + k + t[j:]
    open(y, 'w', encoding='utf-8').write(t)
print('tamam', len(M), 'dil')
