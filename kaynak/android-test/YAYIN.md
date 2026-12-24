# Android test ekibi çağrısı

Çağatay Bey Android'i deneyip onay vermeden yayınlanmaz. `ayar.json` artık DOLU: PR birleştiği an bölüm sitede açılır. Önizleme: adresin sonuna `?android-deneme`.

**Durum, 24 Aralık 2026:** 1-5 kuruldu (gerçek deneme başvurusu tabloya düştü; satırda Model = DENEME). Play'de "Test ekibi" kanalı grup ve 178 ülkeyle kaydedildi, incelemeye GÖNDERİLMEDİ, içinde sürüm yok. Kalan: Android 2.0 yapısını bu kanala da eklemek, Google onayından sonra katılım sayfasını denemek, gizlilik sayfaları, birleştirme.

1. Google Grubu aç (vizus.app hesabı): herkes katılabilir; üye listesini ve gönderileri yalnız yöneticiler görür; gönderiyi yalnız yöneticiler yazar.
2. Play Console: grup için AYRI bir kapalı test kanalı aç. Bugünkü Alpha kanalının e-posta listesine dokunma (12 kişinin 14 günü bozulmasın).
3. Google Formu aç: E-posta, Meslek, Ülke, Cihaz, Model, Dil, Kanal (hepsi kısa yanıt; e-posta doğrulama ve oturum açma şartı kapalı). Yanıtlar tabloya bağlanır.
4. `ayar.json`: form (`…/formResponse`), `entry.…` numaraları, grup adresi. Sonra `python3 kaynak/android-test/ekle.py`.
5. Gerçek bir başvuru dene: tabloya düştü mü, grup ve Play sayfası açıldı mı.
6. Gizlilik politikası: `python3 kaynak/android-test/gizlilik.py <gün>` 15 dilde "Android test başvurusu" bölümünü ekler (çıktı `blogger/android-test/`). Bölümü açmadan ÖNCE 15 sayfa Blogger'a yapıştırılır. Canlı politika 2.0'dan sonra değiştiyse önce `blogger/surum-2.0/` güncellenir.
7. Paylaşım adresleri: `/#android-reels`, `/#android-ig`, `/#android-fb`, `/#android-li` (Kanal sütununa yazılır).

`ana20.py` yeniden çalıştırılırsa ardından `ekle.py` de çalıştırılır. Android herkese açılınca `PLAY_URL` dolar, bölüm kendiliğinden yüklenmez. Destek sayfalarındaki Android yanıtı çağrıyla birlikte gözden geçirilir.

**Ön başvuru:** `ayar.json` içinde `"acik": false` iken başvuran yalnız gruba katılır ve "test açılınca haber vereceğiz" yazısını görür; Play düğmesi gizlidir. Play testi Google onayından geçip katılım sayfası denenince `true` yapılır, `ekle.py` çalıştırılır, gruba ve başvuranlara haber verilir.
