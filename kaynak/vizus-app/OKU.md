# Sitenin vizus.app adresine taşınması

Eski site (vizus.cagataygulumser.com) yerinde kalır; yeni site ayrı bir Blogger blogudur (www.vizus.app).

- `gecis-eski.html`: ESKİ blogun temasında `<head>` hemen ardına konur. Yalnız iOS 2.1 onayından sonra ve Çağatay Bey'in onayıyla. Geri dönüş: bu parçayı silmek. Eski sayfayı görmek için adrese `?eski=1` eklenir.
- `gecis-yeni.html`: YENİ blogun temasında `<head>` hemen ardına konur; eski sitede seçilmiş dili alır.
- Arama motoru dosyaları: `VIZUS_ALAN=https://www.vizus.app VIZUS_SEO_CIKTI=blogger/vizus-app/seo python3 kaynak/seo/uret_seo.py`
- Deneme: depo kökünde `node kaynak/vizus-app/dene.js` (bütün sayfalar, 15 dil; canlı siteyi yalnız okur).
- Geçişe kadar yeni blog arama motorlarına kapalı durur.
