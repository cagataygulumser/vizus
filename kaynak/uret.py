#!/usr/bin/env python3
"""vizus.cagataygulumser.com statik site üreticisi.
Çalıştır: python3 kaynak/uret.py  → cikti/ klasörünü yazar.
İçerik uygulamanın kaynak dosyalarından (Katalog, çeviri dosyası, yasal metinler) okunur."""
import json, re, os, html, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.path.join(KOK, 'cikti')
UYG = os.environ.get('VIZUS_KAYNAK', '/home/claude/Vizus/Vizus')
ALAN = 'https://vizus.cagataygulumser.com'
# Kitap satışa açılınca True yapın; sayfalardaki "yakında" notları kalkar.
KITAP_YAYINDA = False
E_POSTA = 'iletisim@cagataygulumser.com'
MAGAZA = {'tr': 'https://apps.apple.com/tr/app/id6839302205', 'en': 'https://apps.apple.com/app/id6839302205'}

X = json.load(open(os.path.join(UYG, 'Localizable.xcstrings'), encoding='utf-8'))['strings']
def EN(k):
    return X.get(k, {}).get('localizations', {}).get('en', {}).get('stringUnit', {}).get('value') or k
e = html.escape

# ---------- uygulamadan veri ----------
kat = open(os.path.join(UYG, 'Model/Katalog.swift'), encoding='utf-8').read()
ARAC = re.findall(r'Arac\(id: "([^"]+)", ad: "([^"]+)", kisa: "([^"]+)", kitle: \.(\w+), grup: "([^"]+)"', kat)
YALNIZ_TR = set(re.findall(r'"([^"]+)"', re.search(r'yalnizTR: Set<String> = \[([^\]]+)\]', kat).group(1)))
PRO_ARAC = {'studyo', 'simulator', 'iol', 'cizim', 'kamera'}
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
]
prof = open(os.path.join(UYG, 'Arayuz/ProfilGorunumu.swift'), encoding='utf-8').read()
def yasal(tur):
    blok = prof[prof.index('case .%s:' % tur):]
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
  indir='App Store\'dan indir', indir_k='İndir', ucretsiz='Ücretsiz indirilir · iPhone ve iPad',
  baslik='Vizus: Optisyen ve Göz Hekimi Araçları',
  ozet='Optisyenler ve göz hekimleri için 68 araç tek uygulamada: cam gösterimi, ölçüm, hesap, testler, klinik araçlar ve Optisyenlik 101 kitabı.',
  h1=['Mağazada', 've klinikte', 'gereken her araç', 'tek uygulamada.'],
  h_alt='Vizus; cam gösterimi, ölçüm, hesap, test ve hasta anlatımı araçlarını optisyenler ve göz hekimleri için bir araya getirir. Hesap açmadan, internetsiz çalışır.',
  sayi=[('68', 'araç'), ('2', 'dil: Türkçe ve İngilizce'), ('0', 'toplanan kişisel veri')],
  kim_b='Kimin için?', kim=[('o', 'Optisyenler', 'Müşteriye göstererek anlatın, ölçün, hesaplayın.'), ('h', 'Göz hekimleri', 'Muayene, hasta anlatımı ve kayıt için klinik araçlar.'), ('i', 'İkisi için', 'Eğitim, mevzuat ve rehber.')],
  arac_say='{} araç', pro_rozet='PRO',
  ekran_b='Uygulamadan', ekran=[('ana', 'Ana ekran: araçlar kategorilere ayrılmış'), ('studyo-0', 'Cam Gösterim Stüdyosu'), ('simulator-0', 'Gözlük Camı Simülatörü'), ('esel-0', 'Görme Eşeli'), ('iol-0', 'IOL Simülatörü'), ('kitap-9', 'Optisyenlik 101'), ('kitapoku-9', 'Kitaptan bir sayfa')],
  pro_b='Vizus PRO', pro_alt='Araçların çoğu ücretsizdir. Seçkin araçlar PRO olmadan günde üç kez denenebilir; PRO bunları sınırsız açar.',
  pro_m=['Cam Gösterim Stüdyosu, Gözlük Camı Simülatörü, IOL Simülatörü, Kornea ve Retina Çizimi ve Biyomikroskop Kamera: sınırsız kullanım', 'Görme eşelini telefondan yöneten uzaktan kumanda', 'Araç ekranlarında kendi işletme logonuz ve adınız', 'Sonuçları kaydetme ve yazdırma'],
  pro_f='Yıllık abonelik · Türkiye ₺449 · ABD $19,99', pro_n='Ödeme Apple üzerinden alınır; aboneliği Apple hesabınızdan yönetir ve iptal edersiniz. Diğer ülkelerde fiyat App Store\'da yerel para biriminde gösterilir.',
  kitap_b='Optisyenlik 101', kitap_alt='Optisyenler ve öğrenciler için saha rehberi artık uygulamanın içinde.', kitap_git='Kitabı incele',
  giz_b='Verileriniz sizde kalır', giz_alt='Vizus hesap açmanızı istemez, reklam ve izleme aracı içermez. Girdiğiniz değerler, kayıtlarınız ve kamera görüntüsü yalnızca cihazınızda işlenir.', giz_git='Gizlilik politikası',
  alt=dict(giz='Gizlilik', sart='Kullanım koşulları', destek='Destek', yeni='Yenilikler', kitap='Optisyenlik 101'),
  alt_not='Vizus tıbbi cihaz değildir; tanı koymaz, tedavi ya da reçete önermez.', satici='Satıcı: Seviye Gülümser', site='Optisyen Çağatay Gülümser',
  yakinda='1.1 sürümüyle geliyor',
  k=dict(
   baslik='Optisyenlik 101: Optisyenler ve öğrenciler için saha rehberi', ozet='18 bölümlük optisyenlik saha rehberi Vizus uygulamasında: reçete okuma, ölçüm, camlar, çerçeveler, atölye ve şikâyet çözümü. İlk bölüm ücretsiz.',
   ust='KİTAP', h1='Optisyenlik 101', alt='Optisyenler ve öğrenciler için saha rehberi. Yaklaşık on yıllık mağaza tecrübesinden süzülen 18 bölüm; Vizus\'un içinde, araçlarla birlikte.', yazar='Çağatay Gülümser',
   ne_b='İçinde ne var?', ne=[('18 bölüm, 6 ek', 'Meslekten reçeteye, camdan atölyeye, şikâyet çözümünden mağaza işleyişine sahada gereken her konu.'), ('Sorular ve cevapları', 'Her bölümün sonunda özet ve kendinizi sınayacağınız sorular; cevap bir dokunuşla açılır.'), ('İşaretlenebilir kontrol listeleri', 'Teslim, ölçüm ve sipariş listelerini iş başında tek tek işaretleyin.'), ('Araçlarla birlikte çalışır', 'Okuduğunuz konunun Vizus aracı bölümün başında; tek dokunuşla açılır.'), ('Yazdırılabilir formlar', 'Teslim kontrol listesi ve şikâyet kayıt formu paylaşılabilir, yazdırılabilir.'), ('İnternetsiz okunur', 'Kitabın tamamı uygulamanın içindedir; arama, yer imi ve kaldığın yerden devam.')],
   icin_b='İçindekiler', kisim=[('I', 'Mesleğe giriş', ['Okuldan mağazaya: hoş geldiniz', 'Optisyenin yasal çerçevesi ve etik']), ('II', 'Göz ve görme', ['Gözün yapısı ve görme nasıl oluşur', 'Kırma kusurları', 'Optisyenin tanıması gereken göz hastalıkları ve kırmızı bayraklar', 'Çocuklar, yaşlılar ve özel durumlar']), ('III', 'Reçete ve ölçüm', ['Reçete okuma ve yorumlama', 'Ölçüm: PD, montaj yüksekliği ve çerçeve açıları']), ('IV', 'Camlar, çerçeveler, kontak lens', ['Gözlük camları', 'Multifokal ve progresif camlar', 'Çerçeveler ve çerçeve seçimi', 'Kontak lens temelleri']), ('V', 'Atölye', ['Atölye: aletler, fokometre ve cam işleme', 'Çerçeve ayarı ve tamir']), ('VI', 'Şikâyet çözümü', ['"Yeni gözlüğümle göremiyorum": sistematik sorun giderme']), ('VII', 'Mağaza, iletişim, kariyer', ['Müşteri iletişimi ve dürüst danışmanlık', 'Mağaza işleyişi', 'Kariyer ve sürekli öğrenme'])],
   ucret_b='Ne ücretsiz, ne ücretli?', ucret=[('Ücretsiz', 'İçindekiler, 1. bölümün tamamı ve her bölümün ilk başlığı.'), ('Kitabın tamamı', 'Tek seferlik satın alma; abonelik değildir. Türkiye ₺399,99 · ABD $24,99.'), ('Vizus PRO aboneleri', 'Aynı kitap indirimli: Türkiye ₺249,99 · ABD $14,99.'), ('İki dil', 'Tek satın alma Türkçe ve İngilizce sürümü birlikte açar; aynı Apple hesabındaki bütün cihazlarınızda geçerlidir.')],
   uyari='Kitaptaki mevzuat bilgileri yazım tarihindeki duruma göredir; uygulamada her zaman güncel metni esas alın. Göz sağlığı bölümleri bir optisyenin gözüyle yazılmıştır; hiçbir cümlesi tanı ya da tedavi amacı taşımaz.'),
  d=dict(baslik='Destek', ozet='Vizus için yardım, sık sorulan sorular ve iletişim.', h1='Destek', alt='Bir sorun mu var, bir araç mı eksik? Yazın, yanıtlayalım.', yaz='E-posta gönder',
   sss=[('Vizus ücretli mi?', 'İndirmesi ücretsizdir ve araçların çoğu ücretsiz çalışır. Seçkin araçlar PRO olmadan günde üç kez denenebilir.'), ('PRO aboneliğimi nasıl iptal ederim?', 'iPhone ya da iPad\'de Ayarlar > adınız > Abonelikler bölümünden. Abonelik, dönem bitmeden en az 24 saat önce iptal edilmezse yenilenir.'), ('Satın aldığım PRO ya da kitap yeni cihazımda görünmüyor.', 'Aynı Apple hesabıyla giriş yapıp satın alma ekranındaki "Satın almayı geri yükle" düğmesine dokunun.'), ('İade alabilir miyim?', 'Ödemeler Apple tarafından işlenir; iade talebini reportaproblem.apple.com adresinden Apple\'a yaparsınız.'), ('Verilerim bir yere gönderiliyor mu?', 'Hayır. Hesap yoktur; girdiğiniz değerler, kayıtlar ve kamera görüntüsü yalnızca cihazınızda kalır.'), ('Android sürümü var mı?', 'Şimdilik yalnızca iPhone ve iPad için.'), ('Bir hata buldum ya da bir araç önermek istiyorum.', 'Uygulamada Ayarlar > Geri bildirim bölümünden ya da e-postayla iletebilirsiniz.')]),
  y=dict(baslik='Yenilikler', ozet='Vizus sürüm notları.', h1='Yenilikler', s11='Sürüm 1.1', s11_d='App Store incelemesinde', s11_m=['Optisyenlik 101 kitabı: 18 bölüm ve ekler; içindekiler, 1. bölüm ve her bölümün ilk başlığı ücretsiz', 'Bölüm sonu soruları, işaretlenebilir kontrol listeleri, arama ve yer imleri', 'Kitap Türkçe ve İngilizce; tek satın alma ikisini de açar', 'Çeşitli iyileştirmeler ve hata düzeltmeleri'], s10='Sürüm 1.0', s10_d='8 Aralık 2026'),
  g=dict(baslik='Gizlilik politikası', ozet='Vizus hesap istemez ve kişisel veri toplamaz.', h1='Gizlilik politikası'),
  s=dict(baslik='Kullanım koşulları', ozet='Vizus kullanım koşulları.', h1='Kullanım koşulları'),
  guncel='Son güncelleme: 9 Aralık 2026',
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
  ozet='58 tools for opticians and eye doctors in one app: lens demos, measurement, calculators, tests, clinical tools and the Opticianry 101 book.',
  h1=['Every tool', 'the shop and', 'the clinic need,', 'in one app.'],
  h_alt='Vizus brings lens demos, measurement, calculators, tests and patient-education tools together for opticians and eye doctors. No account, works offline.',
  sayi=[('58', 'tools'), ('2', 'languages: English and Turkish'), ('0', 'personal data collected')],
  kim_b='Who is it for?', kim=[('o', 'Opticians', 'Show the customer, measure and calculate.'), ('h', 'Eye doctors', 'Clinical tools for examination, patient education and records.'), ('i', 'For both', 'Learning and reference.')],
  arac_say='{} tools', pro_rozet='PRO',
  ekran_b='Inside the app', ekran=[('ana', 'Home: tools grouped by category'), ('studyo-0', 'Lens Demo Studio'), ('simulator-0', 'Spectacle Lens Simulator'), ('esel-0', 'Visual acuity chart'), ('iol-0', 'IOL Simulator'), ('kitap-9', 'Opticianry 101'), ('kitapoku-9', 'A page from the book')],
  pro_b='Vizus PRO', pro_alt='Most tools are free. The premium tools can be tried three times a day without PRO; PRO unlocks them without limits.',
  pro_m=['Lens Demo Studio, Spectacle Lens Simulator, IOL Simulator, Cornea and Retina Drawing and Slit-Lamp Camera: unlimited use', 'A remote control that runs the acuity chart from your phone', 'Your own practice logo and name on the tool screens', 'Saving and printing results'],
  pro_f='Yearly subscription · US $19.99 · Türkiye ₺449', pro_n='Payment is handled by Apple; you manage and cancel the subscription from your Apple account. In other countries the App Store shows the price in local currency.',
  kitap_b='Opticianry 101', kitap_alt='A field guide for opticians and students, now inside the app.', kitap_git='See the book',
  giz_b='Your data stays with you', giz_alt='Vizus needs no account and contains no ads or trackers. The values you enter, your saved results and the camera image are processed only on your device.', giz_git='Privacy policy',
  alt=dict(giz='Privacy', sart='Terms of use', destek='Support', yeni="What's new", kitap='Opticianry 101'),
  alt_not='Vizus is not a medical device; it does not diagnose or recommend treatment or prescriptions.', satici='Seller: Seviye Gülümser', site='Optisyen Çağatay Gülümser',
  yakinda='Coming with version 1.1',
  k=dict(
   baslik='Opticianry 101: a field guide for opticians and students', ozet='An 18-chapter opticianry field guide inside the Vizus app: reading prescriptions, measurement, lenses, frames, the workshop and troubleshooting. Chapter 1 is free.',
   ust='BOOK', h1='Opticianry 101', alt='A field guide for opticians and students. Eighteen chapters distilled from about ten years on the shop floor; inside Vizus, alongside the tools.', yazar='Çağatay Gülümser',
   ne_b="What's inside?", ne=[('18 chapters, 6 appendices', 'Everything you need on the shop floor: from prescriptions to lenses, the workshop, troubleshooting complaints and running the practice.'), ('Questions and answers', 'A summary and self-test questions at the end of every chapter; one tap reveals the answer.'), ('Tick-off checklists', 'Tick off the dispensing, measurement and ordering checklists as you work.'), ('Works with the tools', 'The Vizus tool for the topic you are reading sits at the top of the chapter; one tap opens it.'), ('Printable forms', 'The dispensing checklist and the complaint record form can be shared or printed.'), ('Reads offline', 'The whole book is inside the app, with search, bookmarks and continue reading.')],
   icin_b='Contents', kisim=[('I', 'Entering the profession', ['From school to the shop: welcome', "The optician's legal framework and ethics"]), ('II', 'The eye and vision', ['The structure of the eye and how vision forms', 'Refractive errors', 'Eye diseases the optician should recognize, and red flags', 'Children, older people and special situations']), ('III', 'Prescription and measurement', ['Reading and interpreting the prescription', 'Measurement: PD, fitting height and frame angles']), ('IV', 'Lenses, frames, contact lenses', ['Spectacle lenses', 'Multifocal and progressive lenses', 'Frames and frame selection', 'Contact lens basics']), ('V', 'The workshop', ['The workshop: tools, the lensmeter and lens processing', 'Frame adjustment and repair']), ('VI', 'Solving complaints', ['"I can\'t see with my new glasses": systematic troubleshooting']), ('VII', 'Shop, communication, career', ['Customer communication and honest advice', 'Running the shop', 'Career and lifelong learning'])],
   ucret_b="What's free, what's paid?", ucret=[('Free', 'The table of contents, all of Chapter 1 and the first section of every chapter.'), ('The full book', 'A one-time purchase, not a subscription. US $24.99 · Türkiye ₺399.99.'), ('Vizus PRO subscribers', 'The same book at a lower price: US $14.99 · Türkiye ₺249.99.'), ('Two languages', 'One purchase unlocks both the English and the Turkish edition, on all devices signed in with the same Apple account.')],
   uyari='The regulatory chapter describes the framework in Türkiye as an example and reflects the situation at the time of writing. The eye health chapters are written from an optician\'s point of view; not one sentence in them is meant for diagnosis or treatment.'),
  d=dict(baslik='Support', ozet='Help, frequently asked questions and contact for Vizus.', h1='Support', alt='Something not working, or a tool you miss? Write to us.', yaz='Send an email',
   sss=[('Is Vizus paid?', 'It is free to download and most tools are free. The premium tools can be tried three times a day without PRO.'), ('How do I cancel my PRO subscription?', 'On your iPhone or iPad: Settings > your name > Subscriptions. The subscription renews unless cancelled at least 24 hours before the period ends.'), ('My PRO or book purchase does not show on my new device.', 'Sign in with the same Apple account and tap "Restore purchase" on the purchase screen.'), ('Can I get a refund?', 'Payments are handled by Apple; request a refund from Apple at reportaproblem.apple.com.'), ('Is my data sent anywhere?', 'No. There is no account; the values you enter, saved results and the camera image stay on your device.'), ('Is there an Android version?', 'For now Vizus is available for iPhone and iPad only.'), ('I found a bug or want to suggest a tool.', 'Use Settings > Feedback in the app, or send an email.')]),
  y=dict(baslik="What's new", ozet='Vizus release notes.', h1="What's new", s11='Version 1.1', s11_d='In App Store review', s11_m=['The Opticianry 101 book: 18 chapters and appendices; the contents, Chapter 1 and the first section of every chapter are free', 'End-of-chapter questions, tick-off checklists, search and bookmarks', 'The book is in English and Turkish; one purchase unlocks both', 'Various improvements and bug fixes'], s10='Version 1.0', s10_d='8 December 2026'),
  g=dict(baslik='Privacy policy', ozet='Vizus needs no account and collects no personal data.', h1='Privacy policy'),
  s=dict(baslik='Terms of use', ozet='Vizus terms of use.', h1='Terms of use'),
  guncel='Last updated: 9 December 2026',
  ek_giz=('The Opticianry 101 book', 'The book purchase is also handled by Apple; your payment details never reach us. Your reading progress and bookmarks are kept only on your device.'),
  ek_sart=('The Opticianry 101 book', 'The full book is unlocked with a one-time, non-renewing in-app purchase and can be restored on devices signed in with the same Apple account. Vizus PRO subscribers are offered a lower price; the discounted and the regular product unlock the same content. Refund requests are made to Apple. The book is for personal use and may not be copied or distributed.'),
  yok_b='Page not found', yok='The page you are looking for is not here.', yok_git='Back to home',
 ),
}

LOGO = '<svg viewBox="0 0 120 120" aria-hidden="true"><g transform="translate(60 61) scale(.98) translate(-60 -59)"><g fill="currentColor"><rect x="14" y="22" width="28" height="14" rx="3"/><rect x="78" y="22" width="28" height="14" rx="3"/><rect x="25" y="42" width="23" height="12" rx="3"/><rect x="72" y="42" width="23" height="12" rx="3"/><rect x="35" y="60" width="18" height="10" rx="2.5"/><rect x="67" y="60" width="18" height="10" rx="2.5"/><rect x="43.5" y="76" width="13" height="8" rx="2"/><rect x="63.5" y="76" width="13" height="8" rx="2"/></g><circle cx="60" cy="96" r="5.5" fill="#ffd400"/></g></svg>'
ELMA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M12 4v11m0 0l-4.500-4.500M12 15l4.500-4.500M5 20h14"/></svg>'

def sayfa(t, anahtar, baslik, ozet, govde, yol, es_yol, sinif=''):
    """Ortak kabuk. es_yol: diğer dildeki karşılık."""
    y = t['yol']
    menu = ''.join('<a href="%s"%s>%s</a>' % (y[k], ' aria-current="page"' if k == anahtar else '', e(ad)) for k, ad in t['menu'])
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
<meta name="theme-color" content="#0b2a5c">
<link rel="icon" href="/ikon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/ikon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
</head>
<body class="{sinif}">
<a class="atla" href="#icerik">{'İçeriğe geç' if t['dil']=='tr' else 'Skip to content'}</a>
<header class="ust">
  <a class="marka" href="{y['ana']}" aria-label="Vizus">{LOGO}<span>Vizus</span></a>
  <nav aria-label="{'Ana menü' if t['dil']=='tr' else 'Main'}">{menu}</nav>
  <div class="ust-sag">
    <a class="dil" href="{es_yol}" lang="{'en' if t['dil']=='tr' else 'tr'}" data-dil="{'en' if t['dil']=='tr' else 'tr'}">{t['diger_ad']}</a>
    <a class="dugme kucuk" href="{MAGAZA[t['dil']]}">{ELMA}{e(t['indir_k'])}</a>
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

def indir(t, buyuk=True):
    return f'<a class="dugme{" buyuk" if buyuk else ""}" href="{MAGAZA[t["dil"]]}">{ELMA}<span>{e(t["indir"])}</span></a>'

def ana(t):
    d = t['dil']
    araclar = [a for a in ARAC if d == 'tr' or a[0] not in YALNIZ_TR]
    ad = (lambda a: a[1]) if d == 'tr' else (lambda a: EN(a[1]))
    kisa = (lambda a: a[2]) if d == 'tr' else (lambda a: EN(a[2]))
    kim = ''
    for kod, kb, ka in t['kim']:
        gr = ''
        for gid, gtr, gen, kitle in GRUP:
            if kitle != kod: continue
            liste = [a for a in araclar if a[4] == gid]
            if not liste: continue
            ogeler = ''.join('<li><b>%s</b>%s<span>%s</span></li>' % (e(ad(a)), ' <i class="pro">PRO</i>' if a[0] in PRO_ARAC else '', e(kisa(a))) for a in liste)
            gr += f'<details><summary><span>{e(gtr if d=="tr" else gen)}</span><small>{t["arac_say"].format(len(liste))}</small></summary><ul class="arac">{ogeler}</ul></details>'
        kim += f'<section class="kim-s"><h3>{e(kb)}</h3><p>{e(ka)}</p>{gr}</section>'
    ekran = ''.join(f'<figure><img src="/img/{d}-{k}.jpg" alt="{e(a)}" width="660" height="1434" loading="lazy"><figcaption>{e(a)}</figcaption></figure>' for k, a in t['ekran'])
    sayi = ''.join(f'<div><b>{s}</b><span>{e(a)}</span></div>' for s, a in t['sayi'])
    satir = ''.join(f'<span class="s{i}">{e(s)}</span>' for i, s in enumerate(t['h1']))
    rozet = '' if KITAP_YAYINDA else f'<span class="rozet">{e(t["yakinda"])}</span>'
    g = f'''<section class="kahraman">
  <div class="kahraman-yazi">
    <h1 class="esel">{satir}</h1>
    <p class="giris">{e(t['h_alt'])}</p>
    {indir(t)}
    <p class="not">{e(t['ucretsiz'])}</p>
  </div>
  <div class="kahraman-gorsel"><img src="/img/{d}-ana.jpg" alt="{e(t['ekran'][0][1])}" width="660" height="1434"></div>
</section>
<section class="sayilar" aria-label="{e(t['baslik'])}">{sayi}</section>
<section class="kim"><h2>{e(t['kim_b'])}</h2><div class="kim-iz">{kim}</div></section>
<section class="ekranlar"><h2>{e(t['ekran_b'])}</h2><div class="serit" tabindex="0">{ekran}</div></section>
<section class="pro-b">
  <div>
    <h2>{e(t['pro_b'])}</h2>
    <p class="giris">{e(t['pro_alt'])}</p>
    <ul class="tik">{''.join('<li>%s</li>' % e(m) for m in t['pro_m'])}</ul>
    <p class="fiyat">{e(t['pro_f'])}</p>
    <p class="not">{e(t['pro_n'])}</p>
  </div>
</section>
<section class="kitap-t">
  <img src="/img/{d}-kitap-9.jpg" alt="{e(t['kitap_b'])}" width="660" height="1434" loading="lazy">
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

def kitap(t):
    k, d = t['k'], t['dil']
    ne = ''.join(f'<div><h3>{e(b)}</h3><p>{e(a)}</p></div>' for b, a in k['ne'])
    n = 0; ic = ''
    for no, ad_, bl in k['kisim']:
        li = ''
        for b in bl:
            n += 1; li += f'<li><b>{n}</b>{e(b)}</li>'
        ic += f'<details{" open" if no=="I" else ""}><summary><span><i>{no}</i>{e(ad_)}</span><small>{len(bl)}</small></summary><ol class="bolum">{li}</ol></details>'
    uc = ''.join(f'<div><h3>{e(b)}</h3><p>{e(a)}</p></div>' for b, a in k['ucret'])
    rozet = '' if KITAP_YAYINDA else f'<span class="rozet">{e(t["yakinda"])}</span>'
    return f'''<section class="kahraman kitap-k">
  <div class="kahraman-yazi">
    <p class="ust-yazi">{e(k['ust'])}</p>
    <h1>{e(k['h1'])}</h1>
    <p class="giris">{e(k['alt'])}</p>
    <p class="yazar">{e(k['yazar'])}</p>
    {rozet}
    {indir(t)}
  </div>
  <div class="kahraman-gorsel ikili"><img src="/img/{d}-kitap-9.jpg" alt="{e(k['h1'])}" width="660" height="1434"><img src="/img/{d}-kitapoku-9.jpg" alt="" width="660" height="1434"></div>
</section>
<section class="izgara"><h2>{e(k['ne_b'])}</h2><div class="uclu">{ne}</div></section>
<section class="icindekiler"><h2>{e(k['icin_b'])}</h2>{ic}</section>
<section class="izgara ucret"><h2>{e(k['ucret_b'])}</h2><div class="ikili-i">{uc}</div><p class="not">{e(k['uyari'])}</p></section>
<section class="son">{indir(t)}<p class="not">{e(t['ucretsiz'])}</p></section>'''

def swift(s):
    return s.replace('\\"', '"').replace('\\n', '\n')

def yasal_sayfa(t, bolum, liste, ek):
    d = t['dil']
    ogeler = [(swift(a), swift(b)) for a, b in liste]
    if d == 'en': ogeler = [(EN(a), EN(b)) for a, b in ogeler]
    # iletişim maddesi sonda kalsın, kitap maddesi ondan önce
    son = ogeler[-1:] if bolum == 'g' else []
    govde = ogeler[:-1] if bolum == 'g' else ogeler
    govde = govde + [ek] + son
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
    n10 = [(swift(a), swift(b)) for a, b in NOT10 if 'Optisyenlik 101' not in a]
    if d == 'en':
        n10 = [(EN(a), EN(b)) for a, b in n10 if a not in ('Akademi ve Sınav Merkezi', 'Optik mağaza ve göz merkezi rehberi')]
    l10 = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in n10)
    l11 = ''.join(f'<li><span>{e(m)}</span></li>' for m in yy['s11_m'])
    return f'''<article class="metin"><h1>{e(yy['h1'])}</h1>
<section class="surum"><h2>{e(yy['s11'])} <small>{e(yy['s11_d'])}</small></h2><ul class="arac">{l11}</ul></section>
<section class="surum"><h2>{e(yy['s10'])} <small>{e(yy['s10_d'])}</small></h2><ul class="arac">{l10}</ul></section></article>'''

def yaz(yol, icerik):
    p = os.path.join(CIKTI, yol.strip('/'), 'index.html') if yol.endswith('/') else os.path.join(CIKTI, yol.strip('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(icerik)

tr, en = T['tr'], T['en']
yollar = []
for t, o in ((tr, en), (en, tr)):
    y, oy = t['yol'], o['yol']
    yaz(y['ana'], sayfa(t, 'ana', t['baslik'], t['ozet'], ana(t), y['ana'], oy['ana'], 'ana'))
    yaz(y['kitap'], sayfa(t, 'kitap', t['k']['baslik'], t['k']['ozet'], kitap(t), y['kitap'], oy['kitap'], 'kitap-s'))
    yaz(y['giz'], sayfa(t, 'giz', t['g']['baslik'] + ' · Vizus', t['g']['ozet'], yasal_sayfa(t, 'g', GIZ, t['ek_giz']), y['giz'], oy['giz']))
    yaz(y['sart'], sayfa(t, 'sart', t['s']['baslik'] + ' · Vizus', t['s']['ozet'], yasal_sayfa(t, 's', SART, t['ek_sart']), y['sart'], oy['sart']))
    yaz(y['destek'], sayfa(t, 'destek', t['d']['baslik'] + ' · Vizus', t['d']['ozet'], destek(t), y['destek'], oy['destek']))
    yaz(y['yeni'], sayfa(t, 'yeni', t['y']['baslik'] + ' · Vizus', t['y']['ozet'], yenilik(t), y['yeni'], oy['yeni']))
    yollar += list(y.values())
yok = f'<article class="metin"><h1>{e(tr["yok_b"])} / {e(en["yok_b"])}</h1><p class="giris">{e(tr["yok"])} {e(en["yok"])}</p><p><a class="ok" href="/">{e(tr["yok_git"])}</a> · <a class="ok" href="/en/">{e(en["yok_git"])}</a></p></article>'
yaz('/404.html', sayfa(tr, '', tr['yok_b'] + ' · Vizus', tr['yok'], yok, '/404.html', '/en/'))
yaz('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{ALAN}{y}</loc></url>\n' for y in yollar) + '</urlset>\n')
yaz('/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {ALAN}/sitemap.xml\n')
yaz('/CNAME', 'vizus.cagataygulumser.com\n')
yaz('/.nojekyll', '')
print('sayfa:', len(yollar) + 1, '· araç TR:', len(ARAC), '· araç EN:', len([a for a in ARAC if a[0] not in YALNIZ_TR]))
