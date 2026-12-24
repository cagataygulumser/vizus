"""Gizlilik politikasına "7 günlük PRO kodu isteği" bölümünü ekler, 15 dil.
Girdi: blogger/android-test/ (canlıdaki sayfalar). Çıktı: blogger/pro-kod-gizlilik/ (yayın günü Blogger'a yapıştırılır).
Metin formdaki aydınlatmayla aynıdır (uret.py M[dil]["ay"]). Kullanım: python3 gizlilik.py [gün]   (Aralık 2026 günü; tarih satırı değişir)"""
import os, re, sys, html
from uret import M, R, posta
e = html.escape
B = {'tr': '7 günlük PRO kodu isteği (web sitesi)', 'en': 'Request for the 7-day PRO code (website)', 'es': 'Solicitud del código PRO de 7 días (sitio web)', 'de': 'Anforderung des 7-Tage-PRO-Codes (Website)', 'pt': 'Pedido do código PRO de 7 dias (site)', 'it': 'Richiesta del codice PRO di 7 giorni (sito web)', 'ar': 'طلب رمز PRO لمدة 7 أيام (الموقع الإلكتروني)', 'az': '7 günlük PRO kodu sorğusu (veb-sayt)', 'fr': 'Demande du code PRO de 7 jours (site web)', 'zh': '索取 7 天 PRO 兑换码（网站）', 'ja': '7日間 PRO コードのお申し込み（ウェブサイト）', 'ko': '7일 PRO 코드 요청(웹사이트)', 'id': 'Permintaan kode PRO 7 hari (situs web)', 'ms': 'Permintaan kod PRO 7 hari (laman web)', 'hi': '7 दिन के PRO कोड का अनुरोध (वेबसाइट)'}
gun = sys.argv[1] if len(sys.argv) > 1 else None
out = os.path.join(R, 'blogger/pro-kod-gizlilik'); os.makedirs(out, exist_ok=True)
for d, bas in B.items():
    ad = {'tr': 'gizlilik', 'en': 'privacy'}.get(d, 'privacy-' + d) + '.html'
    t = open(os.path.join(R, 'blogger/android-test', ad), encoding='utf-8').read()
    kart = re.findall(r'<details class="sk yk"[^>]*>.*?</details>', t, re.S); assert len(kart) == 23 and 'id="android-test"' in kart[14], (d, len(kart))
    ic = ''.join(f'<p{"" if i == 0 else chr(32) + "style=" + chr(34) + "margin-top:.8em" + chr(34)}><b>{e(b)}:</b> {posta(x)}</p>' for i, (b, x) in enumerate(M[d]['ay'][1:]))
    yeni = f'<details class="sk yk" id="pro-kod"><summary><span class="sk-no">16</span><span class="sk-bas"><h2>{e(bas)}</h2></span><span class="sk-ok" aria-hidden="true"></span></summary><div class="yk-ic">{ic}</div></details>'
    i = t.index(kart[15]); once, son = t[:i], t[i:]
    son = re.sub(r'(<span class="sk-no">)(\d\d)', lambda m: m[1] + f'{int(m[2]) + 1:02d}', son)
    m = re.search(r'(yk-arac"><span>[^<]*?)23', once); once = once[:m.start()] + m[1] + '24' + once[m.end():]; t = once + yeni + son
    if gun:
        n = re.search(r'<p class="not">.*?</p>', t).group(0); assert n.count('24') == 1, n; t = t.replace(n, n.replace('24', gun), 1)
    assert re.findall(r'class="sk-no">(\d\d)', t) == [f'{x:02d}' for x in range(1, 25)], d
    open(os.path.join(out, ad), 'w', encoding='utf-8').write(t)
print('tamam', len(B), 'dil')
