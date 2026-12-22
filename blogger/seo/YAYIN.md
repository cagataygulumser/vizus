# Simülasyon galerisi + SEO yayın adımları (kullanıcı onayından sonra)

Üretim: `python3 kaynak/simulasyon/uret_simulasyon.py` ve `python3 kaynak/seo/uret_seo.py`.

1. PR vizus-site'a birleşir (görseller ve site haritası GitHub Pages'ten anında yayına girer).
2. Blogger > Tema > HTML'yi düzenle (cagataycablog, /u/2/). Önce temanın yedeğini al (Yedekle).
   - `<link expr:href='data:view.url.canonical' rel='canonical'/>` satırını (1 adet) `blogger/seo/tema-bas-seo.xml` içeriğiyle değiştir.
   - `if(lang!=='tr'){location.replace(` → `if(lang!=='tr'&&!/bot|crawl|spider|slurp|lighthouse|google|bing|yandex|baidu|facebookexternalhit/i.test(navigator.userAgent)){location.replace(`
     (arama motorları "/" adresinde dile göre yönlendirilmez; Türkçe ana sayfa dizinlenir).
   - `</body>` önüne `blogger/seo/tema-ek-seo.html`, `blogger/simulasyon/tema-ek-simulasyon.html` ve `blogger/yz/tema-ek-yz.html`.
   - Kaydet.
2b. Blogger > Sayfalar > Yeni sayfa: başlık `yapay-zeka`, HTML gövdesi `blogger/yz/sayfa.html` → Yayınla (adres /p/yapay-zeka.html olmalı; sonra başlık "Yapay zekâ" olabilir, adres değişmez).
3. Blogger > Ayarlar > Tarayıcılar ve dizine ekleme > Özel robots.txt: aç, `blogger/seo/robots.txt` içeriği.
4. Search Console (cagataycablog hesabı, blog sahibi): URL ön eki mülkü https://vizus.cagataygulumser.com/ ekle (Blogger sahibi olduğu için kendiliğinden doğrulanır), site haritaları: sitemap.xml, sitemap-pages.xml, https://cagataygulumser.github.io/vizus/blogger/seo/sitemap-vizus.xml.
5. Doğrulama: ana sayfa ve /p/en.html kaynağında hreflang + ld+json; /p/arac.html?lang=de&id=studyo başlığı ve canonical'ı.

## Site adı ve kesin sözler (22 Aralık 2026)

Canlı temada üç değişiklik: `</head>` içine `<!-- vizus-site-adi -->` satırı (tema-bas-seo.xml'in son satırı), ana başlıkta "gereken her araç" → "gereken araçlar", simülasyon ekinde polarize cümlesi (10 dil, tema-ek-simulasyon.html).
Yabancı ana başlıklar ile destek sayfalarındaki reklam yanıtı `kaynak/gelisim/duzeltme.json`'dan, gelisim.js ile eklenir; Blogger sayfalarına elle dokunulmaz.
