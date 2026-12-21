# Site geliştirmeleri: yayın adımları (kullanıcı onayından sonra)

Üretim: `python3 kaynak/gelisim/uret_gelisim.py` ve `python3 kaynak/seo/uret_seo.py`.

1. PR vizus-site'a birleşir (gelisim.js, sayfa gövdeleri ve videolar GitHub Pages'ten açılır).
2. Blogger > Sayfalar > Yeni sayfa (3 adet): başlık `hesap`, `okullar`, `kitap-oku`; gövde `blogger/gelisim/sayfa-<ad>.html`.
3. Blogger > Tema > yedek al, sonra HTML'yi düzenle:
   - `<head>` başındaki `vizus-arac-dil` betiği → `blogger/araclar/tema-ek-bas.html`
   - eski `blogger/seo/tema-bas-seo.xml` bloğu → yeni hâli (hreflang ve canonical)
   - tek `og:image` satırı → `blogger/seo/tema-og-gorsel.xml`
   - `</body>` önüne `blogger/gelisim/tema-ek-gelisim.html`
4. Doğrulama: ana sayfa 1.5, üç yeni sayfa, araç sayfaları telefonda kaymıyor.

Sonradan yalnız birleştirme ile açılacaklar (`kaynak/gelisim/gelisim.js.in`):
- `PLAY_URL`: Google Play adresi (Android herkese açılınca).
- `APPLE_PT` dolu (22 Aralık 2026): bağlantılara `pt`, `ct` (site-ana, site-arac, site-kitap, site-hesap, site-okul, site-yenilik, site-destek, site-diger), `mt` eklenir; sonuç App Store Connect > Analytics > Campaigns.
Durum: 22 Ara 2026'da yayınlandı. Tema değişikliklerini tek tek kaydet, her kayıttan sonra `/`, `/p/en.html`, `/p/hesap.html` 200 mü bak; 50 adreslik `in [...]` listesi tüm siteyi 500 yapmıştı.

Geri alma: temadaki `vizus-gelisim` satırını sil.
