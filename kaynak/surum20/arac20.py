"""Araç sayfalarını 2.0'a taşır: liste.json (ad, kısa açıklama, grup, PRO, içinde açıldığı araç), metin/<dil>.json,
etiket.json ve yeni simgeler. Metinlerin hepsi uygulamadaki çevrilmiş cümlelerdir (Y anahtarı).
Çalıştır: python3 kaynak/surum20/arac20.py  →  sonra python3 kaynak/araclar/uret_araclar.py"""
import json, os, re
from ortak20 import *
A = os.path.join(K, 'kaynak/araclar')
kat = open(os.path.join(KAYNAK, 'Vizus/Model/Katalog.swift'), encoding='utf-8').read()
ARAC = [dict(zip(('id', 'ad', 'kisa', 'kitle', 'grup'), m)) for m in re.findall(
    r'Arac\(id: "([^"]+)", ad: "([^"]+)", kisa: "([^"]+)", kitle: \.(\w+), grup: "([^"]+)"', kat)]
YENI = 'sunum sikayet camkatalog okuyucular azgoren illuzyon transpozekosu isikodak sartlar damla korneagib hidroksi lensilk schober derinlik yakinsama evre'.split()
PRO = {'sunum', 'camkatalog', 'evre'}
TR = {'sartlar'}  # yalnız Türkçe sitede
IC = {'polarize': 'guneskat', 'prentice': 'simulator', 'fokoyaris': 'foko', 'mavi': 'studyo', 'surucu': 'studyo', 'kalinlikkarsi': 'studyo', 't-sesli': 't-keskinlik', 'anizo': 'formuller',
      'receteoku': 'okuyucular', 'cerceve': 'okuyucular', 'lenskutu': 'okuyucular',
      'ehliyet': 'sartlar', 'meslek': 'sartlar', 'engel': 'sartlar'}
# PRO olmadan günde toplam 5 tur (OyunHakki.sinirli)
SINIRLI = 'gozlukyap gorselsoru hatabul fokoyaris transpoze transpozekosu isikodak musteri cerceveusta fundusavci retino sasidedektif pupilvaka alanesle icdkod'.split()

# ne: cümleler birleştirilir; ozellik: (başlık, açıklama); nasil: adımlar
M = {
 'sunum': (['Numarayı ve birkaç yanıtı girin; Vizus kişiye göre sıralanan bir cam anlatımı hazırlar. PRO ile kullanılır.'],
   [('Numaranızla uzağa bakış', 'Solda gözlüksüz, sağda gözlükle uzağa bakış var. Doğru numara uzağı netleştirir; camın tasarımı ve kaplaması rahatlığı belirler.'),
    ('Yansımasız camın farkı', 'Lambalar kaplamasız camda soluk ikinci bir görüntü bırakır. Antirefle kaplama bu yansımaları azaltır.'),
    ('Size uygun üç seçenek', 'Öneriler genel yaklaşımdır. Son karar çerçeve, ölçü ve deneme sonrasında verilir.')],
   ['Sahneler kendiliğinden ilerler; duraklatabilir, ileri ve geri geçebilirsiniz. Numara ve yanıtlar kaydedilmez.']),
 'sikayet': (['Yeni gözlükte olası nedenleri ve ilk adımları görün. Teslimden önce ölçtüğünüz değerleri reçeteyle karşılaştırın.'],
   [('Müşteriye sorulacaklar', 'Altı kısa soru, sorunun yarısını çözer.'),
    ('Eski ve yeni gözlüğü karşılaştır', 'İşaretli farklar şikâyeti açıklayabilir; önce bunları kontrol edin.'),
    ('Ne zaman göz hekimi?', 'Bu belirtilerden biri varsa gözlüğü ölçmekle zaman kaybetmeyin; bugün bir göz hekimine muayene olunmasını önerin.')],
   ['Müşterinin cümlesini seçin', 'Ayarı küçük adımlarla yapın; her adımdan sonra gözlüğü yüzde kontrol edin.', 'İki haftayı aşan şikâyet alışma sayılmaz; ölçüyü yeniden gözden geçirin.', 'Olası nedenleri sıralar, tanı koymaz. Reçeteyi yalnız göz hekimi değiştirir.']),
 'camkatalog': (['Firmalardan aldığınız cam kataloglarını PDF olarak ekleyin; internet olmadan açılır ve kaldığınız sayfadan sürer.'], [],
   ['E-postayla gelen ya da indirdiğiniz PDF’i Dosyalar’dan seçin.', 'Kataloglar yalnızca bu cihazda durur, Vizus’a gönderilmez. Boyutları büyük olduğu için parolalı yedeğe girmez; PDF’lerin aslını da saklayın.']),
 'okuyucular': (['Reçete, cihaz çıktısı, çerçeve, cam ve lens kutusundaki yazılar ne demek?'],
   [('Reçete', 'Gözlük ve kontakt lens reçetesindeki kısaltmalar'), ('Otorefraktometre çıktısı', 'Göz ölçüm cihazından çıkan kâğıttaki değerler'),
    ('Tonometre çıktısı', 'Göz içi basıncını ölçen cihazın çıktısı'), ('Çerçeve ölçüsü', 'Gözlük sapının içinde yazan sayılar'),
    ('Progresif camdaki lazer işaretleri', 'Camın üstündeki zor görünen küçük işaretler'), ('Cam zarfı etiketi', 'Camın geldiği zarfın üstündeki yazılar')], []),
 'azgoren': (['Az gören kişinin okumak ya da görmek istediği şey için ne kadar büyütme gerektiğini hesaplayın.'],
   [('Gereken yakın güç', 'Güç, camın ve gözün uyumunun toplamıdır. Uyum yapamayan kişide tamamı camdan ya da büyüteçten gelir; uzak düzeltmesi ayrıca eklenir.'),
    ('Rahat okuma payı', 'Akıcı okuma için güç iki katına çıkarılır'), ('Görünüm', 'Büyütme arttıkça görülen alan daralır.')],
   ['Sonuç bir başlangıç değeridir; yardımcı araç kişinin kendisiyle denenerek seçilir. Göz hekimi muayenesinin yerini tutmaz.']),
 'illuzyon': (['Gördüğümüzü yalnızca göz değil, beyin de oluşturur. Önce soruyu yanıtlayın, sonra cevabı açın.'],
   [('Oklu çizgiler', 'Hangi yatay çizgi daha uzun?'), ('Gri şerit', 'Ortadaki şeridin iki ucu aynı renk mi?'), ('Görünmeyen üçgen', 'Ortada beyaz bir üçgen görüyor musunuz?')], []),
 'transpozekosu': (['Reçeteyi kafadan transpoze edin. Elli soru var; her soruda süre biraz daha kısalır. Köpek peşinizde: üç yanlışta sizi yakalar.'],
   [('Üç adım', 'Küreye silindiri ekleyin, silindirin işaretini çevirin, aksı 90° döndürün.'), ('Süre kısalır', 'İlk soruda 12 saniye, son soruda 3 saniye.'),
    ('Köpek peşinizde', 'Yanlış ya da geç yanıtta yaklaşır; art arda beş doğru onu geride bırakır.')], []),
 'isikodak': (['Göze soldan ışık gelir. Deneme camlarını takın: camların toplamı gözün kusuruna eşit olunca odak retinaya oturur ve harf netleşir.'],
   [('Sekiz göz', 'Miyop, hipermetrop ve yakın gözlüğü bölümleri.'), ('Eksi ve artı camlar', 'Eksi cam odağı geriye, artı cam öne taşır.'),
    ('Az cam, çok yıldız', 'Aynı güce en az camla ve az denemeyle ulaşın.')], []),
 'sartlar': (['Ehliyete ve mesleklere göre görme koşulları', 'SGK, ehliyet, meslek ve engel oranı araçları genel bilgilendirme amaçlıdır. Güncel mevzuat ve yetkili kurum kararları esastır.'], [], []),
 'damla': (['Göz bebeği büyürken ve iki damla arasında süre tutar', 'Süre tutar; damla ya da doz önermez. Hangi damlanın kullanılacağına ve muayenenin zamanına hekim karar verir.'],
   [('Göz bebeği büyütme', 'Tropikamidin etkisi genellikle 20-40 dakikada en yüksek düzeye çıkar. Koyu renkli gözlerde daha uzun sürebilir.'),
    ('Sikloplejili muayene', 'Siklopentolatın etkisi 25-75 dakika arasında en yüksek düzeye çıkar. Ölçümün zamanını hekim belirler.'),
    ('İki damla arası', 'Farklı damlalar arasında en az 5 dakika beklenmesi önerilir. İlacın kullanma talimatı ya da hekim başka süre verdiyse ona uyun.')],
   ['Aynı anda birden çok kişi için süre tutabilirsiniz. Her biri sıra numarasıyla görünür.']),
 'korneagib': (['Kalınlığı değiştirin; tonometrenin aynı kuvvetle korneayı ne kadar düzleştirdiğini izleyin ve ölçümün neden değişebildiğini anlatın.'],
   [('İnce kornea', 'Ölçüm gerçek değerden düşük çıkabilir'), ('Orta', 'Ölçüm, diğer bulgularla birlikte yorumlanır'), ('Kalın kornea', 'Ölçüm gerçek değerden yüksek çıkabilir')],
   ['Vizus düzeltilmiş tansiyon değeri vermez: kalınlığa göre düzeltme formülleri tek bir kişi için güvenilir sonuç vermeyebilir. Çizim temsilîdir; kalınlık ve düzleşme büyütülmüştür.']),
 'hidroksi': (['İlacın kullanım süresini ve risk etkenlerini seçin; göz taramasının ne zaman başladığını zaman çizgisinde görün.'], [],
   ['Bu ekran ilaç dozu hesaplamaz ve ülkenizdeki kılavuz farklı olabilir. Doza ve ilacın sürdürülmesine ilacı yazan hekim karar verir; ilaç hekime danışılmadan bırakılmaz.']),
 'lensilk': (['Gözlük reçetesi ve kornea ölçülerinden denenecek ilk lensi hesaplayın. Lensi göz hekimi, gözde görerek seçer.'], [],
   ['Deneme lensinin başlangıç değeridir, reçete değildir. Merkezlenme, hareket ve üstten refraksiyon biyomikroskopla değerlendirilir; karar göz hekimindedir.']),
 'schober': (['Kırmızı-yeşil gözlükle iki göz ayrı görüntüler görür: biri artıyı, öbürü halkaları. Artının yeri, gözlerin gizli kayma yönünü anlatmaya yardım eder.'],
   [('Artı ve halkalar', 'Artı tam ortada: bu mesafede belirgin bir kayma tarif edilmiyor.'), ('Yalnız artı', 'Yalnız artı görülüyor: sol göz baskılanıyor olabilir. Önce gözlüğü ve sol gözün görmesini denetleyin.'),
    ('Yalnız halkalar', 'Yalnız halkalar görülüyor: sağ göz baskılanıyor olabilir. Önce gözlüğü ve sağ gözün görmesini denetleyin.')],
   ['Kırmızı cam sağ gözün önünde olsun; uzak ya da yakın düzeltmesi takılı kalsın. Hastaya artının halkalara göre nerede durduğunu sorun, sonra yanıtı Hastanın gördüğü bölümünde işaretleyin.']),
 'derinlik': (['Kırmızı-yeşil gözlük takılıyken dört kareden biri öne çıkmış görünür. Hasta öne çıkan kareye dokunur; ayrım her basamakta küçülür.'], [],
   ['Kırmızı cam sağ gözde, yakın gözlüğü varsa takılı olsun. Telefonu yüze dik tutun ve seçilen mesafeyi koruyun. Her basamakta üç doğru yanıt sonraki basamağa geçirir, iki yanlış yanıt denemeyi bitirir.',
    'Ayrım, ekranın piksel boyundan hesaplanan yaklaşık değerdir. Ekran renkleri gözlük camından sızabilir. Doğrulanmış bir stereo testin yerini tutmaz; sonuç tek başına değerlendirme için kullanılmaz.']),
 'yakinsama': (['Yakınsama yakın noktasını, uyum genliğini ve Maddox çubuğu ölçümünü girin; beklenen değerlerle yan yana görün.'],
   [('Kırılma noktası', 'Hedefin çift görüldüğü ya da bir gözün kaydığı uzaklık'), ('Toparlanma noktası', 'Uzaklaştırırken yeniden tek görüldüğü uzaklık'), ('Uyum genliği', 'Yazının bulanıklaştığı uzaklık')],
   ['Ölçümler tek başına tanı koydurmaz; öykü ve öteki bulgularla birlikte göz hekimi değerlendirir.']),
 'evre': (['Hastalığın gözde ve görmede nasıl ilerlediğini evre evre gösterin.', 'Temsilî bir anlatımdır; kişinin kendi bulgularını göstermez. Evreleme ve tedavi kararı göz hekiminin muayenesine dayanır.'],
   [('Glokom', 'Kayıp görme alanında yay biçiminde genişler. Beyin eksik yeri çevresiyle doldurduğu için bu bölüm siyah değil, silik ya da bulanık algılanır.'),
    ('Katarakt', 'Pus artar, renkler solar, okumak için daha çok ışık gerekir. Gözlük değişse de görme eskisi kadar netleşmeyebilir.'),
    ('Ameliyat ne zaman konuşulur?', 'Zamanlama yalnız evreye göre belirlenmez; görme kaybının günlük yaşamı ne kadar etkilediği ve muayene bulguları birlikte değerlendirilir. Ameliyatta bulanık mercek alınır, yerine göz içi lens konur.')], []),
 # 2.0'da içeriği değişen araçlar
 'studyo': (['Camı günlük hayat sahnelerinde parmağınızla gezdirin, iki camı yan yana karşılaştırın, Antirefle katmanlarını tek tek ayırın.'],
   [('Çok Odaklı', 'Aynı tasarım, eski ve yeni ilaveyle yan yana gelir. İlave arttıkça koridor daralır, yanlardaki bozulma artar.'),
    ('Antirefle', 'Antirefle kaplama, cam yüzeyindeki yansımayı azaltır.*'), ('Fotokromik', 'Fotokromik cam güneşin UV ışığıyla koyulaşır, içeride yavaş yavaş açılır. Araç içinde az koyulaşır.')], None),
 'mavi': (['Mavi ışık filtreli cam, ekranın soğuk beyaz ışığını hafif sıcak bir tona çeker. Uzun ekran çalışmasında bazı kullanıcılar bunu daha rahat bulur; etkisi kişiden kişiye değişir.'], [],
   ['Camı parmağınızla gezdirin: camın içi mavi ışık filtreli camla, dışı normal camla görünüştür.', 'Görseller temsilîdir; camın tonu ve yansıması üreticiye göre değişir.']),
 'surucu': (['Gece sürüşünde far parlamasını, camları ve parlamanın kaynaklarını gösterin'], [],
   ['Camı parmağınızla gezdirin: camın içi sürücü camıyla, dışı kaplamasız camla görünüştür.', 'Görseller temsilîdir; camın tonu ve yansıması üreticiye göre değişir.']),
 'gozlukyap': (["Mağazaya iki müşteri geliyor. Reçeteyi yorumlayın, çerçeveyi yüzde deneyin, PD'yi kendiniz ölçün, camı ortalayıp taşta kesin, çerçeveye takın ve teslim edin."],
   [('2 müşteri, 8 aşama', 'Reçete, çerçeve, ölçüm, sipariş, ortalama, kesim, takma ve teslim.'), ('Parmağınızla çalışın', 'Çizgileri sürükleyin, camı ortalayın, taşta basılı tutarak kesin.'),
    ('Milimetre yıldızı belirler', 'Ölçü ve merkez ne kadar isabetliyse puan o kadar yüksek olur.')], []),
}
# Mevcut sayfaya eklenen dördüncü kutu
EK = {
 'deneme': ('Kendi çerçevelerinizi deneyin', "Sanal Gözlük Deneme'de mağazanızdaki çerçevenin fotoğrafını ekleyin, müşterinizin fotoğrafında deneyin ve yan yana karşılaştırın. PRO ile kullanılır."),
 'esel': ('Eşel büyük ekranda', 'Görme eşelini televizyonda ya da bilgisayarda gösterin, telefondan yönetin. PRO ile kullanılır; PRO olmadan günde 2 kez denenebilir.'),
 'musteridosya': ('Randevu ve barkod', 'Müşteri kartından randevu verin, hatırlatma alın. Sipariş etiketini ya da ürün barkodunu okutup ilgili müşteriyi bulun. PRO ile kullanılır.'),
}
ETIKET = {  # içinde açılır, bu aracın içinde, meslek oyunu notu
 'tr': ('{x} içinde açılır.', 'Bu aracın içinde'), 'en': ('Opens inside {x}.', 'Inside this tool'), 'es': ('Se abre dentro de {x}.', 'Dentro de esta herramienta'),
 'de': ('Öffnet sich in {x}.', 'In diesem Werkzeug'), 'pt': ('Abre dentro de {x}.', 'Dentro desta ferramenta'), 'it': ('Si apre all’interno di {x}.', 'In questo strumento'),
 'ar': ('تُفتح داخل {x}.', 'داخل هذه الأداة'), 'az': ('{x} daxilində açılır.', 'Bu alətin daxilində'), 'fr': ('S’ouvre dans {x}.', 'Dans cet outil'),
 'zh': ('在“{x}”中打开。', '此工具内含'), 'ja': ('「{x}」の中で開きます。', 'このツールの中'), 'ko': ('“{x}” 안에서 열립니다.', '이 도구 안에'),
 'id': ('Dibuka di dalam {x}.', 'Di dalam alat ini'), 'ms': ('Dibuka dalam {x}.', 'Di dalam alat ini'), 'hi': ('{x} के अंदर खुलता है।', 'इस टूल के अंदर')}
OYUN = {
 'tr': 'Ücretsiz; PRO olmadan meslek oyunlarında günde toplam 5 tur, PRO ile sınırsız.', 'en': 'Free; without PRO a total of 5 rounds a day across the professional games, unlimited with PRO.',
 'es': 'Gratis; sin PRO, 5 rondas al día en total en los juegos profesionales; ilimitado con PRO.', 'de': 'Kostenlos; ohne PRO insgesamt 5 Runden pro Tag in den Fachspielen, mit PRO unbegrenzt.',
 'pt': 'Gratuito; sem PRO, 5 rodadas por dia no total nos jogos profissionais; ilimitado com PRO.', 'it': 'Gratuito; senza PRO 5 turni al giorno in totale nei giochi professionali, illimitato con PRO.',
 'ar': 'مجانية؛ من دون PRO خمس جولات يوميًا في المجموع في ألعاب المهنة، وغير محدودة مع PRO.', 'az': 'Pulsuz; PRO olmadan peşə oyunlarında gündə cəmi 5 tur, PRO ilə limitsiz.',
 'fr': 'Gratuit ; sans PRO, 5 manches par jour au total dans les jeux métier ; illimité avec PRO.', 'zh': '免费；没有 PRO 时，专业游戏每天合计 5 轮；使用 PRO 无限制。',
 'ja': '無料。PROがない場合、専門ゲーム全体で1日5ラウンドまで。PROなら無制限。', 'ko': '무료. PRO가 없으면 직무 게임을 모두 합해 하루 5라운드, PRO는 무제한.',
 'id': 'Gratis; tanpa PRO total 5 babak per hari di gim profesi, tanpa batas dengan PRO.', 'ms': 'Percuma; tanpa PRO sejumlah 5 pusingan sehari dalam permainan profesion, tanpa had dengan PRO.',
 'hi': 'मुफ़्त; PRO के बिना पेशेवर खेलों में रोज़ कुल 5 राउंड, PRO के साथ असीमित।'}

if __name__ == '__main__':
    from PIL import Image
    L = json.load(open(f'{A}/liste.json', encoding='utf-8')); E = json.load(open(f'{A}/etiket.json', encoding='utf-8'))
    KAT = {a['id']: a for a in ARAC}
    def anahtar(k):  # '*' ile biten anahtar: baştan tek eşleşen cümle
        if not k.endswith('*'): return k
        b = [x for x in xc() if x.startswith(k[:-1])]; assert len(b) == 1, (k, len(b)); return b[0]
    nokta = lambda s, d: s if s[-1] in '.?!。？！؟।' else s + ('。' if d in ('zh', 'ja') else '।' if d == 'hi' else '.')
    for d in DIL:
        eski = L[d]['arac']; degisen = []
        for i, a in eski.items():
            if i in KAT:
                for alan in ('ad', 'kisa'):
                    y = Y(KAT[i][alan], d)
                    if a[alan] != y: degisen.append((i, alan, a[alan], y)); a[alan] = y
                if KAT[i]['grup'] in L[d]['grup'] and a['grup'] != KAT[i]['grup'] and not i.startswith('t-'):
                    degisen.append((i, 'grup', a['grup'], KAT[i]['grup'])); a['grup'] = KAT[i]['grup']
        for i in YENI:
            if i in TR and d != 'tr': continue
            k = KAT[i]; eski[i] = dict(ad=Y(k['ad'], d), kisa=Y(k['kisa'], d), grup=k['grup'], pro=i in PRO)
            assert k['grup'] in L[d]['grup'], (i, k['grup'])
        eski['bilgikarti']['grup'] = 'magaza'  # optisyen düzenindeki yeri
        for i, a in eski.items():
            a.pop('ic', None); a.pop('sinirli', None)
            if i in IC and IC[i] in eski: a['ic'] = IC[i]
            if i in SINIRLI: a['sinirli'] = True
        m = json.load(open(f'{A}/metin/{d}.json', encoding='utf-8'))
        for i, (ne, oz, na) in M.items():
            if i in TR and d != 'tr': continue
            e = {'ne': (' ' if d not in ('zh', 'ja') else '').join(nokta(Y(anahtar(x), d), d) for x in ne),
                 'ozellik': [[Y(b, d), nokta(Y(anahtar(t), d), d)] for b, t in oz]}
            e['nasil'] = m[i]['nasil'] if na is None else [nokta(Y(x, d), d) for x in na]
            m[i] = {k: v for k, v in e.items() if v}
        for i, (b, t) in EK.items(): m[i]['ozellik'] = m[i]['ozellik'][:3] + [[Y(b, d), Y(t, d)]]
        sira = {a['id']: n for n, a in enumerate(ARAC)}
        L[d]['arac'] = eski = dict(sorted(eski.items(), key=lambda x: sira[x[0]]))
        json.dump(m, open(f'{A}/metin/{d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        E[d]['ic_n'], E[d]['ic_b'] = ETIKET[d]; E[d]['oyun_n'] = OYUN[d]
        if d in ('tr', 'en'): print(d, len(eski), *degisen, sep='\n  ')
    json.dump(L, open(f'{A}/liste.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(E, open(f'{A}/etiket.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for i in YENI:
        im = Image.open(os.path.join(KAYNAK, f'Vizus/Assets.xcassets/ikon-{i}.imageset/ikon-{i}.png')).convert('RGBA').resize((96, 96), Image.LANCZOS)
        im.save(os.path.join(K, f'img/ikon/{i}.webp'), quality=90, method=6)
