"""1.5 sürüm günü: ana sayfa, destek ve yenilikler gövdelerinde hedefli cümle değişiklikleri.
Canlı gövdeler kaynak/surum15/canli/ altında (20 Ara 2026 Blogger'dan alındı). Her değişiklik tam bir kez bulunmalı.
Çıktı blogger/surum-1.5/<adres>.html. Gövdeyi YENİDEN ÜRETMEZ, yalnız cümle değiştirir."""
import json, os, re
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K))
N = json.load(open(os.path.join(K, 'notlar15.json')))
def reklam(l):  # uygulamadaki 1.5 notunun (xcstrings) reklam cümlesi
    s = N[l][7][1]
    if l == 'ja': return '。'.join(s.split('。')[:2]) + '。'  # ja: iki cümle (reklam + PRO'da yok)
    return re.split(r'(?<=[.。।])\s*', s, maxsplit=1)[0].strip()
# Ana sayfa "verileriniz" bölümü: ilk cümle (hesap + reklam yok) -> hesap cümlesi + reklam cümlesi
GIZ = {
 'en': ('Vizus needs no account and contains no ads or trackers.', 'Vizus needs no account.'),
 'es': ('Vizus no pide cuenta y no contiene anuncios ni rastreadores.', 'Vizus no pide cuenta.'),
 'de': ('Vizus verlangt kein Konto und enthält weder Werbung noch Tracker.', 'Vizus verlangt kein Konto.'),
 'pt': ('O Vizus não pede conta e não tem anúncios nem rastreadores.', 'O Vizus não pede conta.'),
 'it': ('Vizus non chiede un account e non contiene pubblicità né tracciamento.', 'Vizus non chiede un account.'),
 'ar': ('لا يطلب Vizus إنشاء حساب، ولا يحتوي على إعلانات أو أدوات تتبّع.', 'لا يطلب Vizus إنشاء حساب.'),
 'az': ('Vizus hesab açmağınızı istəmir, reklam və izləmə aləti yoxdur.', 'Vizus hesab açmağınızı istəmir.'),
 'fr': ('Vizus ne demande pas de compte et ne contient ni publicité ni pistage.', 'Vizus ne demande pas de compte.'),
 'zh': ('Vizus 不需要账户，没有广告，也不做跟踪。', 'Vizus 不需要账户。'),
 'ja': ('Vizus はアカウント不要で、広告やトラッキングもありません。', 'Vizus はアカウント不要です。'),
 'ko': ('Vizus는 계정이 필요 없고 광고나 추적 도구도 없습니다.', 'Vizus는 계정이 필요 없습니다.'),
 'id': ('Vizus tidak meminta akun dan tidak berisi iklan atau pelacakan.', 'Vizus tidak meminta akun.'),
 'ms': ('Vizus tidak memerlukan akaun dan tiada iklan atau penjejakan.', 'Vizus tidak memerlukan akaun.'),
 'hi': ('Vizus कोई खाता नहीं माँगता और इसमें न विज्ञापन हैं, न ट्रैकिंग।', 'Vizus कोई खाता नहीं माँगता।'),
}
DENEME = {  # günde 3 -> 2
 'en': [('three times a day', 'twice a day')], 'es': [('tres veces al día', 'dos veces al día')],
 'de': [('dreimal am Tag', 'zweimal am Tag')], 'pt': [('três vezes por dia', 'duas vezes por dia')],
 'it': [('tre volte al giorno', 'due volte al giorno')], 'ar': [('ثلاث مرات يوميًا', 'مرتين يوميًا')],
 'az': [('gündə üç dəfə', 'gündə iki dəfə')], 'fr': [('trois fois par jour', 'deux fois par jour')],
 'zh': [('每天可试用三次', '每天可试用两次')], 'ja': [('1日3回まで', '1日2回まで'), ('1 日 3 回まで', '1 日 2 回まで')],
 'ko': [('하루 세 번', '하루 두 번')], 'id': [('tiga kali sehari', 'dua kali sehari')],
 'ms': [('tiga kali sehari', 'dua kali sehari')], 'hi': [('दिन में तीन बार', 'दिन में दो बार'), ('रोज़ तीन बार', 'रोज़ दो बार')],
 'tr': [('günde üç kez', 'günde iki kez')],
}
ARAC = {'en': ('Lens Thickness Comparison', 'My Lens Catalogues'), 'es': ('Comparación de espesor de lentes', 'Mis catálogos de lentes'),
 'de': ('Glasdicken-Vergleich', 'Meine Glaskataloge'), 'pt': ('Comparação de espessura de lentes', 'Meus catálogos de lentes'),
 'it': ('Confronto spessore lenti', 'I miei cataloghi di lenti'), 'ar': ('مقارنة سماكة العدسات', 'كتالوجات العدسات'),
 'az': ('Linza Qalınlığı Müqayisəsi', 'Linza kataloqlarım'), 'fr': ("Comparaison d&#x27;épaisseur des verres", 'Mes catalogues de verres'),
 'zh': ('镜片厚度对比', '我的镜片目录'), 'ja': ('レンズの厚さ比較', 'マイレンズカタログ'), 'ko': ('렌즈 두께 비교', '내 렌즈 카탈로그'),
 'id': ('Perbandingan Ketebalan Lensa', 'Katalog Lensa Saya'), 'ms': ('Perbandingan Ketebalan Kanta', 'Katalog Kanta Saya'),
 'hi': ('लेंस मोटाई तुलना', 'मेरे लेंस कैटलॉग')}
def esc(s): return s.replace("'", '&#x27;')
def degistir(t, eski, yeni, ad, kez=None):
    for e in {eski, esc(eski)}:
        n = t.count(e)
        if n:
            assert kez is None or n == kez, (ad, eski, n)
            return t.replace(e, yeni if e == eski else esc(yeni)), n
    raise AssertionError((ad, 'bulunamadı', eski))
out = os.path.join(R, 'blogger/surum-1.5'); os.makedirs(out, exist_ok=True)
rapor = []
for l in GIZ:  # ana sayfalar (en + 13 dil)
    ad = l + '.html'; t = open(os.path.join(K, 'canli', ad)).read()
    t, _ = degistir(t, GIZ[l][0], GIZ[l][1] + (' ' if l not in ('zh', 'ja') else '') + reklam(l), ad, 1)
    for a, b in DENEME[l]:
        if a in t: t, n = degistir(t, a, b, ad); rapor.append(f'{ad}: deneme x{n}')
    ilk = re.search(r'<ul class="tik"><li>(?:<b>)?([^,<]+), ', t)
    assert ilk, ad
    t = t[:ilk.end()] + ', '.join(ARAC[l]) + ', ' + t[ilk.end():]
    # Kalınlık Karşılaştırma artık PRO: araç listesindeki satıra PRO rozeti
    a = f'<b>{ARAC[l][0]}</b><span>'
    n = t.count(a); rapor.append(f'{ad}: kalınlık PRO rozeti x{n}')
    t = t.replace(a, f'<b>{ARAC[l][0]}</b> <i class="pro">PRO</i><span>')
    open(os.path.join(out, ad), 'w').write(t)
DESTEK = {'destek.html': 'tr', 'destek-az.html': 'az', 'support.html': 'en', 'soporte.html': 'es', 'hilfe.html': 'de',
          'suporte.html': 'pt', 'assistenza.html': 'it', 'daam.html': 'ar'}
for ad, l in DESTEK.items():  # elle yazılmış destek sayfaları: yalnız deneme cümlesi
    t = open(os.path.join(K, 'canli', ad)).read()
    for a, b in DENEME[l] + ([('günde üç kez', 'günde iki kez')] if l == 'tr' else []) + ([('ثلاث مرات يوميًا', 'مرتين يوميًا')] if l == 'ar' else []):
        if a in t: t, n = degistir(t, a, b, ad); rapor.append(f'{ad}: deneme x{n}')
    open(os.path.join(out, ad), 'w').write(t)
for l in 'fr zh ja ko id ms hi'.split():  # repodaki support-xx (temadan uzaktan yüklenir)
    ad = f'support-{l}.html'; t = open(os.path.join(R, 'blogger/sayfalar', ad)).read()
    for a, b in DENEME[l] + ([('每天可试用三次', '每天可试用两次')] if l == 'zh' else []):
        if a in t: t, n = degistir(t, a, b, ad); rapor.append(f'{ad}: deneme x{n}')
    open(os.path.join(out, ad), 'w').write(t)
print('\n'.join(rapor))
