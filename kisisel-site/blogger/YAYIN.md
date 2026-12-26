# cagataygulumser.com yeni görünüm: yayın adımları (yalnız kullanıcı "yayınla" deyince)
Blogger: /u/2/, blogId 9042667599281512088. Şablon: depo dalı claude/project-thread-x8tq90, kisisel-site/blogger/tema.xml (kayıt 0bfae64). Kaynaklar jsDelivr'de 1899190 kaydına sabit.
1. Yedek: Tema > Yedekle (kullanıcının Mac'ine iner). Eski tema 521.748 karakter, SHA-256 başı acdc5e8ba011c41c. Eski sayfalar: yedek/{hakknda,vizus,video}-once.json (281 sayfa: c/P.json).
2. Yeni iki sayfa: önce ASCII başlıkla aç (araclar, is-birligi), adres /p/araclar.html ve /p/is-birligi.html olsun, sonra başlığı düzelt. İçerik sayfalar/.
3. Temayı kaydet, hemen ana sayfa + 1 yazı + 1 araç + /search + olmayan adres dene (200/404).
4. hakknda, vizus, video sayfalarının içeriğini sayfalar/ ile değiştir.
5. Telefon ve bilgisayarda canlı denetim. Sorun olursa eski temayı geri yükle.
Not: Işın Laboratuvarı ("Serbest tezgâh") ve Optik Sözlük'te yasak "tezgâh", Optik Sözlük'te "montaj haçı" geçiyor; ayrı düzeltilecek.
Blogger dersi: yeni düzen temada Blog1'in görünmesi için b:section showaddelement='yes', widget-settings ve main includable var='top' olmalı; yoksa bölüm boş ("no-items") kalır.

## Son durum: 24 Aralık 2026, CANLIDA
- Yeni görünüm yayında. Kaynak: depo dalı `claude/project-thread-x8tq90`, `kisisel-site/blogger/tema.xml` (d7a36e8).
- Sitede 25 küçük araç kaldı. Kalkan 80 sayfanın adresi ve eski içeriği duruyor; şablon yerine Vizus kartı gösteriyor. Liste `arac.py` içinde (KALAN, GIDEN, YON).
- Bir aracı geri açmak: `arac.py` içindeki GIDEN'den satırı çıkar, `kur.py` ile kur, temayı kaydet.
- Eski görünüme dönmek: eski tema dosyası Mac'e indirildi (inişi doğrulanmadı); tam kopyası Chrome'da www.blogger.com yerel deposunda `cg_eski_tema_20261224`. Eski sayfa içerikleri `yedek/` klasöründe.
- 25 Ara: araç ve rehber içleri yayında, şablon c1e835d0; geri dönüş df734493
- 26 Ara 16:35: konu rehberi sayfaları (11 adet, /p/gozluk ... /p/goz-sagligi), yeni Hakkımda ve telefonda ilk ekran + ince çerez kutusu CANLIDA. Kaynak konu/ (kur_konu.py), şablon depo dalı claude/project-thread-4q1ug7 kisisel-site/blogger/tema.xml. Geri dönüş: konu/tema-onceki.xml; ayrıca Chrome www.blogger.com yerel deposunda `cg_tema_onceki_20261226` (şablon) ve `cg_hakkimda_onceki_20261226` (eski Hakkımda içeriği). Yayından sonra doğrulama: konu/canli.js.
- Yükleme yöntemi: Blogger düzenleyicisinde (HTML görünümü, CodeMirror) içerik depo dalından raw.githubusercontent.com ile çekilip `cm.setValue()` ile konur, başlık elle yazılır. Arama açıklaması en çok 150 karakter. Blogger şablonu kaydederken öznitelik sırasını değiştirir ve hazır kalıpları ekler; karşılaştırma b:skin ve betik içeriği üzerinden yapılır.
- 26 Ara 17:15: 54 rehber yazısının kapağı sade tarza geçti (13 nesne, kaynak kapak/: oge.html + oge.js çizer, kapak.py kapağı kurar, esleme.json yazı-nesne-eski kapak). Kapaklar jsDelivr'de depo 2c9d6bdc; yazı dizini ve şablondaki sabit sürüm 478af315 (eski 760c89d2). Eski kapak adresleri esleme.json "eski" alanında ve Chrome yerel deposunda cg_kapak_yedek_20261226; önceki şablon cg_tema_onceki_20261226b. Yeni rehber yazısına kapak: kapak/<nesne>.webp adresini yazının ilk görseli yap, yazilar.json'a ekle. Haber kapakları (202) ve videolu yazılar değişmedi.
- 26 Ara 18:55: 202 haber kapağı da sade tarza geçti (kullanıcı 17:09'da kartla onayladı). Eşleme kapak/esleme-haber.json (yazı, nesne, eski kapak adresi). Yazı dizini ve şablondaki sabit sürüm artık 39082690 (önceki 478af315, şablon yedeği cg_tema_onceki_20261226c). Hızlı yol: Blogger sekmesinde yazı düzenleyicisini aynı alan adında iframe içinde açıp CodeMirror.setValue + Güncelle düğmesine fare olayları göndermek çalışıyor (yazı başına 7 sn); sekme arka planda kalınca yavaşlar, 40 saniyelik bekleme çağrılarıyla uyanık tutulur. Videolu 138 yazı ve 4 başka görselli yazı değişmedi.
