#!/usr/bin/env python3
"""vizus.cagataygulumser.com statik site üreticisi.
Çalıştır: python3 kaynak/uret.py  → cikti/ klasörünü yazar.
İçerik uygulamanın kaynak dosyalarından (Katalog, çeviri dosyası, yasal metinler) okunur."""
import json, re, os, html, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.environ.get('VIZUS_CIKTI', os.path.join(KOK, 'cikti'))
UYG = os.environ.get('VIZUS_KAYNAK', '/home/claude/Vizus/Vizus')
ALAN = 'https://vizus.cagataygulumser.com'
# Kitap satışa açılınca True yapın; sayfalardaki "yakında" notları kalkar.
KITAP_YAYINDA = True
E_POSTA = 'vizus@cagataygulumser.com'
MAGAZA = {'tr': 'https://apps.apple.com/tr/app/id6839302205', 'en': 'https://apps.apple.com/app/id6839302205'}

X = json.load(open(os.path.join(UYG, 'Localizable.xcstrings'), encoding='utf-8'))['strings']
def EN(k):
    return X.get(k, {}).get('localizations', {}).get('en', {}).get('stringUnit', {}).get('value') or k
# Diğer diller: tanıtım sayfası metinleri kaynak/diller.json'da, araç adları uygulamanın çeviri dosyasından.
DILLER = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diller.json'), encoding='utf-8'))
LOC = dict({'tr': None, 'en': 'en'}, **{d: v['loc'] for d, v in DILLER.items()})
def Y(k, d):
    if d == 'tr': return k
    return X.get(k, {}).get('localizations', {}).get(LOC[d], {}).get('stringUnit', {}).get('value') or EN(k)
e = html.escape

# ---------- uygulamadan veri ----------
kat = open(os.path.join(UYG, 'Model/Katalog.swift'), encoding='utf-8').read()
ARAC = re.findall(r'Arac\(id: "([^"]+)", ad: "([^"]+)", kisa: "([^"]+)", kitle: \.(\w+), grup: "([^"]+)"', kat)
YALNIZ_TR = set(re.findall(r'"([^"]+)"', re.search(r'yalnizTR: Set<String> = \[([^\]]+)\]', kat).group(1)))
# 1.2 App Store'da yayına girince True yapıp yeniden üretin: "1.2 ile geliyor" rozetleri kalkar, sayılar ve PRO listesi büyür.
SURUM12_YAYINDA = True
PRO_ARAC = set(re.findall(r'"([^"]+)"', re.search(r'proAraclar: Set<String> = \[([^\]]+)\]', open(os.path.join(UYG, 'Model/ProMagaza.swift'), encoding='utf-8').read()).group(1))) if SURUM12_YAYINDA else {'studyo', 'simulator', 'iol', 'cizim', 'kamera'}
SURUM12_TARIH = ('11 Aralık 2026', '11 December 2026')
YENI12 = {'miyopikontrol', 'defter'} | {a[0] for a in ARAC if a[4] == 'oyun'}
# 1.1'in İngilizce arayüzünde gizli olup 1.2'de açılan araçlar.
EN_YENI12 = {'icd', 'sinav', 'sozluk', 'tarih'}
if SURUM12_YAYINDA: YENI12, EN_YENI12 = set(), set()
YAYINDA = [a for a in ARAC if a[0] not in YENI12]
N_TR, N_EN = len(YAYINDA), len([a for a in YAYINDA if a[0] not in YALNIZ_TR and a[0] not in EN_YENI12])
N_OYUN = len([a for a in ARAC if a[4] == 'oyun'])
GRUP = [  # (kimlik, TR, EN, kitle)
    ('magaza', 'Mağazada göster', 'Show in the shop', 'o'),
    ('olcu', 'Ölçü ve hesap', 'Measure and calculate', 'o'),
    ('test', 'Müşteriyle testler', 'Tests with the customer', 'o'),
    ('anket', 'Kısa anketler', 'Short questionnaires', 'o'),
    ('muayene', 'Muayene', 'Examination', 'h'),
    ('sasilik', 'Şaşılık ve nöro-oftalmoloji', 'Strabismus and neuro-ophthalmology', 'h'),
    ('cerrahi', 'Cerrahi ve hasta anlatımı', 'Surgery and patient education', 'h'),
    ('kayit', 'Kayıt ve çizim', 'Records and drawing', 'h'),
    ('egitim', 'Eğitim', 'Learning', 'i'),
    ('mevzuat', 'Mevzuat', 'Regulations (Türkiye)', 'i'),
    ('rehber', 'Rehber', 'Directory', 'i'),
    ('oyun', 'Oyunlar', 'Games', 'i'),
]
prof = open(os.path.join(UYG, 'Arayuz/ProfilGorunumu.swift'), encoding='utf-8').read()
_sy = open(os.path.join(UYG, 'Model/SurumYenilikleri.swift'), encoding='utf-8').read()
SURUM14 = re.findall(r'\("[^"]+", "((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\)', _sy)
SURUM14_TARIH = ('Aralık 2026', 'December 2026')
# 1.3 notları (uygulamadaki liste 1.4'e geçti; site için sabit).
SURUM13 = {'tr': [('Yeni diller', "Uygulama, bütün araçlar ve Optisyenlik 101 kitabı artık birçok dilde. Dili Ayarlar'dan bayrağına dokunarak seçin."), ('Katman katman 3B göz modeli', "3B Göz Modeli'nde gerçek anatomi verisine dayanan yeni model: katmanları ayırın, kesit açın, parçaya dokununca adını görün."), ('Ana ekranı düzenleyin', 'Bölümleri gösterin, gizleyin, sırasını değiştirin; yaklaşan günler yana kayan tek bir şeritte.'), ('Müşteri ve Sipariş Defteri', 'Reçete ve siparişleri müşteri müşteri kaydedin, durumunu izleyin. PRO ile kullanılır; kayıtlarınızı her zaman görüp dışa aktarabilirsiniz.'), ('Defter yedeği ve PDF', "Ders Defteri yedekleri artık Vizus'a özel bir dosyada; notlarınızı PDF olarak da dışa aktarabilirsiniz."), ('Gerçek Ishihara ve Stilling plakaları', "Renk Testi'nde artık gerçek tarihî plakalar: Ishihara ile kırmızı-yeşil tarama, Stilling ile sayı okuma."), ('Mevzuat kitap gibi', "Mevzuat Kütüphanesi'nde kaldığınız yerden devam edin, maddeleri kaydedin ve paylaşın."), ('Güncellemeden haberiniz olsun', 'Yeni sürüm çıktığında uygulama haber verir; her güncellemeden sonra bu ekran neler değiştiğini gösterir.')], 'en': [('New languages', 'The app, every tool and the Optics 101 book now come in many languages. Pick yours in Settings by tapping its flag.'), ('Layer-by-layer 3D eye model', 'A new 3D eye model, built on real anatomical data: separate the layers, open a cross-section and tap a part to see its name.'), ('Arrange your home screen', 'Show, hide and reorder sections; upcoming days now sit in a single strip you can swipe.'), ('Customer and Order Book', 'Record prescriptions and orders customer by customer and track their status. Works with PRO; you can always view and export your records.'), ('Notebook backup and PDF', 'Notebook backups now use a Vizus-only file type, and you can also export your notes as a PDF.'), ('Genuine Ishihara and Stilling plates', 'The Colour Test now uses genuine historical plates: Ishihara for red-green screening, Stilling for reading numbers.'), ('Legislation that reads like a book', 'Pick up where you left off in the Legislation Library, save articles and share them.'), ('Stay up to date', 'The app lets you know when a new version is out, and after each update this screen shows what has changed.')]}
SURUM13_TARIH = ('Aralık 2026', 'December 2026')
# Uygulamadaki dil notu yalnız Japonca ve Fransızcayı sayar; sitede Korece de yazılır.
SURUM14_DIL = {'tr': ('Japonca, Fransızca ve Korece', 'Uygulama ve Optisyenlik 101 kitabı artık Japonca, Fransızca ve Korece de kullanılabilir. Dili Ayarlar\'dan seçin.'),
               'en': ('Japanese, French and Korean', 'The app and the Opticianry 101 book are now available in Japanese, French and Korean too. Pick the language in Settings.')}
N_DIL = 15
def yasal(tur):
    # Görünümdeki `case .gizlilik: YasalMetinGorunumu…` satırı değil, metni döndüren blok.
    blok = prof[re.search(r'case \.%s:\s*return \[' % tur, prof).start():]
    blok = blok[:blok.index(']\n')]
    return re.findall(r'\("((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\)', blok)
GIZ, SART = yasal('gizlilik'), yasal('sartlar')
NOT10 = re.findall(r'\("[a-z0-9.]+", "((?:[^"\\]|\\.)*)", "((?:[^"\\]|\\.)*)"\)', prof[prof.index('static let notlar'):prof.index('var body', prof.index('static let notlar'))])

# ---------- metinler ----------
T = {
 'tr': dict(
  dil='tr', kok='/', diger='/en/', diger_ad='English',
  yol=dict(ana='/', kitap='/kitap/', giz='/gizlilik/', sart='/kosullar/', destek='/destek/', yeni='/yenilikler/'),
  menu=[('ana', 'Vizus'), ('kitap', 'Optisyenlik 101'), ('yeni', 'Yenilikler'), ('destek', 'Destek')],
  indir='App Store\'dan indirin', indir_k='İndir', ucretsiz='Ücretsiz indirilir · iPhone ve iPad',
  baslik='Vizus: Optisyen ve Göz Hekimi Araçları',
  ozet='Optisyenler ve göz hekimleri için %d araç tek uygulamada:' % N_TR + ' cam gösterimi, ölçüm, hesap, testler, klinik araçlar ve Optisyenlik 101 kitabı.',
  h1=['Mağazada', 've klinikte', 'gereken her araç', 'tek uygulamada.'],
  vitrin=[('studyo-0', 'Cam gösterimi', 'Progresifi|gösterin.', 20), ('simulator-0', 'Cam kalınlığı', 'Kalınlığı|kıyaslayın.', 55), ('esel-0', 'Görme eşeli', 'Görmeyi|ölçün.', 90), ('iol-0', 'IOL simülatörü', 'Merceği|anlatın.', 125), ('kitap-9', 'Optisyenlik 101', 'Kitabı|açın.', 160), ('ana', 'Tüm araçlar', 'Hepsini|bulun.', 180)],
  vitrin_ad='Uygulamadan bir araç seçin', h_sabit='Mağazada ve klinikte gereken her araç tek uygulamada.',
  h_alt='Vizus; cam gösterimi, ölçüm, hesap, test ve hasta anlatımı araçlarını optisyenler ve göz hekimleri için bir araya getirir. Hesap açmadan, internetsiz çalışır.',
  sayi=[(str(N_TR), 'araç'), (str(N_DIL), 'dil: Türkçe, İngilizce, İspanyolca, Almanca, Portekizce, İtalyanca, Arapça, Azerbaycanca, Fransızca, Çince, Japonca, Korece, Endonezce, Malayca, Hintçe'), ('0', 'toplanan kişisel veri')],
  kim_b='Kimin için?', kim=[('o', 'Optisyenler', 'Müşteriye göstererek anlatın, ölçün, hesaplayın.'), ('h', 'Göz hekimleri', 'Muayene, hasta anlatımı ve kayıt için klinik araçlar.'), ('i', 'İkisi için', 'Eğitim, oyunlar, mevzuat ve rehber.')],
  arac_say='{} araç', pro_rozet='PRO',
  ekran_b='Uygulamadan', ekran=[('ana', 'Ana ekran: araçlar kategorilere ayrılmış'), ('studyo-0', 'Cam Gösterim Stüdyosu'), ('miyopikontrol-0', 'Miyopi Kontrolü'), ('simulator-0', 'Gözlük Camı Simülatörü'), ('atlas3b-0', '3B Göz Modeli'), ('t-renk-1', 'Ishihara plakaları'), ('esel-0', 'Görme Eşeli'), ('iol-0', 'IOL Simülatörü'), ('kitap-9', 'Optisyenlik 101'), ('kitapoku-9', 'Kitaptan bir sayfa')],
  pro_b='Vizus PRO', pro_alt='Araçların çoğu ücretsizdir. Seçkin araçlar PRO olmadan günde üç kez denenebilir; PRO bunları sınırsız açar.',
  pro_m=['@@PRO@@: sınırsız kullanım', 'Görme eşelini telefondan yöneten uzaktan kumanda', 'Araç ekranlarında kendi işletme logonuz ve adınız', 'Sonuçları kaydetme ve yazdırma'],
  pro_f='Yıllık abonelik · ₺449', pro_n='Ödeme Apple üzerinden alınır; aboneliği Apple hesabınızdan yönetir ve iptal edersiniz. Diğer ülkelerde fiyat App Store\'da yerel para biriminde gösterilir.',
  kitap_b='Optisyenlik 101', kitap_alt='Optisyenler ve öğrenciler için saha rehberi artık uygulamanın içinde.', kitap_git='Kitabı incele',
  giz_b='Verileriniz sizde kalır', giz_alt='Vizus hesap açmanızı istemez, reklam ve izleme aracı içermez. Girdiğiniz değerler, kayıtlarınız ve kamera görüntüsü yalnızca cihazınızda işlenir.', giz_git='Gizlilik politikası',
  alt=dict(giz='Gizlilik', sart='Kullanım koşulları', destek='Destek', yeni='Yenilikler', kitap='Optisyenlik 101'),
  alt_not='Vizus tıbbi cihaz değildir; tanı koymaz, tedavi ya da reçete önermez.', satici='Satıcı: Seviye Gülümser', site='Optisyen Çağatay Gülümser',
  yakinda='1.1 sürümüyle geliyor', yeni12='1.2 ile geliyor', haber12='%d oyun, Ders Defteri, mevzuatın güncel metni ve yeni kitap okuyucu.' % N_OYUN, haber_git='Neler geliyor?',
  k=dict(
   baslik='Optisyenlik 101: Optisyenler ve öğrenciler için saha rehberi', ozet='18 bölümlük optisyenlik saha rehberi Vizus uygulamasında: reçete okuma, ölçüm, camlar, çerçeveler, atölye ve şikâyet çözümü. İlk bölüm ücretsiz.',
   ust='KİTAP', h1='Optisyenlik 101', alt='Optisyenler ve öğrenciler için saha rehberi. Yaklaşık on yıllık mağaza tecrübesinden süzülen 18 bölüm; Vizus\'un içinde, araçlarla birlikte.', yazar='Optisyen Çağatay Gülümser',
   ne_b='İçinde ne var?', ne=[('18 bölüm, 6 ek', 'Meslekten reçeteye, camdan atölyeye, şikâyet çözümünden mağaza işleyişine sahada gereken her konu.'), ('Sorular ve cevapları', 'Her bölümün sonunda özet ve kendinizi sınayacağınız sorular; cevap bir dokunuşla açılır.'), ('İşaretlenebilir kontrol listeleri', 'Teslim, ölçüm ve sipariş listelerini iş başında tek tek işaretleyin.'), ('Araçlarla birlikte çalışır', 'Okuduğunuz konunun Vizus aracı bölümün başında; tek dokunuşla açılır.'), ('Yazdırılabilir formlar', 'Teslim kontrol listesi ve şikâyet kayıt formu paylaşılabilir, yazdırılabilir.'), ('İnternetsiz okunur', 'Kitabın tamamı uygulamanın içindedir; arama, yer imi ve kaldığın yerden devam.')],
   icin_b='İçindekiler', kisim=[('I', 'Mesleğe giriş', ['Okuldan mağazaya: hoş geldiniz', 'Optisyenin yasal çerçevesi ve etik']), ('II', 'Göz ve görme', ['Gözün yapısı ve görme nasıl oluşur', 'Kırma kusurları', 'Optisyenin tanıması gereken göz hastalıkları ve kırmızı bayraklar', 'Çocuklar, yaşlılar ve özel durumlar']), ('III', 'Reçete ve ölçüm', ['Reçete okuma ve yorumlama', 'Ölçüm: PD, montaj yüksekliği ve çerçeve açıları']), ('IV', 'Camlar, çerçeveler, kontak lens', ['Gözlük camları', 'Multifokal ve progresif camlar', 'Çerçeveler ve çerçeve seçimi', 'Kontak lens temelleri']), ('V', 'Atölye', ['Atölye: aletler, fokometre ve cam işleme', 'Çerçeve ayarı ve tamir']), ('VI', 'Şikâyet çözümü', ['"Yeni gözlüğümle göremiyorum": sistematik sorun giderme']), ('VII', 'Mağaza, iletişim, kariyer', ['Müşteri iletişimi ve dürüst danışmanlık', 'Mağaza işleyişi', 'Kariyer ve sürekli öğrenme'])],
   ucret_b='Ne ücretsiz, ne ücretli?', ucret=[('Ücretsiz', 'İçindekiler, 1. bölümün tamamı ve her bölümün ilk başlığı.'), ('Kitabın tamamı', 'Tek seferlik satın alma; abonelik değildir. ₺399,99.'), ('Vizus PRO aboneleri', 'Aynı kitap indirimli: ₺249,99.'), ('15 dilde', 'Kitap uygulamanın 15 dilinin hepsinde okunur; tek satın alma hepsini açar ve aynı Apple hesabındaki bütün cihazlarınızda geçerlidir.')],
   uyari='Kitaptaki mevzuat bilgileri yazım tarihindeki duruma göredir; uygulamada her zaman güncel metni esas alın. Göz sağlığı bölümleri bir optisyenin gözüyle yazılmıştır; hiçbir cümlesi tanı ya da tedavi amacı taşımaz.'),
  d=dict(baslik='Destek', ozet='Vizus için yardım, sık sorulan sorular ve iletişim.', h1='Destek', alt='Bir sorun mu var, bir araç mı eksik? Yazın, yanıtlayalım.', yaz='E-posta gönder',
   sss=[('Vizus ücretli mi?', 'İndirmesi ücretsizdir ve araçların çoğu ücretsiz çalışır. Seçkin araçlar PRO olmadan günde üç kez denenebilir.'), ('PRO aboneliğimi nasıl iptal ederim?', 'iPhone ya da iPad\'de Ayarlar > adınız > Abonelikler bölümünden. Abonelik, dönem bitmeden en az 24 saat önce iptal edilmezse yenilenir.'), ('Satın aldığım PRO ya da kitap yeni cihazımda görünmüyor.', 'Aynı Apple hesabıyla giriş yapıp satın alma ekranındaki "Satın almayı geri yükle" düğmesine dokunun.'), ('İade alabilir miyim?', 'Ödemeler Apple tarafından işlenir; iade talebini reportaproblem.apple.com adresinden Apple\'a yaparsınız.'), ('Verilerim bir yere gönderiliyor mu?', 'Hayır. Hesap yoktur; girdiğiniz değerler, kayıtlar ve kamera görüntüsü yalnızca cihazınızda kalır.'), ('Android sürümü var mı?', 'Android sürümü kapalı testte; yakında Google Play\'de.'), ('Bir hata buldum ya da bir araç önermek istiyorum.', 'Uygulamada Ayarlar > Geri bildirim bölümünden ya da e-postayla iletebilirsiniz.')]),
  y=dict(baslik='Yenilikler', ozet='Vizus sürüm notları.', h1='Yenilikler', s11='Sürüm 1.1', s11_d='9 Aralık 2026', s11_m=['Optisyenlik 101 kitabı: 18 bölüm ve ekler; içindekiler, 1. bölüm ve her bölümün ilk başlığı ücretsiz', 'Bölüm sonu soruları, işaretlenebilir kontrol listeleri, arama ve yer imleri', 'Kitap Türkçe ve İngilizce; tek satın alma ikisini de açar', 'Çeşitli iyileştirmeler ve hata düzeltmeleri'], s10='Sürüm 1.0', s10_d='8 Aralık 2026'),
  g=dict(baslik='Gizlilik politikası', ozet='Vizus hesap istemez ve kişisel veri toplamaz.', h1='Gizlilik politikası'),
  s=dict(baslik='Kullanım koşulları', ozet='Vizus kullanım koşulları.', h1='Kullanım koşulları'),
  guncel='Son güncelleme: 11 Aralık 2026',
  ek_giz_and=[('Android sürümü: konum', 'Android sürümünde konum yalnızca rehberde “Bulunduğum il” düğmesine bastığınızda, bulunduğunuz ili seçmek için yaklaşık olarak kullanılır. Bir yeri haritada açtığınızda arama telefonunuzdaki harita uygulamasında yapılır; konumunuz tarafımızca saklanmaz.'), ('Android sürümü: yakındaki cihazlar', 'Görme eşelinin uzaktan kumandası, yakındaki iki cihazınızı Bluetooth ve Wi-Fi ile doğrudan birbirine bağlar. Aktarılan yalnızca eşel ayarlarıdır; internete ya da bize hiçbir şey gönderilmez. Android 12 ve önceki sürümlerde sistem, yakındaki cihazları bulabilmek için konum izni ister; konumunuz kullanılmaz ve saklanmaz.'), ('Android sürümü: satın alma ve teşhis verisi', 'Android sürümünde Vizus PRO aboneliği ve Optisyenlik 101 satın alımı Google Play tarafından işlenir; ödeme bilgileriniz bize ulaşmaz. Yüz ölçümü yapan araçlarda kullanılan Google ML Kit kitaplığı, görüntüyü cihazda işler; kitaplık Google\'a yalnızca cihaz modeli, uygulama sürümü ve performans gibi teşhis bilgileri gönderir.')],
  ek_sart_and=[('Android sürümü', 'Android sürümünde ödeme Google Play hesabınızdan alınır; abonelik, dönem bitmeden iptal edilmedikçe aynı fiyattan yenilenir. Aboneliği Google Play\'deki Abonelikler bölümünden yönetir ve iptal edersiniz. Kitap tek seferlik satın alınır ve aynı Google hesabındaki cihazlarınızda geri yüklenebilir. İade talepleri Google Play\'e yapılır.')],
  ek_giz=('Optisyenlik 101 kitabı', 'Kitap satın alması da Apple tarafından işlenir; ödeme bilgileriniz bize ulaşmaz. Okuma ilerlemeniz ve yer imleriniz yalnızca cihazınızda tutulur.'),
  ek_sart=('Optisyenlik 101 kitabı', 'Kitabın tamamı tek seferlik, yenilenmeyen bir uygulama içi satın almayla açılır ve aynı Apple hesabındaki cihazlarınızda geri yüklenebilir. Vizus PRO abonelerine indirimli fiyat sunulur; indirimli ve normal ürün aynı içeriği açar. İade talepleri Apple\'a yapılır. Kitabın içeriği kişisel kullanım içindir; kopyalanamaz ve dağıtılamaz.'),
  yok_b='Sayfa bulunamadı', yok='Aradığınız sayfa burada değil.', yok_git='Ana sayfaya dön',
 ),
 'en': dict(
  dil='en', kok='/en/', diger='/', diger_ad='Türkçe',
  yol=dict(ana='/en/', kitap='/en/book/', giz='/en/privacy/', sart='/en/terms/', destek='/en/support/', yeni='/en/whats-new/'),
  menu=[('ana', 'Vizus'), ('kitap', 'Opticianry 101'), ('yeni', "What's new"), ('destek', 'Support')],
  indir='Download on the App Store', indir_k='Download', ucretsiz='Free to download · iPhone and iPad',
  baslik='Vizus: Optician & Eye Doctor Tools',
  ozet='%d tools for opticians and eye doctors in one app:' % N_EN + ' lens demos, measurement, calculators, tests, clinical tools and the Opticianry 101 book.',
  h1=['Every tool', 'the shop and', 'the clinic need,', 'in one app.'],
  vitrin=[('studyo-0', 'Lens demo', 'Show the|progressive.', 20), ('simulator-0', 'Lens thickness', 'Compare|thickness.', 55), ('esel-0', 'Acuity chart', 'Measure|vision.', 90), ('iol-0', 'IOL simulator', 'Explain|the lens.', 125), ('kitap-9', 'Opticianry 101', 'Open|the book.', 160), ('ana', 'All tools', 'Find|every tool.', 180)],
  vitrin_ad='Pick a tool from the app', h_sabit='Every tool the shop and the clinic need, in one app.',
  h_alt='Vizus brings lens demos, measurement, calculators, tests and patient-education tools together for opticians and eye doctors. No account, works offline.',
  sayi=[(str(N_EN), 'tools'), (str(N_DIL), 'languages: English, Spanish, German, Portuguese, Italian, Arabic, Azerbaijani, French, Chinese, Japanese, Korean, Indonesian, Malay, Hindi and Turkish'), ('0', 'personal data collected')],
  kim_b='Who is it for?', kim=[('o', 'Opticians', 'Show the customer, measure and calculate.'), ('h', 'Eye doctors', 'Clinical tools for examination, patient education and records.'), ('i', 'For both', 'Learning, games and reference.')],
  arac_say='{} tools', pro_rozet='PRO',
  ekran_b='Inside the app', ekran=[('ana', 'Home: tools grouped by category'), ('studyo-0', 'Lens Demo Studio'), ('miyopikontrol-0', 'Myopia Control'), ('simulator-0', 'Spectacle Lens Simulator'), ('atlas3b-0', '3D Eye Model'), ('t-renk-1', 'Ishihara plates'), ('esel-0', 'Visual acuity chart'), ('iol-0', 'IOL Simulator'), ('kitap-9', 'Opticianry 101'), ('kitapoku-9', 'A page from the book')],
  pro_b='Vizus PRO', pro_alt='Most tools are free. The premium tools can be tried three times a day without PRO; PRO unlocks them without limits.',
  pro_m=['@@PRO@@: unlimited use', 'A remote control that runs the acuity chart from your phone', 'Your own practice logo and name on the tool screens', 'Saving and printing results'],
  pro_f='Yearly subscription · US $19.99', pro_n='Payment is handled by Apple; you manage and cancel the subscription from your Apple account. In other countries the App Store shows the price in local currency.',
  kitap_b='Opticianry 101', kitap_alt='A field guide for opticians and students, now inside the app.', kitap_git='See the book',
  giz_b='Your data stays with you', giz_alt='Vizus needs no account and contains no ads or trackers. The values you enter, your saved results and the camera image are processed only on your device.', giz_git='Privacy policy',
  alt=dict(giz='Privacy', sart='Terms of use', destek='Support', yeni="What's new", kitap='Opticianry 101'),
  alt_not='Vizus is not a medical device; it does not diagnose or recommend treatment or prescriptions.', satici='Seller: Seviye Gülümser', site='Optisyen Çağatay Gülümser',
  yakinda='Coming with version 1.1', yeni12='Coming in 1.2', haber12='%d games, a study notebook and a new book reader.' % N_OYUN, haber_git='See what is coming',
  k=dict(
   baslik='Opticianry 101: a field guide for opticians and students', ozet='An 18-chapter opticianry field guide inside the Vizus app: reading prescriptions, measurement, lenses, frames, the workshop and troubleshooting. Chapter 1 is free.',
   ust='BOOK', h1='Opticianry 101', alt='A field guide for opticians and students. Eighteen chapters distilled from about ten years on the shop floor; inside Vizus, alongside the tools.', yazar='Optician Çağatay Gülümser',
   ne_b="What's inside?", ne=[('18 chapters, 6 appendices', 'Everything you need on the shop floor: from prescriptions to lenses, the workshop, troubleshooting complaints and running the practice.'), ('Questions and answers', 'A summary and self-test questions at the end of every chapter; one tap reveals the answer.'), ('Tick-off checklists', 'Tick off the dispensing, measurement and ordering checklists as you work.'), ('Works with the tools', 'The Vizus tool for the topic you are reading sits at the top of the chapter; one tap opens it.'), ('Printable forms', 'The dispensing checklist and the complaint record form can be shared or printed.'), ('Reads offline', 'The whole book is inside the app, with search, bookmarks and continue reading.')],
   icin_b='Contents', kisim=[('I', 'Entering the profession', ['From school to the shop: welcome', "The optician's legal framework and ethics"]), ('II', 'The eye and vision', ['The structure of the eye and how vision forms', 'Refractive errors', 'Eye diseases the optician should recognize, and red flags', 'Children, older people and special situations']), ('III', 'Prescription and measurement', ['Reading and interpreting the prescription', 'Measurement: PD, fitting height and frame angles']), ('IV', 'Lenses, frames, contact lenses', ['Spectacle lenses', 'Multifocal and progressive lenses', 'Frames and frame selection', 'Contact lens basics']), ('V', 'The workshop', ['The workshop: tools, the lensmeter and lens processing', 'Frame adjustment and repair']), ('VI', 'Solving complaints', ['"I can\'t see with my new glasses": systematic troubleshooting']), ('VII', 'Shop, communication, career', ['Customer communication and honest advice', 'Running the shop', 'Career and lifelong learning'])],
   ucret_b="What's free, what's paid?", ucret=[('Free', 'The table of contents, all of Chapter 1 and the first section of every chapter.'), ('The full book', 'A one-time purchase, not a subscription. US $24.99; the App Store shows the price in your currency.'), ('Vizus PRO subscribers', 'The same book at a lower price: US $14.99.'), ('15 languages', 'The book reads in all 15 languages of the app; one purchase unlocks them all and works on every device with the same Apple account.')],
   uyari='The regulatory chapter describes the framework in Türkiye as an example and reflects the situation at the time of writing. The eye health chapters are written from an optician\'s point of view; not one sentence in them is meant for diagnosis or treatment.'),
  d=dict(baslik='Support', ozet='Help, frequently asked questions and contact for Vizus.', h1='Support', alt='Something not working, or a tool you miss? Write to us.', yaz='Send an email',
   sss=[('Is Vizus paid?', 'It is free to download and most tools are free. The premium tools can be tried three times a day without PRO.'), ('How do I cancel my PRO subscription?', 'On your iPhone or iPad: Settings > your name > Subscriptions. The subscription renews unless cancelled at least 24 hours before the period ends.'), ('My PRO or book purchase does not show on my new device.', 'Sign in with the same Apple account and tap "Restore purchase" on the purchase screen.'), ('Can I get a refund?', 'Payments are handled by Apple; request a refund from Apple at reportaproblem.apple.com.'), ('Is my data sent anywhere?', 'No. There is no account; the values you enter, saved results and the camera image stay on your device.'), ('Is there an Android version?', 'The Android version is in closed testing and coming soon to Google Play.'), ('I found a bug or want to suggest a tool.', 'Use Settings > Feedback in the app, or send an email.')]),
  y=dict(baslik="What's new", ozet='Vizus release notes.', h1="What's new", s11='Version 1.1', s11_d='9 December 2026', s11_m=['The Opticianry 101 book: 18 chapters and appendices; the contents, Chapter 1 and the first section of every chapter are free', 'End-of-chapter questions, tick-off checklists, search and bookmarks', 'The book is in English and Turkish; one purchase unlocks both', 'Various improvements and bug fixes'], s10='Version 1.0', s10_d='8 December 2026'),
  g=dict(baslik='Privacy policy', ozet='Vizus needs no account and collects no personal data.', h1='Privacy policy'),
  s=dict(baslik='Terms of use', ozet='Vizus terms of use.', h1='Terms of use'),
  guncel='Last updated: 11 December 2026',
  ek_giz_and=[('Android version: location', 'On Android, location is used only when you tap “My province” in the directory, to pick your province approximately. When you open a place on the map, the search runs in your phone\'s map app; we do not store your location.'), ('Android version: nearby devices', 'The eye chart remote connects two of your nearby devices directly over Bluetooth and Wi-Fi. Only the chart settings are transferred; nothing is sent to the internet or to us. On Android 12 and earlier the system asks for location permission to find nearby devices; your location is not used or stored.'), ('Android version: purchases and diagnostics', 'On Android, the Vizus PRO subscription and the Opticianry 101 purchase are processed by Google Play; your payment details never reach us. The Google ML Kit library used by the face measuring tools processes images on the device; it sends Google only diagnostic data such as device model, app version and performance.')],
  ek_sart_and=[('Android version', 'On Android, payment is taken from your Google Play account; the subscription renews at the same price unless cancelled before the period ends. You manage and cancel it under Subscriptions in Google Play. The book is a one-time purchase and can be restored on devices signed in with the same Google account. Refund requests are made to Google Play.')],
  ek_giz=('The Opticianry 101 book', 'The book purchase is also handled by Apple; your payment details never reach us. Your reading progress and bookmarks are kept only on your device.'),
  ek_sart=('The Opticianry 101 book', 'The full book is unlocked with a one-time, non-renewing in-app purchase and can be restored on devices signed in with the same Apple account. Vizus PRO subscribers are offered a lower price; the discounted and the regular product unlock the same content. Refund requests are made to Apple. The book is for personal use and may not be copied or distributed.'),
  yok_b='Page not found', yok='The page you are looking for is not here.', yok_git='Back to home',
 ),
}

# ---------- diğer diller (yalnız tanıtım sayfası; alt sayfalar İngilizce, Azerbaycanca için Türkçe) ----------
V_YENI = ['studyo-0', 'simulator-0', 'miyopikontrol-0', 'atlas3b-0', 'esel-0', 'ana']
E_YENI = ['ana', 'studyo-0', 'simulator-0', 'miyopikontrol-0', 'atlas3b-0', 't-renk-1', 'esel-0', 'kitapoku-9']
for _d, _v in DILLER.items():
    _b = T['tr'] if _d == 'az' else T['en']
    T[_d] = dict(_b, dil=_d, img=_v['img'], grup=_v['grup'], ve=_v['y'], indir=_v['indir'], ucretsiz=_v['ucretsiz'],
        baslik=_v['baslik'], ozet=_v['ozet'].format(n=N_EN), h_sabit=_v['h_sabit'], h_alt=_v['h_alt'],
        vitrin=[(k, a, '', 0) for k, a in zip(V_YENI, _v['vitrin'])], vitrin_ad=_v['vitrin_ad'],
        sayi=list(zip([str(N_EN), str(N_DIL), '0'], _v['sayi'])), kim_b=_v['kim_b'], kim=[(k,) + tuple(x) for k, x in zip('ohi', _v['kim'])],
        arac_say=_v['arac_say'], ekran_b=_v['ekran_b'], ekran=list(zip(E_YENI, _v['ekran'])), pro_b='Vizus PRO', pro_alt=_v['pro_alt'], pro_m=_v['pro_m'],
        pro_f=_v['pro_f'], pro_n=_v['pro_n'], kitap_b=Y('Optisyenlik 101', _d), kitap_alt=_v['kitap_alt'], kitap_git=_v['kitap_git'], kitap_img='kitapoku-9',
        giz_b=_v['giz_b'], giz_alt=_v['giz_alt'], giz_git=_v['giz_git'], dil_ad=_v['ad'])
T['tr']['dil_ad'], T['en']['dil_ad'] = 'Türkçe', 'English'

S12 = {
 'tr': [('Oyunlar', '%d oyun: Günün Vakası, Hatayı Bul, Fokometre Yarışı, Çerçeve Ustası, Fundus Avcısı, Retinoskopi Refleksi, iki kişilik Optik Düello, Kelime Avı ve diğerleri.' % N_OYUN),
        ('Ders Defteri', 'Yazıyla ya da kalemle not; yanlış yaptığınız soruyu ve sözlük terimini tek dokunuşla ekleyin. Kart kart tekrar ve PDF.'),
        ('Mevzuatın güncel metni', '5193 sayılı Kanun, Optisyenlik Müesseseleri Hakkında Yönetmelik ve 12 metin daha uygulamanın içinde: madde madde, aranabilir, tarihli.'),
        ('Kitap artık gerçek bir okuyucu', 'Gündüz, sepya ve gece teması; altı yazı tipi; not alma, vurgulama, sesli okuma ve her bölüm için 10 soruluk sınav.'),
        ('Miyopi Kontrol Camları', 'DIMS, HALT, CARE ve DOT teknolojileri şemaları ve kanıtlarıyla yan yana.'),
        ('Renk testi', 'Ishihara düzeninde 15 plakalık tarama.'),
        ('Cam Gösterim Stüdyosu', 'Fotokromik canlandırma ve seçim özetini paylaşma.'),
        ('Rehber', 'Tam ekran Türkiye haritası ve daha derli toplu liste.'),
        ('Kısa uygulama turu', 'İlk açılışta isteyenin geçebildiği tanıtım; ana sayfada yaklaşan önemli gün kartı.')],
 'en': [('Games', '%d games: Case of the Day, Spot the Error, Lensmeter Race, Frame Master, Fundus Hunter, Retinoscopy Reflex, two-player Optics Duel, Word Hunt and more.' % N_OYUN),
        ('Study Notebook', 'Typed or handwritten notes; add a missed question or a glossary term with one tap. Flashcard review and PDF export.'),
        ('The book becomes a real reader', 'Day, sepia and night themes; six typefaces; notes, highlighting, read aloud and a 10-question quiz for every chapter.'),
        ('Myopia Control Lenses', 'DIMS, HALT, CARE and DOT side by side with diagrams and evidence.'),
        ('Colour test', '15-plate screening in the Ishihara layout.'),
        ('Lens Demo Studio', 'Photochromic animation and a shareable summary.'),
        ('A short app tour', 'A skippable introduction on first launch; an upcoming awareness day card on the home screen.')],
}

# Açılış sayfasında 1.4 duyurusu (alt sayfaları Türkçe/İngilizce olduğu için yalnız bu iki dilde).
HABER14 = {'tr': ('Yeni: 1.4', 'Çerçeve Tarayıcı, Nistagmus İzleyici, Göz Kırpma Sayacı, Damar Görüntüleme, Kendim için düzeni ve yedi yeni dil.', 'Yenilikler'),
           'en': ('New: 1.4', 'Frame Scanner, Nystagmus Tracker, Blink Counter, Surface Vessel View, a “For myself” mode and seven new languages.', "What's new")}
# Uygulamadaki 1.4 notlarında olmayan, sitede yazılan yeni araçlar (yalnız tr/en Yenilikler sayfası).
SURUM14_EK = {'tr': [('Çerçeve Tarayıcı', 'Çerçevenin fotoğrafından cam şeklini çıkarır, reçeteye göre 3B kalınlık önizlemesi gösterir. PRO ile kullanılır; günde 3 ücretsiz deneme.'),
                     ('Nistagmus İzleyici ve Göz Kırpma Sayacı', 'Göz hekimleri için iki yeni muayene aracı: kamerayla göz hareketini kaydedip çözümleyin; kırpma sıklığını ve kırpmalar arası süreyi ölçün.'),
                     ('Damar Görüntüleme', 'Kamera görüntüsünde yüzeydeki damarları belirginleştirir.'),
                     ('Formül Kartları', 'En çok kullanılan 26 optik formül; konu konu çevirin, tekrar edin.'),
                     ('Sesli Görme Testi', 'Rakamı sesli söyleyin; kamera mesafeyi ölçer. İsterseniz ikinci bir telefon uzaktan kumanda olur.')],
              'en': [('Frame Scanner', 'Takes the lens shape from a photo of the frame and shows a 3D thickness preview for the prescription. Works with PRO; 3 free tries a day.'),
                     ('Nystagmus Tracker and Blink Counter', 'Two new examination tools for eye doctors: record and analyse eye movement with the camera; measure blink rate and the time between blinks.'),
                     ('Surface Vessel View', 'Makes surface vessels easier to see in the camera image.'),
                     ('Formula Cards', 'The 26 most used optical formulas; flip and review them topic by topic.'),
                     ('Voice Vision Test', 'Say the digit out loud; the camera measures the distance. A second phone can serve as a remote control.')]}
# Açılışta "1.4 ile gelen yeni araçlar" kartları (araç adı ve açıklaması uygulamanın çevirisinden).
YENI14 = ['tarayici', 'nistagmus', 'kirpma', 'damar', 'mksimulator', 'formulkart', 't-sesli', 'guneskat']
YENI14_B = {'tr': '1.4 ile gelen yeni araçlar', 'en': 'New tools in 1.4', 'es': 'Nuevas herramientas en la 1.4', 'de': 'Neue Werkzeuge in 1.4',
            'pt': 'Novas ferramentas na 1.4', 'it': 'Nuovi strumenti nella 1.4', 'ar': 'أدوات جديدة في الإصدار 1.4', 'az': '1.4-də yeni alətlər',
            'fr': 'Nouveaux outils de la 1.4', 'zh': '1.4 版新增工具', 'ja': '1.4 の新しいツール', 'ko': '1.4의 새 도구',
            'id': 'Alat baru di 1.4', 'ms': 'Alat baharu dalam 1.4', 'hi': '1.4 में नए टूल'}
# Açılış başlığında sarı vurgulanan son bölüm (virgülsüz başlıklar için; ötekiler son virgülden bölünür).
VURGU = {'tr': 'tek uygulamada.', 'de': 'in einer App.', 'pt': 'em um só app.', 'az': 'bir tətbiqdə.', 'ko': '앱 하나에.'}
def baslik_vurgu(d, h):
    v = VURGU.get(d)
    if v and h.endswith(v):
        return e(h[:-len(v)]) + '<span class="vurgu">' + e(v) + '</span>'
    i = max(h.rfind(c) for c in (',', '，', '、', '،'))
    if i < 0: return e(h)
    return e(h[:i + 1]) + ' <span class="vurgu">' + e(h[i + 1:].strip()) + '</span>'
# Cihaz çizimleri: Apple görseli değil, CSS ile çizilmiş sade çerçeve. Durum çubuğu ekran görüntüsündeki boş şeride oturur.
DURUM = '<span class="durum" aria-hidden="true"><b>9:41</b><i></i></span>'
def telefon(ic, sinif=''):
    return f'<div class="cihaz telefon{sinif}"><div class="ekran">{ic}{DURUM}</div></div>'
def tablet(ic):
    return f'<div class="cihaz tablet"><div class="ekran">{ic}</div></div>'
T['tr']['ipad_b'], T['en']['ipad_b'] = 'iPad\'de de', 'On iPad too'

LOGO = '<svg viewBox="0 0 120 120" aria-hidden="true"><g transform="translate(60 61) scale(.98) translate(-60 -59)"><g fill="currentColor"><rect x="14" y="22" width="28" height="14" rx="3"/><rect x="78" y="22" width="28" height="14" rx="3"/><rect x="25" y="42" width="23" height="12" rx="3"/><rect x="72" y="42" width="23" height="12" rx="3"/><rect x="35" y="60" width="18" height="10" rx="2.5"/><rect x="67" y="60" width="18" height="10" rx="2.5"/><rect x="43.5" y="76" width="13" height="8" rx="2"/><rect x="63.5" y="76" width="13" height="8" rx="2"/></g><circle cx="60" cy="96" r="5.5" fill="#ffd400"/></g></svg>'
ELMA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M12 4v11m0 0l-4.500-4.500M12 15l4.500-4.500M5 20h14"/></svg>'

def sayfa(t, anahtar, baslik, ozet, govde, yol, es_yol, sinif=''):
    """Ortak kabuk. es_yol: diğer dildeki karşılık."""
    y = t['yol']
    menu = ''.join('<a href="%s"%s>%s<span>%s</span></a>' % (y[k], ' aria-current="page"' if k == anahtar else '', m_ikon(k), e(ad)) for k, ad in t['menu'])
    tr_yol, en_yol = (yol, es_yol) if t['dil'] == 'tr' else (es_yol, yol)
    alt = ' · '.join('<a href="%s">%s</a>' % (y[k], e(t['alt'][k])) for k in ('kitap', 'yeni', 'destek', 'giz', 'sart'))
    return f'''<!DOCTYPE html>
<html lang="{t['dil']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(ozet)}">
<link rel="canonical" href="{ALAN}{yol}">
<link rel="alternate" hreflang="tr" href="{ALAN}{tr_yol}">
<link rel="alternate" hreflang="en" href="{ALAN}{en_yol}">
<link rel="alternate" hreflang="x-default" href="{ALAN}{en_yol}">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(ozet)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{ALAN}{yol}">
<meta property="og:image" content="{ALAN}/img/paylasim-{t['dil']}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6839302205">
<meta name="theme-color" content="#0A5FD1">
<link rel="icon" href="/ikon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/ikon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Exo+2:wght@500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
</head>
<body class="{sinif}">
<a class="atla" href="#icerik">{'İçeriğe geç' if t['dil']=='tr' else 'Skip to content'}</a>
<header class="ust">
  <a class="marka" href="{y['ana']}" aria-label="Vizus">{LOGO}<span>Vizus</span></a>
  <nav aria-label="{'Ana menü' if t['dil']=='tr' else 'Main'}">{menu}</nav>
  <div class="ust-sag">
    <a class="dil" href="{es_yol}" lang="{'en' if t['dil']=='tr' else 'tr'}" data-dil="{'en' if t['dil']=='tr' else 'tr'}">{t['diger_ad']}</a>
    {indir(t, False)}
  </div>
</header>
<main id="icerik">
{govde}
</main>
<footer class="alt">
  <div class="alt-ic">
    <a class="marka" href="{y['ana']}">{LOGO}<span>Vizus</span></a>
    <p class="alt-bag">{alt}</p>
    <p>{e(t['alt_not'])}</p>
    <p>{e(t['satici'])} · <a href="mailto:{E_POSTA}">{E_POSTA}</a> · <a href="https://www.cagataygulumser.com">{e(t['site'])}</a></p>
    <p class="kucuk-yazi">© {datetime.date.today().year} Çağatay Gülümser. Apple, App Store, iPhone {'ve' if t['dil']=='tr' else 'and'} iPad, Apple Inc. {'şirketinin ticari markalarıdır.' if t['dil']=='tr' else 'trademarks.'}</p>
  </div>
</footer>
<script src="/site.js" defer></script>
</body>
</html>
'''

# Açılış: araç seçilince başlık, ekran görüntüsü ve eksen işareti birlikte değişir; kendiliğinden de ilerler.
VITRIN_JS = """function(){
  var v=document.querySelector('.vitrin');if(!v||v.getAttribute('data-hazir'))return;v.setAttribute('data-hazir','1');
  var serit=v.querySelector('.v-serit'),dug=serit.querySelectorAll('button'),on=v.querySelectorAll('.v-on img'),arka=v.querySelectorAll('.v-arka img');
  var az=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches,i=0,n=dug.length;
  var sec=function(k){
    i=k;
    for(var j=0;j<n;j++){dug[j].setAttribute('aria-pressed',j===k?'true':'false');if(on[j])on[j].className=j===k?'acik':'';if(arka[j])arka[j].className=j===(k+1)%n?'acik':''}
    if(serit.scrollWidth>serit.clientWidth)serit.scrollLeft=dug[k].offsetLeft-(serit.clientWidth-dug[k].offsetWidth)/2;
  };
  for(var k=0;k<n;k++)(function(k){
    dug[k].addEventListener('click',function(){v.classList.remove('oto');sec(k)});
    dug[k].addEventListener('animationend',function(){if(v.classList.contains('oto')&&k===i)sec((k+1)%n)});
  })(k);
  if(!az)v.classList.add('oto');
}"""

MENU_IKON = {
 'ana': '<path d="M4 4h6.5v6.5H4zM13.5 4H20v6.5h-6.5zM4 13.5h6.5V20H4zM13.5 13.5H20V20h-6.5z"/>',
 'kitap': '<path d="M12 6.5C10 5 7.5 4.5 4 4.5v13c3.5 0 6 .5 8 2 2-1.500 4.500-2 8-2v-13c-3.500 0-6 .5-8 2zM12 6.500v13"/>',
 'yeni': '<path d="M12 3.500l1.900 5.100 5.100 1.900-5.100 1.900L12 17.500l-1.900-5.100L5 10.500l5.100-1.900zM18.500 15.500l.8 2.200 2.200.8-2.200.8-.8 2.200-.8-2.200-2.200-.8 2.200-.8z"/>',
 'destek': '<path d="M4.500 5.500h15v10.500h-8l-4.500 3.500v-3.500h-2.500zM9 9.500h6M9 12.500h4"/>',
}
def m_ikon(k):
    return '<svg class="mi" viewBox="0 0 24 24" aria-hidden="true" focusable="false">%s</svg>' % MENU_IKON[k]

# Apple'ın resmî "App Store'dan indirin" rozeti: Apple'ın rozet hizmetinden indirilen özgün SVG'ler, değiştirilmeden
# (tools.applemediaservices.com/api/badges/download-on-the-app-store/<black|white>/<tr-tr|en-us>). Bazı kurum ağları
# Apple'ın o adresini engellediği için dosyalar sitenin kendi görselleriyle birlikte sunulur.
AS_ROZET = '/img/rozet/%s-%s.svg'

def indir(t, buyuk=True, renk='black'):
    d = t['dil']
    m = 'tr' if d == 'tr' else 'en'
    return f'<a class="as-rozet{" buyuk" if buyuk else ""}" href="{MAGAZA[m]}"><img src="{AS_ROZET % (renk, "tr-tr" if m == "tr" else "en-us")}" alt="{e(t["indir"])}" width="{151 if m == "tr" else 120}" height="40"></a>'

def ana(t):
    d = t['dil']
    araclar = [a for a in ARAC if d == 'tr' or a[0] not in YALNIZ_TR]
    ad = lambda a: Y(a[1], d)
    kisa = lambda a: Y(a[2], d)
    il = t.get('img', d)
    gad = lambda gid, gtr, gen: gtr if d == 'tr' else gen if d == 'en' else t['grup'][gid]
    kim = ''
    for kod, kb, ka in t['kim']:
        gr = ''
        for gid, gtr, gen, kitle in GRUP:
            if kitle != kod: continue
            liste = [a for a in araclar if a[4] == gid]
            if not liste: continue
            sim = lambda a, b: '<img class="ai" src="/img/ikon/%s.webp" alt="" width="%d" height="%d" loading="lazy">' % (a[0], b, b)
            ogeler = ''.join('<li>%s<div><b>%s</b>%s%s<span>%s</span></div></li>' % (sim(a, 38), e(ad(a)), ' <i class="pro">PRO</i>' if a[0] in PRO_ARAC else '', ' <i class="pro yeni">1.2</i>' if a[0] in YENI12 or (d == 'en' and a[0] in EN_YENI12) else '', e(kisa(a))) for a in liste)
            gr += f'<details><summary>{sim(liste[0], 44)}<span>{e(gad(gid, gtr, gen))}</span><small>{t["arac_say"].format(len(liste))}</small></summary><ul class="arac ikonlu">{ogeler}</ul></details>'
        kim += f'<section class="kim-s"><h3>{e(kb)}</h3><p>{e(ka)}</p>{gr}</section>'
    ekran = ''.join(f'<figure>{telefon(f"<img src=\"/img/{il}-{k}.jpg\" alt=\"{e(a)}\" width=\"660\" height=\"1434\" loading=\"lazy\">")}<figcaption>{e(a)}</figcaption></figure>' for k, a in t['ekran'])
    yeni14 = ''.join('<li><img class="ai" src="/img/ikon/%s.webp" alt="" width="48" height="48" loading="lazy"><div><b>%s</b>%s<span>%s</span></div></li>' % (a[0], e(ad(a)), ' <i class="pro">PRO</i>' if a[0] in PRO_ARAC else '', e(kisa(a))) for i in YENI14 for a in araclar if a[0] == i)
    sayi = ''.join(f'<div><b>{s}</b><span>{e(a)}</span></div>' for s, a in t['sayi'])
    satir = ''.join(f'<span class="s{i}">{e(s)}</span>' for i, s in enumerate(t['h1']))
    rozet = '' if KITAP_YAYINDA else f'<span class="rozet">{e(t["yakinda"])}</span>'
    pro_ad = [ad(a) for a in ARAC if a[0] in PRO_ARAC and a[0] not in YENI12 and a[4] != 'miyopi']
    pro_ad = ', '.join(pro_ad[:-1]) + t.get('ve', ' ve ' if d == 'tr' else ' and ') + pro_ad[-1]
    t = dict(t, pro_m=[m.replace('@@PRO@@', pro_ad) for m in t['pro_m']])
    h14 = HABER14.get(d)
    haber14 = f'<p class="haber"><span class="rozet">{e(h14[0])}</span> {e(h14[1])} <a href="{t["yol"]["yeni"]}">{e(h14[2])}</a></p>' if h14 else ''
    ek = dict(t['ekran'])
    ipad = ''.join(f'<figure>{tablet(f"<img src=\"/img/{il}-ipad-{k}.jpg\" alt=\"{e(ek[a])}\" width=\"834\" height=\"1210\" loading=\"lazy\">")}<figcaption>{e(ek[a])}</figcaption></figure>' for k, a in (('ana', 'ana'), ('studyo', 'studyo-0'), ('esel', 'esel-0')))
    haber = haber14 if SURUM12_YAYINDA else f'<p class="haber"><span class="rozet">{e(t["yeni12"])}</span> {e(t["haber12"])} <a href="{t["yol"]["yeni"]}">{e(t["haber_git"])}</a></p>'
    v = t['vitrin']
    suslu = '<div class="v-ikonlar" aria-hidden="true">' + ''.join(f'<img src="/img/ikon/{i}.webp" alt="" width="96" height="96">' for i in ('esel', 'studyo', 'tarayici', 'formulkart')) + '</div>'
    def resimler(kay):
        return ''.join(f'<img src="/img/{il}-{k}.jpg" alt="{e(a) if i == kay and kay == 0 else ""}" width="660" height="1434"{" class=\"acik\"" if i == kay else " loading=\"lazy\""}>' for i, (k, a, _, _) in enumerate(v))
    secici = ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{e(a)}</button>' for i, (k, a, soz, aci) in enumerate(v))
    g = f'''<section class="vitrin">
  <div class="v-ic">
    <div class="v-yazi">
      <h1>{baslik_vurgu(d, t['h_sabit'])}</h1>
      <p class="v-alt">{e(t['h_alt'])}</p>
      <div class="v-indir">{indir(t)}<p class="not">{e(t['ucretsiz'])}</p></div>
      {haber}
    </div>
    <div class="v-sahne"><div class="v-telefon v-arka cihaz telefon" aria-hidden="true"><div class="ekran">{resimler(1)}{DURUM}</div></div><div class="v-telefon v-on cihaz telefon"><div class="ekran">{resimler(0)}{DURUM}</div></div>{suslu}</div>
  </div>
  <div class="v-secici" role="group" aria-label="{e(t['vitrin_ad'])}"><div class="v-serit">{secici}</div></div>
</section>
<section class="sayilar" aria-label="{e(t['baslik'])}">{sayi}</section>
<section class="yeni14"><h2>{e(YENI14_B.get(d, YENI14_B['en']))}</h2><ul class="y14">{yeni14}</ul></section>
<section class="kim"><h2>{e(t['kim_b'])}</h2><div class="kim-iz">{kim}</div></section>
<section class="ekranlar"><h2>{e(t['ekran_b'])}</h2><div class="serit" tabindex="0">{ekran}</div></section>
<section class="ekranlar ipad"><h2>{e(t.get('ipad_b', 'iPad'))}</h2><div class="serit" tabindex="0">{ipad}</div></section>
<section class="pro-b">
  <div>
    <h2 class="pro-logo" aria-label="{e(t['pro_b'])}"><span class="pl-simge">{LOGO}</span><span class="pl-ad" aria-hidden="true">Vizus</span><span class="pl-pro" aria-hidden="true">PRO</span></h2>
    <p class="giris">{e(t['pro_alt'])}</p>
    <ul class="tik">{''.join('<li>%s</li>' % e(m) for m in t['pro_m'])}</ul>
    <p class="fiyat">{e(t['pro_f'])}</p>
    <p class="not">{e(t['pro_n'])}</p>
  </div>
</section>
<section class="kitap-t">
  {telefon(f'<img src="/img/{il}-{t.get("kitap_img", "kitap-9")}.jpg" alt="{e(t["kitap_b"])}" width="660" height="1434" loading="lazy">')}
  <div>
    {rozet}
    <h2>{e(t['kitap_b'])}</h2>
    <p class="giris">{e(t['kitap_alt'])}</p>
    <a class="ok" href="{t['yol']['kitap']}">{e(t['kitap_git'])}</a>
  </div>
</section>
<section class="gizli">
  <h2>{e(t['giz_b'])}</h2>
  <p class="giris">{e(t['giz_alt'])}</p>
  <a class="ok" href="{t['yol']['giz']}">{e(t['giz_git'])}</a>
</section>
<section class="son">{indir(t)}<p class="not">{e(t['ucretsiz'])}</p></section>'''
    return g

KITAP_IKON = ['<path d="M5 4.5h10.5a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z M5 17a3 3 0 0 1 3-3h10.5"/>', '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.3c-.7.3-1 .8-1 1.5v.4M12 16.6v.1"/>', '<path d="M8 6.5h11M8 12h11M8 17.5h11M3.8 6.5l1 1 1.7-2M3.8 12l1 1 1.7-2M3.8 17.5l1 1 1.7-2"/>', '<path d="M14.5 6.5a4 4 0 0 1 3 6.700L12 18l-5.500-5.500a4 4 0 0 1 5.700-5.600zM9 15l-4.500 4.500"/>', '<path d="M7 8V4h10v4M7 17H5a1 1 0 0 1-1-1v-6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v6a1 1 0 0 1-1 1h-2M7 14h10v6H7z"/>', '<path d="M4 9.5a12 12 0 0 1 16 0M7 12.800a7.500 7.500 0 0 1 10 0M10 16a3 3 0 0 1 4 0M12 19.200v.1M4 4l16 16"/>']
KITAP_EK = {
 'tr': dict(sayi=[('18', 'bölüm'), ('6', 'ek'), ('7', 'kısım'), ('15', 'dil')], kim_b='Kimler için?', kim=[('Optisyenlik öğrencileri', 'Okulda öğrendiğinizi mağazadaki işe bağlayan, sırayla ilerleyen bir rehber.'), ('Yeni mezun optisyenler', 'İlk aylarda en çok sorulan sorular: reçete, ölçü, cam seçimi ve şikâyetler.'), ('Deneyimli optisyenler', 'Ekibe yeni katılanlara verebileceğiniz ortak bir başvuru kaynağı.')],
   ucret_alt='Kitabın bir kısmı herkese açık; tamamı tek seferlik satın alma ile açılır.', katki_b='Okur katkıları', katki='Kitaba eklenmesini istediğiniz bir bilgi, örnek ya da düzeltme varsa bize yazın. Uygun bulunan katkılar sonraki güncellemede, bölümün sonuna adınızla eklenir.', katki_git='Katkı gönder', bolum='bölüm', ucretsiz='Ücretsiz', vurgu='PRO ile'),
 'en': dict(sayi=[('18', 'chapters'), ('6', 'appendices'), ('7', 'parts'), ('15', 'languages')], kim_b='Who is it for?', kim=[('Opticianry students', 'A step-by-step guide that links what you learn at school to work in the shop.'), ('Newly qualified opticians', 'The questions that come up most in the first months: prescriptions, measuring, lens choice and complaints.'), ('Experienced opticians', 'A shared reference you can hand to new members of your team.')],
   ucret_alt='Part of the book is open to everyone; the whole book unlocks with a one-time purchase.', katki_b='Reader contributions', katki='If there is information, an example or a correction you would like to see in the book, write to us. Suitable contributions are added at the end of the chapter, with your name, in a later update.', katki_git='Send a contribution', bolum='chapters', ucretsiz='Free', vurgu='With PRO'),
}

def kitap(t):
    k, d = t['k'], t['dil']
    x = KITAP_EK[d]
    ne = ''.join(f'<div class="kn"><span class="kn-ik"><svg viewBox="0 0 24 24" aria-hidden="true">{KITAP_IKON[i % len(KITAP_IKON)]}</svg></span><h3>{e(b)}</h3><p>{e(a)}</p></div>' for i, (b, a) in enumerate(k['ne']))
    n = 0; ic = ''
    for no, ad_, bl in k['kisim']:
        li = ''
        for b in bl:
            n += 1; li += f'<li><b>{n}</b>{e(b)}</li>'
        ic += f'<details{" open" if no=="I" else ""}><summary><span><i>{no}</i>{e(ad_)}</span><small>{len(bl)} {e(x["bolum"])}</small></summary><ol class="bolum">{li}</ol></details>'
    uc = ''
    for i, (b, a) in enumerate(k['ucret']):
        sinif = ' vurgu' if i == 2 else ''
        uc += f'<div class="kf{sinif}">{"<span class=\"kf-rozet\">PRO</span>" if i == 2 else ""}<h3>{e(b)}</h3><p>{e(a)}</p></div>'
    sayi = ''.join(f'<div><b>{a}</b><span>{e(b)}</span></div>' for a, b in x['sayi'])
    kim = ''.join(f'<div><h3>{e(b)}</h3><p>{e(a)}</p></div>' for b, a in x['kim'])
    rozet = '' if KITAP_YAYINDA else f'<span class="rozet">{e(t["yakinda"])}</span>'
    return f'''<section class="kitap-v">
  <div class="kv-ic">
    <div class="kv-yazi">
      <p class="kv-ust"><span>{'E-KİTAP' if d == 'tr' else 'E-BOOK'}</span>{'Vizus içinde' if d == 'tr' else 'Inside Vizus'}</p>
      <h1>{e(k['h1'])}</h1>
      <p class="kv-alt">{e(k['alt'])}</p>
      <p class="kv-yazar">{e(k['yazar'])}</p>
      {rozet}
      <div class="v-indir">{indir(t)}</div>
    </div>
    <div class="kv-sahne">{telefon(f'<img src="/img/{d}-kitap-9.jpg" alt="{e(k["h1"])}" width="660" height="1434">')}{telefon('<img src="/img/%s-kitapoku-9.jpg" alt="" width="660" height="1434">' % d)}</div>
  </div>
</section>
<section class="sayilar kitap-sayi">{sayi}</section>
<section class="izgara"><h2>{e(k['ne_b'])}</h2><div class="kn-izgara">{ne}</div></section>
<section class="izgara kim-k"><h2>{e(x['kim_b'])}</h2><div class="uclu">{kim}</div></section>
<section class="icindekiler"><h2>{e(k['icin_b'])}</h2>{ic}</section>
<section class="izgara ucret"><h2>{e(k['ucret_b'])}</h2><p class="giris">{e(x['ucret_alt'])}</p><div class="kf-izgara">{uc}</div><p class="not">{e(k['uyari'])}</p></section>
<section class="katki"><div><h2>{e(x['katki_b'])}</h2><p class="giris">{e(x['katki'])}</p><a class="dugme" href="mailto:{E_POSTA}?subject={'Optisyenlik%20101%20katk%C4%B1' if d == 'tr' else 'Opticianry%20101%20contribution'}">{e(x['katki_git'])}</a></div></section>
<section class="son">{indir(t)}<p class="not">{e(t['ucretsiz'])}</p></section>'''

def swift(s):
    return s.replace('\\"', '"').replace('\\n', '\n')

# Yasal metinlerin açılır kapanır görünümü: metin birebir korunur, yalnızca etiketler sarılır.
YASAL_UI = {
 'gizlilik': ('tr', 'GİZLİLİK', ('kosullar', 'Kullanım koşulları')),
 'kosullar': ('tr', 'KULLANIM KOŞULLARI', ('gizlilik', 'Gizlilik politikası')),
 'privacy': ('en', 'PRIVACY', ('terms', 'Terms of use')),
 'terms': ('en', 'TERMS', ('privacy', 'Privacy policy')),
}
def yasal_akordeon(adres, ham, ui=None):
    import re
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
    kartlar, ilk = '', ''
    n = 0
    for i, (t, ic) in enumerate(bol):
        if i == 0 and adres.startswith(('gizlilik', 'privacy')):
            ilk = f'<section class="yk-ozet"><h2>{t}</h2>{ic}</section>'
            continue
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

# 13 dilde yasal sayfalar: uygulamanın çevirisi + kaynak/yasal_diller.py (iOS + Android bölümleri).
def yasal_dil_sayfalari():
    import re, html as H, importlib.util
    sp = importlib.util.spec_from_file_location('yasal_diller', os.path.join(KOK, 'kaynak', 'yasal_diller.py'))
    YD = importlib.util.module_from_spec(sp); sp.loader.exec_module(YD)
    def uyg(k, loc):
        k = swift(k)
        v = X[k]['localizations'][loc]['stringUnit']['value']
        return v
    G = dict((swift(a), swift(b)) for a, b in GIZ); S = dict((swift(a), swift(b)) for a, b in SART)
    tr_giz = open(os.path.join(KOK, 'kaynak', 'yasal', 'gizlilik.html'), encoding='utf-8').read()
    araclar_tr = H.unescape(re.search(r'TrueDepth kamerayı ve ARKit yüz izlemeyi kullanır: (.*?)\.</p>', tr_giz).group(1))
    araclar_tr = araclar_tr.split(', '); araclar_tr[-1:] = araclar_tr[-1].rsplit(' ve ', 1)
    def p(*parcalar):
        out = ''
        for i, x in enumerate(parcalar):
            x = e(x).replace(E_POSTA, f'<a href="mailto:{E_POSTA}">{E_POSTA}</a>')
            out += ('<p>' if i == 0 else '<p style="margin-top:.8em">') + x + '</p>'
        return out
    sonuc = {}
    for d, t in YD.D.items():
        loc = DILLER[d]['loc']
        iki = '：' if d in ('zh', 'ja') else ': '
        ios = lambda x: t['ios'] + iki + x
        andr = lambda x: 'Android' + iki + x
        par = lambda k: [x for x in uyg(k, loc).split('\n\n')]
        kitap = uyg('Optisyenlik 101', loc)
        adlar = [uyg(a, loc) for a in araclar_tr]
        ayr = '、' if d in ('zh', 'ja') else ('، ' if d == 'ar' else ', ')
        araclar = ayr.join(adlar[:-1]) + t['ve'] + adlar[-1]
        def bolum(baslik, govde): return f'<section><h2>{e(baslik)}</h2>{govde}</section>'
        def app(k, src): return bolum(uyg(k, loc), p(*par(src[k])))
        g = ''.join([
            app('Kısaca', G), app('Kamera', G),
            bolum(t['h_yuz'], p(t['yuz1'].replace('{araclar}', araclar), t['yuz2'], t['yuz3'], t['yuz4'])),
            app('Mikrofon', G), app('Fotoğraflar', G),
            bolum(uyg('Konum', loc), p(ios(uyg(G['Konum'], loc)), andr(t['konum_and']))),
            bolum(t['h_yerel'], p(ios(t['yerel_ios']), andr(t['yerel_and']))),
            app('Müşteri ve hasta kayıtları', G),
            bolum(uyg('Yedekleme ve silme', loc), p(ios(uyg(G['Yedekleme ve silme'], loc)), andr(t['yedek_and']))),
            app('PDF, yazdırma ve paylaşma', G), app('Bildirimler', G), app('Rehber başvurusu', G),
            app('Geri bildirim ve kitap katkısı', G), app('İnternet bağlantısı', G),
            bolum(t['h_ml'], p(t['ml'])),
            bolum(uyg('Satın alma', loc), p(t['satin'].replace('{kitap}', kitap))),
            app('KVKK aydınlatma metni', G), app('Değişiklikler', G), app('İletişim', G)])
        pro = par(S['Vizus PRO aboneliği'])
        assert len(pro) == 2, (d, len(pro))
        s_ = ''.join([
            app('Kullanım amacı', S), app('Testler ve kamerayla ölçüm', S), app('Mesleki sorumluluk', S),
            bolum(uyg('Vizus PRO aboneliği', loc), p(pro[0], ios(pro[1]), andr(t['pro_and']))),
            bolum(uyg('Ücretsiz deneme ve kodlar', loc), p(t['den1'], ios(t['den_ios']), t['den_kod'])),
            app('Optisyenlik 101 kitabı', S), app('Eklediğiniz içerik', S), app('Mevzuat bilgileri', S),
            app('Rehber kayıtları', S), app('Fikri haklar', S), app('Sorumluluğun sınırı', S),
            app('Uygulanacak hukuk', S), app('Değişiklikler', S)])
        h_g, h_s = uyg('Gizlilik politikası', loc), uyg('Kullanım şartları', loc)
        for tur, govde, h1, ust, obur, obur_ad in (('privacy', g, h_g, t['ust_g'], 'terms-' + d, h_s), ('terms', s_, h_s, t['ust_s'], 'privacy-' + d, h_g)):
            ham = f'<article class="metin"><h1>{e(h1)}</h1><p class="not">{e(t["guncel"])}</p>{govde}</article>'
            sonuc[f'{tur}-{d}'] = (h1, yasal_akordeon(tur, ham, (e(ust), obur, e(obur_ad), e(t['ac']), e(t['kapa']), e(t['say']))))
    return sonuc

def yasal_metin(h):
    import re, html as H
    h = re.sub(r'<p class="ust-yazi">.*?</p>|<div class="yk-arac">.*?</div>|<a class="yk-obur".*?</a>|<span class="sk-no">.*?</span>', '', h)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def yasal_sayfa(t, bolum, liste, ek):
    d = t['dil']
    ogeler = [(swift(a), swift(b)) for a, b in liste]
    if d == 'en': ogeler = [(EN(a), EN(b)) for a, b in ogeler]
    # iletişim maddesi sonda kalsın, kitap maddesi ondan önce
    son = ogeler[-1:] if bolum == 'g' else []
    govde = ogeler[:-1] if bolum == 'g' else ogeler
    govde = govde + (ek if isinstance(ek, list) else [ek]) + son
    h = ''.join(f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>' for a, b in govde)
    h = h.replace(E_POSTA, f'<a href="mailto:{E_POSTA}">{E_POSTA}</a>')
    return f'<article class="metin"><h1>{e(t[bolum]["h1"])}</h1><p class="not">{e(t["guncel"])}</p>{h}</article>'

def destek(t):
    dd = t['d']
    sss = ''.join(f'<details><summary><span>{e(s)}</span></summary><p>{e(c)}</p></details>' for s, c in dd['sss'])
    return f'''<article class="metin"><h1>{e(dd['h1'])}</h1><p class="giris">{e(dd['alt'])}</p>
<p><a class="dugme" href="mailto:{E_POSTA}?subject=Vizus">{e(dd['yaz'])}</a> <span class="not">{E_POSTA}</span></p>
<div class="sss">{sss}</div></article>'''

def yenilik(t):
    yy, d = t['y'], t['dil']
    # Uygulamadaki liste yeniden eskiye sıralı; 1.0 notları "Koyu görünüm" maddesiyle başlar, öncesi sonraki sürümlere aittir.
    ilk10 = next(i for i, (a, _) in enumerate(NOT10) if a == 'Koyu görünüm')
    n10 = [(swift(a), swift(b)) for a, b in NOT10[ilk10:] if 'Optisyenlik 101' not in a]
    if d == 'en':
        n10 = [(EN(a), EN(b)) for a, b in n10 if a not in ('Akademi ve Sınav Merkezi', 'Optik mağaza ve göz merkezi rehberi')]
    l10 = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in n10)
    l11 = ''.join(f'<li><span>{e(m)}</span></li>' for m in yy['s11_m'])
    l12 = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in S12[d])
    l14 = ''.join(f'<li><b>{e(SURUM14_DIL[d][0] if a == "Japonca ve Fransızca" else Y(swift(a), d))}</b><span>{e(SURUM14_DIL[d][1] if a == "Japonca ve Fransızca" else Y(swift(b), d))}</span></li>' for a, b in SURUM14)
    l14 = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in SURUM14_EK.get(d, [])) + l14
    l13 = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in SURUM13[d])
    t12 = SURUM12_TARIH[0 if d == 'tr' else 1] if SURUM12_YAYINDA else ('yakında' if d == 'tr' else 'coming soon')
    sv = 'Sürüm' if d == 'tr' else 'Version'
    say = (lambda n: f'{n} yenilik') if d == 'tr' else (lambda n: f'{n} changes')
    kart = lambda no, tarih, liste, n, acik, ozet: f'<details class="sk"{" open" if acik else ""}><summary><span class="sk-no">{no}</span><span class="sk-bas"><b>{e(sv)} {no}</b><small>{e(tarih)} · {e(say(n))}</small><em>{e(ozet)}</em></span><span class="sk-ok" aria-hidden="true"></span></summary><ul class="arac sk-liste">{liste}</ul></details>'
    ilk = lambda l: re.findall(r'<b>(.*?)</b>', l)[:3]
    oz = lambda l: ' · '.join(html.unescape(x) for x in ilk(l)) if ilk(l) else ''
    kartlar = (kart('1.4', SURUM14_TARIH[0 if d == 'tr' else 1], l14, l14.count('<li>'), True, oz(l14)) +
               kart('1.3', SURUM13_TARIH[0 if d == 'tr' else 1], l13, l13.count('<li>'), False, oz(l13)) +
               kart('1.2', t12, l12, l12.count('<li>'), False, oz(l12)) +
               kart('1.1', yy['s11_d'], l11, l11.count('<li>'), False, html.unescape(re.sub('<[^>]+>', '', yy['s11_m'][0]))[:90] + '…') +
               kart('1.0', yy['s10_d'], l10, l10.count('<li>'), False, oz(l10)))
    giris = 'Her sürümde gelen yeni araçlar ve iyileştirmeler. Bir sürümün ayrıntısını görmek için üstüne dokunun.' if d == 'tr' else 'New tools and improvements in every release. Tap a version to see the details.'
    return f'''<article class="metin yenilik-s"><p class="ust-yazi">{'SÜRÜM NOTLARI' if d == 'tr' else 'RELEASE NOTES'}</p><h1>{e(yy['h1'])}</h1><p class="giris">{e(giris)}</p>
<div class="sk-liste-dis">{kartlar}</div></article>'''

def yaz(yol, icerik):
    p = os.path.join(CIKTI, yol.strip('/'), 'index.html') if yol.endswith('/') else os.path.join(CIKTI, yol.strip('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(icerik)

tr, en = T['tr'], T['en']
yollar = []
for t, o in ((tr, en), (en, tr)):  # statik kopya yalnız iki dilde
    y, oy = t['yol'], o['yol']
    yaz(y['ana'], sayfa(t, 'ana', t['baslik'], t['ozet'], ana(t), y['ana'], oy['ana'], 'ana'))
    yaz(y['kitap'], sayfa(t, 'kitap', t['k']['baslik'], t['k']['ozet'], kitap(t), y['kitap'], oy['kitap'], 'kitap-s'))
    yaz(y['giz'], sayfa(t, 'giz', t['g']['baslik'] + ' · Vizus', t['g']['ozet'], yasal_sayfa(t, 'g', GIZ, [t['ek_giz']] + t['ek_giz_and']), y['giz'], oy['giz']))
    yaz(y['sart'], sayfa(t, 'sart', t['s']['baslik'] + ' · Vizus', t['s']['ozet'], yasal_sayfa(t, 's', SART, [t['ek_sart']] + t['ek_sart_and']), y['sart'], oy['sart']))
    yaz(y['destek'], sayfa(t, 'destek', t['d']['baslik'] + ' · Vizus', t['d']['ozet'], destek(t), y['destek'], oy['destek']))
    yaz(y['yeni'], sayfa(t, 'yeni', t['y']['baslik'] + ' · Vizus', t['y']['ozet'], yenilik(t), y['yeni'], oy['yeni']))
    yollar += list(y.values())
yok = f'<article class="metin"><h1>{e(tr["yok_b"])} / {e(en["yok_b"])}</h1><p class="giris">{e(tr["yok"])} {e(en["yok"])}</p><p><a class="ok" href="/">{e(tr["yok_git"])}</a> · <a class="ok" href="/en/">{e(en["yok_git"])}</a></p></article>'
yaz('/404.html', sayfa(tr, '', tr['yok_b'] + ' · Vizus', tr['yok'], yok, '/404.html', '/en/'))
yaz('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{ALAN}{y}</loc></url>\n' for y in yollar) + '</urlset>\n')
yaz('/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {ALAN}/sitemap.xml\n')
if 'VIZUS_CIKTI' not in os.environ: yaz('/CNAME', 'vizus.cagataygulumser.com\n')
yaz('/.nojekyll', '')
print('sayfa:', len(yollar) + 1, '· araç TR:', len(ARAC), '· araç EN:', len([a for a in ARAC if a[0] not in YALNIZ_TR]))

# ================= Blogger çıktısı =================
# Site Blogger'da barınır (vizus.cagataygulumser.com); görseller GitHub Pages'ten gelir.
# Çıktı: blogger/tema.xml (tema) ve blogger/sayfalar/<adres>.html (her Blogger sayfasının gövdesi).
VARLIK = 'https://cagataygulumser.github.io/vizus/'
B_YOL = {
 'tr': dict(ana='/', kitap='/p/kitap.html', giz='/p/gizlilik.html', sart='/p/kosullar.html', destek='/p/destek.html', yeni='/p/yenilikler.html'),
 'en': dict(ana='/p/en.html', kitap='/p/book.html', giz='/p/privacy.html', sart='/p/terms.html', destek='/p/support.html', yeni='/p/whats-new.html'),
}
for _d in DILLER: B_YOL[_d] = dict(B_YOL['tr' if _d == 'az' else 'en'], ana='/p/%s.html' % _d)
# Gizlilik ve koşullar her dilde ayrı sayfa (privacy-xx, terms-xx).
for _d in DILLER: B_YOL[_d].update(giz='/p/privacy-%s.html' % _d, sart='/p/terms-%s.html' % _d)
YASAL_DIL = {('%s-%s' % (_t, _d)): _d for _d in DILLER for _t in ('privacy', 'terms')}
EN_ADRES = ['en', 'book', 'privacy', 'terms', 'support', 'whats-new']
# Dile özel destek sayfaları (Blogger'da elle yazıldı; gövdeleri bu betikte üretilmez). Listede olmayan dil İngilizce destek sayfasına gider.
DESTEK = {'tr': 'destek', 'en': 'support', 'es': 'soporte', 'de': 'hilfe', 'pt': 'suporte', 'it': 'assistenza', 'ar': 'daam', 'az': 'destek-az'}
DESTEK_DIL = {v: k for k, v in DESTEK.items() if k not in ('tr', 'en')}
DIL_SIRA = ['tr', 'en', 'es', 'de', 'pt', 'it', 'ar', 'az', 'fr', 'zh', 'ja', 'ko', 'id', 'ms', 'hi']
# Bayraklar uygulamadaki dil seçimiyle aynı (flag-icons, MIT); Windows emoji bayrak göstermediği için SVG.
BAYRAK = {'tr': 'tr', 'en': 'us', 'es': 'es', 'de': 'de', 'pt': 'br', 'it': 'it', 'ar': 'sa', 'az': 'az', 'fr': 'fr', 'zh': 'cn', 'ja': 'jp', 'ko': 'kr', 'id': 'id', 'ms': 'my', 'hi': 'in'}
def bayrak(l): return '<img class="bayrak" src="%simg/bayrak/%s.svg" alt="" width="20" height="15" />' % (VARLIK, BAYRAK[l])
DUNYA = '<svg class="mi" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3a9 9 0 100 18 9 9 0 000-18zM3.500 12h17M12 3c2.500 2.500 3.700 5.500 3.700 9s-1.200 6.500-3.700 9c-2.500-2.500-3.700-5.500-3.700-9S9.500 5.500 12 3z"/></svg>'

def xhtml(h):
    h = re.sub(r'<(img|meta|link|br|input)\b([^>]*?)\s*/?>', r'<\1\2 />', h)
    h = h.replace('<details open>', '<details open="open">')
    h = h.replace('src="/img/', 'src="' + VARLIK + 'img/')
    return h

def blogger():
    global ELMA
    eski_elma, eski_yol = ELMA, {d: T[d]['yol'] for d in T}
    ELMA = ''
    for d in T: T[d]['yol'] = B_YOL[d]
    for d in DILLER: T[d]['yol'] = B_YOL[d]
    cik = os.path.join(KOK, 'blogger'); os.makedirs(os.path.join(cik, 'sayfalar'), exist_ok=True)
    def kabuk(t, o):
        y = t['yol']; d = t['dil']
        menu = ''.join('<a href="%s" data-yol="%s">%s<span>%s</span></a>' % (y[k], y[k], m_ikon(k), e(ad)) for k, ad in t['menu'])
        es = json.dumps({y[k]: o['yol'][k] for k in y})
        alt = ' · '.join('<a href="%s">%s</a>' % (y[k], e(t['alt'][k])) for k in ('kitap', 'yeni', 'destek', 'giz', 'sart'))
        secenek = ''.join('<a class="dil" href="%s" lang="%s" data-dil="%s" data-es=\'%s\'>%s<span>%s</span></a>' % (B_YOL[l]['ana'], l, l, e(json.dumps({y[k]: B_YOL[l][k] for k in y})), bayrak(l), e(T[l]['dil_ad'])) for l in DIL_SIRA)
        ust = f"""<header class="ust kabuk-{d}">
  <a class="marka" href="{y['ana']}">{LOGO}<span>Vizus</span></a>
  <nav>{menu}</nav>
  <div class="ust-sag">
    <details class="dil-sec"><summary aria-label="Language / Dil">{DUNYA}{bayrak(d)}<span class="dil-ad">{e(t['dil_ad'])}</span></summary><div class="dil-liste">{secenek}</div></details>
    {indir(t, False)}
  </div>
</header>"""
        altb = f"""<footer class="alt kabuk-{d}">
  <div class="alt-ic">
    <a class="marka" href="{y['ana']}">{LOGO}<span>Vizus</span></a>
    <p class="alt-bag">{alt}</p>
    <p>{e(t['alt_not'])}</p>
    <p>{e(t['satici'])} · <a href="mailto:{E_POSTA}">{E_POSTA}</a> · <a href="https://www.cagataygulumser.com">{e(t['site'])}</a></p>
    <p class="kucuk-yazi">© {datetime.date.today().year} Çağatay Gülümser. Apple, App Store, iPhone {'ve' if d=='tr' else 'and'} iPad, Apple Inc. {'şirketinin ticari markalarıdır.' if d=='tr' else 'trademarks.'}</p>
  </div>
</footer>"""
        return ust, altb
    tr, en = T['tr'], T['en']
    ust_tr, alt_tr = kabuk(tr, en); ust_en, alt_en = kabuk(en, tr)
    css = open(os.path.join(CIKTI, 'site.css'), encoding='utf-8').read()
    css += """
/* Blogger: iki dilin kabuğu temada birlikte durur; sayfanın diline göre biri gösterilir. */
.kabuk-en{display:none}
html.en .kabuk-tr{display:none}
html.en header.kabuk-en{display:flex}
html.en footer.kabuk-en{display:block}
.ust nav a.secili{background:var(--mavi-zemin);color:var(--mavi)}
/* Dil menüsü */
.dil-sec{position:relative}
.dil-sec>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:6px;font-weight:600;font-size:14px;color:var(--soluk);padding:8px 6px;border-radius:10px}
.dil-sec>summary::-webkit-details-marker{display:none}
.dil-sec>summary:hover,.dil-sec[open]>summary{color:var(--mavi)}
.dil-sec>summary .mi{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7}
.dil-liste{position:absolute;inset-inline-end:0;top:calc(100% + 6px);z-index:60;display:grid;min-width:180px;padding:6px;background:var(--kart);border:1px solid var(--cizgi);border-radius:14px;box-shadow:0 12px 32px rgba(15,27,61,.14)}
.dil-liste .dil{display:flex;align-items:center;gap:10px;padding:9px 12px;border-radius:9px;color:var(--murekkep);font-weight:500}
.bayrak{width:20px;height:15px;border-radius:3px;object-fit:cover;box-shadow:0 0 0 1px rgba(15,27,61,.12);flex:none}
.dil-sec>summary .bayrak{display:none}
.dil-sec.hazir>summary .mi{display:none}
.dil-sec.hazir>summary .bayrak{display:block}
.dil-liste .dil:hover{background:var(--mavi-zemin);color:var(--mavi)}
.dil-liste .dil.su{color:var(--mavi);font-weight:700}
@media (max-width:560px){.dil-sec .dil-ad{display:none}}
html[dir=rtl] .sayfa-govde{direction:rtl}
#main{padding:0;max-width:none}
#main>.widget{margin:0}
"""
    js = """(function(){
  var vitrin=@@VITRIN@@;
  var sakla=function(d){try{localStorage.setItem('vizus-dil',d)}catch(e){}};
  var oku=function(){try{return localStorage.getItem('vizus-dil')}catch(e){return null}};
  var yol=location.pathname;
  document.querySelectorAll('.ust nav a').forEach(function(a){if(a.getAttribute('data-yol')===yol)a.classList.add('secili')});
  var dl=document.documentElement.lang;
  document.querySelectorAll('.dil-sec').forEach(function(s){var c=s.querySelector('.dil[data-dil="'+dl+'"]');if(c){c.classList.add('su');s.querySelector('.dil-ad').textContent=c.textContent;var b=c.querySelector('.bayrak'),o=s.querySelector('summary .bayrak');if(b&&o){o.src=b.src;s.classList.add('hazir')}}});
  document.addEventListener('click',function(ev){document.querySelectorAll('.dil-sec[open]').forEach(function(s){if(!s.contains(ev.target))s.removeAttribute('open')})});
  var ds=@@DESTEK@@,dsy=function(l){return '/p/'+(ds[l]||(l==='az'?ds.tr:ds.en))+'.html'};
  var destekte=Object.keys(ds).some(function(l){return yol==='/p/'+ds[l]+'.html'});
  if(ds[dl])document.querySelectorAll('a[href="/p/destek.html"],a[href="/p/support.html"]').forEach(function(a){if(!a.classList.contains('dil'))a.setAttribute('href',dsy(dl))});
  var yz=function(l,t){return l==='tr'?(t==='g'?'/p/gizlilik.html':'/p/kosullar.html'):(l==='en'?(t==='g'?'/p/privacy.html':'/p/terms.html'):'/p/'+(t==='g'?'privacy-':'terms-')+l+'.html')};
  var ym=yol.match(/^\\/p\\/(gizlilik|kosullar|privacy|terms)(-[a-z]+)?\\.html$/),yt=ym&&(/gizlilik|privacy/.test(ym[1])?'g':'s');
  if(dl!=='tr'&&dl!=='en'){document.querySelectorAll('a[href="/p/privacy.html"],a[href="/p/gizlilik.html"]').forEach(function(a){if(!a.classList.contains('dil'))a.setAttribute('href',yz(dl,'g'))});document.querySelectorAll('a[href="/p/terms.html"],a[href="/p/kosullar.html"]').forEach(function(a){if(!a.classList.contains('dil'))a.setAttribute('href',yz(dl,'s'))})}
  document.querySelectorAll('a.dil').forEach(function(a){
    try{var es=JSON.parse(a.getAttribute('data-es'));if(es[yol])a.setAttribute('href',es[yol])}catch(e){}
    if(destekte)a.setAttribute('href',dsy(a.getAttribute('data-dil')));
    if(yt)a.setAttribute('href',yz(a.getAttribute('data-dil'),yt));
    a.addEventListener('click',function(){sakla(a.getAttribute('data-dil'))});
  });
  var bagla=function(){
    vitrin();
    // Rozet görseli yüklenemezse yerine yazılı düğme gösterilir.
    document.querySelectorAll('.as-rozet img').forEach(function(i){var y=function(){var a=i.parentNode;if(!a||/yedek/.test(a.className))return;a.className+=' yedek';a.textContent=i.alt};if(i.complete&&!i.naturalWidth)y();else i.addEventListener('error',y)});
    document.querySelectorAll('.kim-s, .icindekiler, .sss').forEach(function(kap){
      var d=kap.querySelectorAll('details');
      d.forEach(function(x){x.addEventListener('toggle',function(){if(x.open)d.forEach(function(y){if(y!==x)y.open=false})})});
    });
    var h=document.querySelector('main h1');
    if(h&&yol!=='/'&&!document.querySelector('.vitrin'))document.title=h.textContent.replace(/\\s+/g,' ').trim()+' \\u00b7 Vizus';
  };
  // Sayfa gövdesi temadan gelmediyse Blogger beslemesinden alınır.
  if(/^\\/p\\//.test(yol)&&!document.querySelector('.sayfa-govde')){
    fetch('/feeds/pages/default?alt=json&max-results=150').then(function(r){return r.json()}).then(function(j){
      var g=(j.feed.entry||[]).filter(function(x){return x.link.some(function(l){return l.rel==='alternate'&&l.href.split('?')[0].slice(-yol.length)===yol})})[0];
      if(g){var k=document.createElement('div');k.className='sayfa-govde';k.innerHTML=g.content.$t;document.getElementById('main').appendChild(k);k.querySelectorAll('script').forEach(function(s){var n=document.createElement('script');for(var i=0;i<s.attributes.length;i++)n.setAttribute(s.attributes[i].name,s.attributes[i].value);n.text=s.textContent;s.parentNode.replaceChild(n,s)})}
      bagla();
    }).catch(bagla);
  }else{bagla()}
})();"""
    js = js.replace('@@VITRIN@@', VITRIN_JS).replace('@@DESTEK@@', json.dumps(DESTEK))
    bas_js = "(function(){var dy=%s,en=%s,yeni=%s;var m=location.pathname.match(/^\\/p\\/([a-z-]+)\\.html$/);var d=document.documentElement;var k=m&&(dy[m[1]]||m[1]);if(m&&en.indexOf(m[1])>-1){d.className+=' en';d.lang='en'}else if(m&&yeni.indexOf(k)>-1){d.className+=(k==='az'?'':' en');d.lang=k;if(k==='ar')d.dir='rtl'}else{d.lang='tr';if(location.pathname==='/'){var s=null;try{s=localStorage.getItem('vizus-dil')}catch(e){}var b=(navigator.language||'tr').toLowerCase().slice(0,2);if(!s&&b!=='tr')s=yeni.indexOf(b)>-1?b:'en';if(s&&s!=='tr')location.replace('/p/'+s+'.html')}}})();" % (json.dumps(dict(DESTEK_DIL, **YASAL_DIL)), json.dumps(EN_ADRES), json.dumps(list(DILLER)))
    tema = f"""<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE html>
<html b:css='false' b:js='false' b:defaultwidgetversion='2' b:layoutsVersion='3' b:responsive='true' b:templateVersion='1.3.0' xmlns='http://www.w3.org/1999/xhtml' xmlns:b='http://www.google.com/2005/gml/b' xmlns:data='http://www.google.com/2005/gml/data' xmlns:expr='http://www.google.com/2005/gml/expr'>
<head>
<meta charset='utf-8'/>
<meta content='width=device-width, initial-scale=1' name='viewport'/>
<b:if cond='data:view.isHomepage'>
<title>{e(tr['baslik'])}</title>
<meta content='{e(tr['baslik'])}' property='og:title'/>
<meta content='{e(tr['ozet'])}' name='description'/>
<b:else/>
@@BASLIKLAR@@
</b:if>
<link expr:href='data:view.url.canonical' rel='canonical'/>
<meta content='website' property='og:type'/>
<meta content='{VARLIK}img/paylasim-tr.jpg' property='og:image'/>
<meta content='summary_large_image' name='twitter:card'/>
<meta content='app-id=6839302205' name='apple-itunes-app'/>
<meta content='#0A5FD1' name='theme-color'/>
<link href='{VARLIK}ikon.svg' rel='icon' type='image/svg+xml'/>
<link href='{VARLIK}ikon-180.png' rel='apple-touch-icon'/>
<link href='https://fonts.googleapis.com' rel='preconnect'/>
<link crossorigin='anonymous' href='https://fonts.gstatic.com' rel='preconnect'/>
<link href='https://fonts.googleapis.com/css2?family=Exo+2:wght@500;600;700&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&amp;display=swap' rel='stylesheet'/>
<script>//<![CDATA[
{bas_js}
//]]></script>
<b:skin><![CDATA[
{css}
]]></b:skin>
</head>
<body>
{xhtml(ust_tr)}
{xhtml(ust_en)}
<main id='icerik'>
<b:if cond='data:view.isHomepage'>
{xhtml(ana(tr))}
</b:if>
<b:section class='main' id='main' showaddelement='false'>
<b:widget id='Blog1' locked='true' title='Blog Posts' type='Blog' version='2' visible='true'>
<b:includable id='main'>
<b:if cond='data:view.isSingleItem'><b:loop values='data:posts' var='post'><div class='sayfa-govde'><data:post.body/></div></b:loop></b:if>
</b:includable>
</b:widget>
</b:section>
<b:if cond='data:view.isError'><article class='metin'><h1>{e(tr['yok_b'])} / {e(en['yok_b'])}</h1><p class='giris'>{e(tr['yok'])} {e(en['yok'])}</p><p><a class='ok' href='/'>{e(tr['yok_git'])}</a></p></article></b:if>
</main>
{xhtml(alt_tr)}
{xhtml(alt_en)}
<script>//<![CDATA[
{js}
//]]></script>
</body>
</html>
"""
    open(os.path.join(cik, 'tema.xml'), 'w', encoding='utf-8').write(tema)
    sayfalar = {
     'kitap': (tr['k']['h1'], kitap(tr)), 'yenilikler': (tr['y']['baslik'], yenilik(tr)), 'destek': (tr['d']['baslik'], destek(tr)),
     'gizlilik': (tr['g']['baslik'], yasal_sayfa(tr, 'g', GIZ, [tr['ek_giz']] + tr['ek_giz_and'])), 'kosullar': (tr['s']['baslik'], yasal_sayfa(tr, 's', SART, [tr['ek_sart']] + tr['ek_sart_and'])),
     'en': ('Vizus: Optician & Eye Doctor Tools', ana(en)), 'book': (en['k']['h1'], kitap(en)), 'whats-new': (en['y']['baslik'], yenilik(en)), 'support': (en['d']['baslik'], destek(en)),
     'privacy': (en['g']['baslik'], yasal_sayfa(en, 'g', GIZ, [en['ek_giz']] + en['ek_giz_and'])), 'terms': (en['s']['baslik'], yasal_sayfa(en, 's', SART, [en['ek_sart']] + en['ek_sart_and'])),
    }
    for d in DILLER: sayfalar[d] = (T[d]['baslik'], ana(T[d]))
    # destek ve support sayfaları Blogger'da elle yazılmış destek merkezidir (öbür dillerdeki soporte, hilfe… ile aynı yapı); üretici bunları yazmaz.
    # Yasal sayfalar 15 Aralık'tan beri kaynak/yasal/'dan gelir (yayındaki onaylı metin).
    for adres in ('gizlilik', 'kosullar', 'privacy', 'terms'):
        yp = os.path.join(KOK, 'kaynak', 'yasal', adres + '.html')
        if os.path.exists(yp):
            ham = open(yp, encoding='utf-8').read()
            yeni = yasal_akordeon(adres, ham)
            assert yasal_metin(yeni) == yasal_metin(ham), adres + ': yasal metin değişti'
            sayfalar[adres] = (sayfalar[adres][0], yeni)
    sayfalar.update(yasal_dil_sayfalari())
    zincir = ''
    for i, (adres, (baslik, govde)) in enumerate(sayfalar.items()):
        tam = baslik if 'Vizus' in baslik else baslik + ' | Vizus'
        zincir += "<b:%s cond='data:view.title == &quot;%s&quot;'%s><title>%s</title><meta content='%s' property='og:title'/>" % ('if' if i == 0 else 'elseif', adres, '>' if i == 0 else '/', e(tam), e(tam))
        zincir = zincir.replace("'>>", "'>")
    zincir += "<b:else/><title><data:view.title.escaped/></title></b:if>"
    tema = tema.replace('@@BASLIKLAR@@', zincir)
    open(os.path.join(cik, 'tema.xml'), 'w', encoding='utf-8').write(tema)
    liste = []
    for adres, (baslik, govde) in sayfalar.items():
        if adres in ('destek', 'support'): continue
        ham = os.path.exists(os.path.join(KOK, 'kaynak', 'yasal', adres + '.html'))
        open(os.path.join(cik, 'sayfalar', adres + '.html'), 'w', encoding='utf-8').write(govde if ham else xhtml(govde))
        liste.append({'adres': adres, 'baslik': baslik})
    json.dump(liste, open(os.path.join(cik, 'sayfalar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ELMA = eski_elma
    for d in T: T[d]['yol'] = eski_yol[d]
    # tema geçerli XML mi?
    import xml.dom.minidom
    xml.dom.minidom.parseString(tema.replace('<!DOCTYPE html>', '').encode('utf-8'))
    print('blogger: tema', len(tema) // 1024, 'KB ·', len(sayfalar), 'sayfa')

blogger()
