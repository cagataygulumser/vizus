"""2.0 yasal sayfaları, 15 dil. Çıktı blogger/surum-2.0/{gizlilik,kosullar,privacy,terms,privacy-xx,terms-xx}.html
TR/EN: _devir/reklam-surumu/site metinleri (yasal/) + 2.0 ekleri: otomatik yedek, büyük ekranda göster, oyun sınırı, ömür boyu PRO.
13 dil: uygulamadaki yasal metin + surum15/yasal_diller.py (iOS/Android ekleri).
Kullanım: python3 yasal20.py "<gün>" [ocak]   (ör. 28; yayın ocağa kalırsa ikinci sözcük)"""
import os, re, sys, json, html, importlib.util
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K))
sys.path.insert(0, K); from ortak20 import KAYNAK, Y; UYG = os.path.join(KAYNAK, 'Vizus'); OCAK = 'ocak' in sys.argv[2:]; GUN = sys.argv[1] if len(sys.argv) > 1 else '{GÜN}'
e = html.escape; E_POSTA = 'vizus@cagataygulumser.com'
X = json.load(open(os.path.join(UYG, 'Localizable.xcstrings'), encoding='utf-8'))['strings']
DILLER = json.load(open(os.path.join(R, 'kaynak', 'diller.json'), encoding='utf-8'))
prof = open(os.path.join(UYG, 'Arayuz/ProfilGorunumu.swift'), encoding='utf-8').read()
def swift(s): return s.replace('\\"', '"').replace('\\n', '\n')
def yasal(tur):
    blok = prof[re.search(r'case \.%s:\s*return \[' % tur, prof).start():]
    blok = blok[:blok.index(']\n')]
    return re.findall(r'\("((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\)', blok)
GIZ, SART = yasal('gizlilik'), yasal('sartlar')
YASAL_UI = {'gizlilik': ('tr', 'GİZLİLİK', ('kosullar', 'Kullanım koşulları')), 'kosullar': ('tr', 'KULLANIM KOŞULLARI', ('gizlilik', 'Gizlilik politikası')),
            'privacy': ('en', 'PRIVACY', ('terms', 'Terms of use')), 'terms': ('en', 'TERMS', ('privacy', 'Privacy policy'))}
def yasal_akordeon(adres, ham, ui=None):  # kaynak/uret.py (claude/project-thread-e51xi3) ile aynı
    if ui is None:
        d, ust, (obur, obur_ad) = YASAL_UI[adres]
        ac, kapa = ('Tümünü aç', 'Tümünü kapat') if d == 'tr' else ('Expand all', 'Collapse all')
        say_k = '{n} başlık' if d == 'tr' else '{n} sections'
    else:
        ust, obur, obur_ad, ac, kapa, say_k = ui
    bol = re.findall(r'<section><h2>(.*?)</h2>(.*?)</section>', ham, re.S)
    bas = ham[:ham.index('<section>')]
    son = ham[ham.rindex('</section>') + len('</section>'):]
    assert son.strip() == '</article>', son[:80]
    kartlar, ilk, n = '', '', 0
    for i, (t, ic) in enumerate(bol):
        if i == 0 and adres.startswith(('gizlilik', 'privacy')):
            ilk = f'<section class="yk-ozet"><h2>{t}</h2>{ic}</section>'; continue
        n += 1
        kartlar += f'<details class="sk yk"><summary><span class="sk-no">{n:02d}</span><span class="sk-bas"><h2>{t}</h2></span><span class="sk-ok" aria-hidden="true"></span></summary><div class="yk-ic">{ic}</div></details>'
    say = say_k.replace('{n}', str(n))
    ara = (f'<div class="yk-arac"><span>{say}</span><button type="button" class="yk-tum" data-ac="{ac}" data-kapa="{kapa}" '
           'onclick="var a=this.closest(\'article\').querySelectorAll(\'details.yk\'),o=![].every.call(a,function(x){return x.open});'
           '[].forEach.call(a,function(x){x.open=o});this.textContent=o?this.dataset.kapa:this.dataset.ac">'
           f'{ac}</button></div>')
    bag = f'<a class="yk-obur" href="/p/{obur}.html">{obur_ad}<span aria-hidden="true">→</span></a>'
    bas = bas.replace('<article class="metin">', f'<article class="metin yasal-s"><p class="ust-yazi">{ust}</p>', 1)
    return f'{bas}{ilk}{ara}<div class="sk-liste-dis">{kartlar}</div>{bag}</article>'
out = os.path.join(R, 'blogger', 'surum-2.0'); os.makedirs(out, exist_ok=True)
G = dict((swift(a), swift(b)) for a, b in GIZ); S = dict((swift(a), swift(b)) for a, b in SART)
def p(*parcalar):
    o = ''
    for i, x in enumerate(parcalar):
        x = e(x).replace(E_POSTA, f'<a href="mailto:{E_POSTA}">{E_POSTA}</a>')
        x = re.sub(r'(policies\.google\.com/[a-z/-]+)', r'<a href="https://\1">\1</a>', x)
        o += ('<p>' if i == 0 else '<p style="margin-top:.8em">') + x + '</p>'
    return o
# --- TR / EN ---
CIKAR = {'gizlilik': [('Canlı Göz Atlası, ', ''), (', etiketlerin göz üzerine konması', '')],
         'privacy': [('Live Eye Atlas, ', ''), (', placing labels over the eye', '')]}
TARIH = {'tr': f'{GUN} Ocak 2027' if OCAK else f'{GUN} Aralık 2026', 'en': f'{GUN} January 2027' if OCAK else f'{GUN} December 2026'}
tr_giz = None
for adres in ('gizlilik', 'kosullar', 'privacy', 'terms'):
    t = open(os.path.join(K, 'yasal', adres + '.html'), encoding='utf-8').read()
    for a, b in CIKAR.get(adres, []):
        assert t.count(a) == 1, (adres, a); t = t.replace(a, b)
    t = t.replace('{YAYIN TARİHİ}', TARIH['tr']).replace('{PUBLISH DATE}', TARIH['en'])
    assert '{' not in t.replace('{GÜN}', ''), adres
    d = 'tr' if adres in ('gizlilik', 'kosullar') else 'en'
    ek = lambda k, src: f'<section><h2>{e(Y(k, d))}</h2>' + p(*Y(src[k], d).split('\n\n')) + '</section>'
    def sonra(t, baslik, yeni):  # verilen bölümün hemen ardına ekler
        i = t.index(f'<h2>{e(Y(baslik, d))}</h2>'); i = t.index('</section>', i) + len('</section>'); return t[:i] + yeni + t[i:]
    if adres in ('gizlilik', 'privacy'): t = sonra(t, 'Yedekleme ve silme', ek('Otomatik yedek', G) + ek('Büyük ekranda göster', G))
    else:
        t = sonra(t, 'Vizus PRO aboneliği', ek('Ömür boyu Vizus PRO', S))
        ilk = e(Y(S['Vizus PRO aboneliği'], d).split('\n\n')[0]); i = t.index(f"<h2>{e(Y('Vizus PRO aboneliği', d))}</h2>"); j = t.index('<p>', i); k = t.index('</p>', j)
        assert ilk.startswith(t[j+3:k]), (adres, t[j+3:k], ilk); t = t[:j+3] + ilk + t[k:]
    if adres == 'gizlilik': tr_giz = t
    open(os.path.join(out, adres + '.html'), 'w', encoding='utf-8').write(yasal_akordeon(adres, t))
# --- 13 dil ---
sp = importlib.util.spec_from_file_location('yasal_diller', os.path.join(R, 'kaynak/surum15/yasal_diller.py'))
YD = importlib.util.module_from_spec(sp); sp.loader.exec_module(YD)
def uyg(k, loc): return X[swift(k)]['localizations'][loc]['stringUnit']['value']
araclar_tr = html.unescape(re.search(r'TrueDepth kamerayı ve ARKit yüz izlemeyi kullanır: (.*?)\.</p>', tr_giz).group(1)).split(', ')
araclar_tr[-1:] = araclar_tr[-1].rsplit(' ve ', 1)
# "Son güncelleme" satırı: yasal_diller.py'deki 15 Aralık tarihi yayın günüyle değişir.
AY = [('ديسمبر 2026', 'يناير 2027'), ('dekabr 2026', 'yanvar 2027'), ('Dezember 2026', 'Januar 2027'), ('diciembre de 2026', 'enero de 2027'),
      ('décembre 2026', 'janvier 2027'), ('दिसंबर 2026', 'जनवरी 2027'), ('Desember 2026', 'Januari 2027'), ('dicembre 2026', 'gennaio 2027'),
      ('2026年12月', '2027年1月'), ('2026년 12월', '2027년 1월'), ('Disember 2026', 'Januari 2027'), ('dezembro de 2026', 'janeiro de 2027'),
      ('2026 年 12 月', '2027 年 1 月')]
def guncel(t):
    s = t['guncel']; assert s.count('15') == 1, s
    if OCAK:
        for a, b in AY: s = s.replace(a, b)
        assert '2027' in s and s.count('2027') == 1, s
    return s.replace('15', GUN)
for d, t in YD.D.items():
    loc = DILLER[d]['loc']; iki = '：' if d in ('zh', 'ja') else ': '
    ios = lambda x: t['ios'] + iki + x; andr = lambda x: 'Android' + iki + x
    par = lambda k: uyg(k, loc).split('\n\n')
    kitap = uyg('Optisyenlik 101', loc)
    adlar = [uyg(a, loc) for a in araclar_tr]
    ayr = '、' if d in ('zh', 'ja') else ('، ' if d == 'ar' else ', ')
    araclar = ayr.join(adlar[:-1]) + t['ve'] + adlar[-1]
    def bolum(b, g): return f'<section><h2>{e(b)}</h2>{g}</section>'
    def app(k, src): return bolum(uyg(k, loc), p(*par(src[k])))
    g = ''.join([
        app('Kısaca', G), app('Reklamlar', G), app('Kamera', G),
        bolum(t['h_yuz'], p(t['yuz1'].replace('{araclar}', araclar), t['yuz2'], t['yuz3'], t['yuz4'])),
        app('Mikrofon', G), app('Fotoğraflar', G),
        bolum(uyg('Konum', loc), p(ios(uyg(G['Konum'], loc)), andr(t['konum_and']))),
        bolum(t['h_yerel'], p(ios(t['yerel_ios']), andr(t['yerel_and']))),
        app('Müşteri ve hasta kayıtları', G),
        bolum(uyg('Yedekleme ve silme', loc), p(*par(G['Yedekleme ve silme']), andr(t['yedek_and']))),
        app('Otomatik yedek', G), app('Büyük ekranda göster', G), app('PDF, yazdırma ve paylaşma', G), app('Bildirimler', G), app('Rehber başvurusu', G),
        app('Geri bildirim ve kitap katkısı', G), app('İnternet bağlantısı', G),
        bolum(t['h_ml'], p(t['ml'])),
        bolum(uyg('Satın alma', loc), p(t['satin'].replace('{kitap}', kitap))),
        app('KVKK aydınlatma metni', G), app('Reklam aydınlatma metni', G), app('Değişiklikler', G), app('İletişim', G)])
    kullan = {'Kısaca', 'Reklamlar', 'Kamera', 'Mikrofon', 'Fotoğraflar', 'Konum', 'Yerel ağ', 'Müşteri ve hasta kayıtları', 'Yedekleme ve silme',
              'Otomatik yedek', 'Büyük ekranda göster', 'PDF, yazdırma ve paylaşma', 'Bildirimler', 'Rehber başvurusu', 'Geri bildirim ve kitap katkısı', 'İnternet bağlantısı', 'Satın alma',
              'KVKK aydınlatma metni', 'Reklam aydınlatma metni', 'Değişiklikler', 'İletişim'}
    assert set(G) <= kullan, set(G) - kullan  # uygulamaya yeni bölüm eklendiyse burada yakalanır
    pro = par(S['Vizus PRO aboneliği']); assert len(pro) == 2, (d, len(pro))
    s_ = ''.join([
        app('Kullanım amacı', S), app('Testler ve kamerayla ölçüm', S), app('Mesleki sorumluluk', S),
        bolum(uyg('Vizus PRO aboneliği', loc), p(pro[0], ios(pro[1]), andr(t['pro_and']))),
        app('Ömür boyu Vizus PRO', S),
        bolum(uyg('Ücretsiz deneme ve kodlar', loc), p(t['den1'], ios(t['den_ios']), t['den_kod'])),
        app('Optisyenlik 101 kitabı', S), app('Reklamlar', S), app('Eklediğiniz içerik', S), app('Mevzuat bilgileri', S),
        app('Rehber kayıtları', S), app('Fikri haklar', S), app('Sorumluluğun sınırı', S),
        app('Uygulanacak hukuk', S), app('Değişiklikler', S)])
    assert set(S) <= {'Kullanım amacı', 'Testler ve kamerayla ölçüm', 'Mesleki sorumluluk', 'Vizus PRO aboneliği', 'Ömür boyu Vizus PRO', 'Ücretsiz deneme ve kodlar',
        'Optisyenlik 101 kitabı', 'Reklamlar', 'Eklediğiniz içerik', 'Mevzuat bilgileri', 'Rehber kayıtları', 'Fikri haklar',
        'Sorumluluğun sınırı', 'Uygulanacak hukuk', 'Değişiklikler'}, set(S)
    h_g, h_s = uyg('Gizlilik politikası', loc), uyg('Kullanım şartları', loc)
    for tur, govde, h1, ust, obur, obur_ad in (('privacy', g, h_g, t['ust_g'], 'terms-' + d, h_s), ('terms', s_, h_s, t['ust_s'], 'privacy-' + d, h_g)):
        ham = f'<article class="metin"><h1>{e(h1)}</h1><p class="not">{e(guncel(t))}</p>{govde}</article>'
        open(os.path.join(out, f'{tur}-{d}.html'), 'w', encoding='utf-8').write(
            yasal_akordeon(tur, ham, (e(ust), obur, e(obur_ad), e(t['ac']), e(t['kapa']), e(t['say']))))
print('yasal: 4 + 26 sayfa ->', out)
