# Site 1.5 güncellemesi: yayın günü adımları

Hazırlandı 20 Aralık 2026. **1.5 App Store'da yayına girmeden ve kullanıcı onay vermeden hiçbiri yapılmaz.**
Her şey bu PR'da; PR birleşene kadar canlı siteye hiçbir şey yansımaz (tema hâlâ jsDelivr@18205ab'den okur).

## Erken adım (isteğe bağlı): yalnız gizlilik sayfaları, "İncelemeye Gönder" ile aynı anda
Apple incelemesi gizlilik sayfasına baktığı için 15 gizlilik sayfası PR'dan bağımsız yayınlanabilir (Blogger'a doğrudan yapıştırılır, birleştirme gerekmez):
gizlilik, privacy, privacy-{es,de,pt,it,ar,az,fr,zh,ja,ko,id,ms,hi}. Önce `yasal15.py <gönderim günü>` ile tarihi doldur.
Bu sayfalarda günlük deneme sayısı geçmez; şartlar (kosullar/terms, "günde 2") yayın gününe kalır.

## 0. Tarih
`VIZUS_KAYNAK=<SSD Vizus/Vizus/Arayuz + Localizable.xcstrings> python3 kaynak/surum15/yasal15.py <gün>` ile yasal sayfaları yayın günüyle yeniden üret
(şimdilik `{GÜN}` yazıyor). Yayın Ocak'a kayarsa: yasal15.py TARIH/guncel ve yenilikler kartlarındaki "Aralık 2026" ayını değiştir.
Uygulamadaki yasal metin değiştiyse (ProfilGorunumu.swift) aynı komut onu da alır.

## 1. PR'ı vizus-site'a birleştir
Araç sayfaları (günde 2 deneme, Cam Kalınlığı Karşılaştırma PRO) GitHub Pages'ten anında yayına girer.
blogger/sayfalar/whats-new-xx ve support-xx (13+7 dil) yeni hâlleriyle birleşir ama tema 2. adıma kadar eskisini okur.

## 2. Canlı temada hedefli değişiklikler (tema.xml'i YAPIŞTIRMA, yalnız bu satırlar)
a) Uzak gövde yükleyici: `get('https://cdn.jsdelivr.net/gh/cagataygulumser/vizus@'+sha+'/blogger/sayfalar/'+file)` →
   önce `get('https://cagataygulumser.github.io/vizus/blogger/sayfalar/'+file+'?v=15')`, olmazsa raw.githubusercontent yedeği. VIZUS_REF'e dokunma.
b) TR ana sayfa:
   - `Seçkin araçlar PRO olmadan günde üç kez denenebilir` → `Seçkin araçlar PRO olmadan günde iki kez denenebilir`
   - `Vizus hesap açmanızı istemez, reklam ve izleme aracı içermez.` → `Vizus hesap açmanızı istemez. Ücretsiz kullanımda bazı ekranların altında küçük bir reklam görünür; Vizus PRO'da reklam yoktur.`
   - `<ul class='tik'><li>Cam Gösterim Stüdyosu, ` → `<ul class='tik'><li>Cam Gösterim Stüdyosu, Cam Kalınlığı Karşılaştırma, Cam Kataloglarım, `
   - `<b>Cam Kalınlığı Karşılaştırma</b><span>` → `<b>Cam Kalınlığı Karşılaştırma</b> <i class='pro'>PRO</i><span>`

## 3. Blogger sayfaları (CodeMirror.setValue + Güncelle), gövde = blogger/surum-1.5/<adres>.html
- Yenilikler: yenilikler, whats-new
- Ana sayfalar: en es de pt it ar az fr zh ja ko id ms hi
- Gizlilik/şartlar: gizlilik kosullar privacy terms + privacy-xx, terms-xx (13 dil)
- Elle yazılmış destek sayfaları: destek destek-az support soporte hilfe suporte assistenza daam
  (bu dosyalarda YALNIZ "günde üç kez" → "iki kez" cümlesi değişti; yine de yapıştırmadan önce canlı gövdeyle karşılaştır, arada elle değiştirildiyse yalnız o cümleyi düzelt)

## 4. Kontrol
15 dilde ana sayfa, Yenilikler, gizlilik, şartlar, destek: "reklam yok"/"üç kez" kalmadı mı (degisim15.py'deki kelimelerle tara), iPhone/iPad dikey-yatay taşma yok mu.
app-ads.txt (/ads.txt) zaten yayında: `google.com, pub-0312545998520795, DIRECT, f08c47fec0942fa0`.
SSD `_devir/site-yasal/` kopyalarını yeni TR/EN metinle güncelle (md5 kontrolü, eskisi _yedek-dg).
