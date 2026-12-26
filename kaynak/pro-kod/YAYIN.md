# 7 gün PRO formu

**Durum, 24 Aralık 2026:** Çağatay Bey yayın onayını verdi ("Şimdi yayınlayın"), yayına alındı. VIZUS7 gerçek hesapta henüz denenmedi.

- Metin: Türkçe `metin-tr.json`, öbür 14 dil `diller.py`. Üretim: `uret.py`, ardından `kaynak/gelisim/uret_gelisim.py` ve `gizlilik.py [gün]`.
- Kod (VIZUS7) sayfada yazmaz, e-postayla gider (`eposta/<dil>.html`). 1.000 kullanım sınırı yeterli koruma sayılır.
- **Tanıtım onayı kutusu KAPALI** (Çağatay Bey, 24 Aralık 2026: İYS kaydı olana kadar). `ayar.json` içinde `"izin": false`; onayla ilgili cümleleri `kutusuz.py` çıkarır. Bu adreslere tanıtım e-postası atılmaz. İYS olunca `true` yapılır, üretim yinelenir. Aşağıdaki onay kuralları o gün geçerlidir.
- Tanıtım onayı kutusu boş gelir ve kod ona bağlanmaz: Ticari İleti Yönetmeliği m. 7/8 ve 7/9; KVKK Kurulu 2023/1610 (250.000 TL ceza).
- Ad soyad yalnız Türkçede ve yalnız onay verenden istenir (m. 7/1). Onayın bilgisi 24 saat içinde kişiye gider (m. 7/3): e-postadaki ONAY bölümü. Türkçe onaylar 3 iş günü içinde İYS'ye kaydedilir, yoksa geçersizdir (m. 7/11-12).
- Türkçe olmayan onay verenlere ilk tanıtım e-postasından önce çift onay (e-postadaki bağlantıyla doğrulama) kurulmalı; özellikle Almanya'da adresin sahibini kanıtlamak gerekir.
- Betik: `google/kod-gonder.gs` + `google/appsscript.json`, hesap vizus.app@gmail.com. Deneme: `node google/dene.js`. Günde en çok 200 kod; kalan istek ertesi gün gider.

## Yayın sırası
1. VIZUS7, PRO almamış gerçek bir Apple hesabında denenir.
2. Kutu kapalıyken İYS kaydı gerekmez; kutu İYS kaydından sonra açılır.
3. Google betiğinde `kur` bir kez çalıştırılır (izni Çağatay Bey verir); günlükteki AYAR satırı `ayar.json`'a yazılır, üretim yinelenir.
4. Tema: `pro-kod` iki sayfa listesine eklenir (`blogger/araclar/tema-ek-bas.html`, `blogger/seo/tema-ek-seo.html`). Eklenmezse menü öbür dillerde Türkçe kalır.
5. Blogger'da adresi `/p/pro-kod.html` olan sayfa açılır, gövde `blogger/gelisim/sayfa-pro-kod.html`. Dal vizus-site'a birleşir.
6. Gizlilik sayfaları `blogger/pro-kod-gizlilik/`dan yapıştırılır.
7. Betikte `ac` çalıştırılır, kendi adresimizle Türkçe ve İngilizce birer gerçek istek denenir.

## Yapılanlar (24 Aralık 2026)
Sayfa `/p/pro-kod.html` (Blogger kimliği 7120541199503563798), 15 gizlilik sayfası ve temadaki listeler canlıda; Google betiğinde gönderim açık (`ac`). Durdurmak için `kapat`. Temaya elle eklenenler: sayfa başlığı ve paylaşım açıklaması, dil bağlantıları, paylaşım görseli.
Ana sayfa düğmesi: `ana_dugme.py` (Çağatay Bey'in onayıyla). `ana20.py` çalışırsa ardından `ekle.py`, sonra `ana_dugme.py` çalıştırılır; `ana_dugme.py kaldir` düğmeyi kaldırır.

26 Aralık 2026: "Siz kimsiniz?" sorusuna "Akademisyen" ve "Diğer" eklendi (Çağatay Bey). Google formundaki alan düz metin olduğundan formda ve betikte değişiklik gerekmez; tabloya giden değerler `uret.py` içindeki `MES` listesidir.
