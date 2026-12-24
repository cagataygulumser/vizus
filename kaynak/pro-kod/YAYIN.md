# 7 gün PRO formu

**Durum, 24 Aralık 2026:** yalnız Türkçe örnek. `ayar.json` boş, form hiçbir yere veri göndermez. Sayfa Blogger'da yok. Yayın için Çağatay Bey'in onayı gerekir.

- Kod (VIZUS7) sayfada yazmaz, e-postayla gider (`eposta-tr.html`). Kod herkeste aynı olduğundan elden ele dolaşabilir; 1.000 kullanım sınırı yeterli koruma sayılır.
- Tanıtım onayı kutusu boş gelir ve kod ona bağlanmaz: Ticari İleti Yönetmeliği m. 7/8 ve 7/9; KVKK Kurulu 2023/1610 (250.000 TL ceza).
- Ad soyad yalnız onay verenden istenir (m. 7/1). Onayın alındığı bilgisi 24 saat içinde kişiye gider (m. 7/3): kod e-postasındaki ONAY bölümü. Onaylar 3 iş günü içinde İYS'ye kaydedilir, yoksa geçersizdir (m. 7/11-12).

## Yayın sırası
1. VIZUS7 gerçek bir Apple hesabında denenir.
2. İYS hesabı açılır (Çağatay Bey). Açılmadan form yayına girerse onay kutusu kaldırılır.
3. Google Formu: E-posta, Meslek, İzin, Ad, Dil, Kanal (kısa yanıt; oturum açma ve e-posta doğrulama kapalı). Numaralar `ayar.json`'a.
4. Yanıt tablosuna Apps Script: yeni yanıtta kod e-postası (aynı adrese bir kez), onay verenleri ayrı sayfaya yazma, onaysızları 30 gün sonra silme.
5. Gizlilik politikasına bölüm eklenir; öbür diller `metin-<dil>.json` ile.
6. `python3 kaynak/pro-kod/uret.py` → `blogger/pro-kod/<dil>.html` Blogger sayfasına yapıştırılır, gerçek istekle denenir.
