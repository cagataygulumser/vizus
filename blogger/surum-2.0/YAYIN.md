# Vizus 2.0 site yayını

Yalnız 2.0 App Store'da yayına girdikten ve kullanıcı yayını onayladıktan sonra yapılır.

## Önceki gün
1. 2.0'dan yeni çekilen görüntüleri yerine koy:
   - Ana sayfa: `img/site20/ekran/<dil>/{pd,antirefle,kalinlik,esel,okunur}.webp` (600x1304). Beşi de varsa "Uygulamadan görüntüler" bölümü kendiliğinden görünür; yoksa bölüm gizli kalır.
   - Araç sayfaları: `img/araclar/<dil>/` (eski görünümdeki görüntüler).
   - Simülasyonlar: studyo-1, studyo-3, gorus-1, iol-1 (960x548).
   - Sonra `python3 kaynak/surum20/ana20.py`.
2. Yasal sayfaların tarihi: `python3 kaynak/surum20/yasal20.py <gün>`; yayın ocağa kalırsa `python3 kaynak/surum20/yasal20.py <gün> ocak`. `{GÜN}` hiçbir dosyada kalmamalı: `grep -l '{GÜN}' blogger/surum-2.0/*.html`.
3. Yenilikler kartında ay "Aralık 2026"; yayın ocağa kalırsa `kaynak/surum20/yenilikler20.py`  içindeki ay düzeltilip yeniden üretilir.

## Yayın günü, sırayla
1. PR `vizus-site` dalına birleşir. Araç sayfaları, ana sayfa, destek ekleri, görünüm ve 13 dilin sürüm notları bununla canlıya geçer (Pages birkaç dakika sürer).
2. Blogger (cagataycablog, /u/2/) > Sayfalar. Her sayfanın HTML'si dosyanın içeriğiyle değiştirilir, bir tuşa basılıp silinir, Güncelle:
   - `arac` ← `blogger/sayfalar/arac.html`
   - `yenilikler`, `whats-new` ← `blogger/surum-2.0/`
   - `gizlilik`, `kosullar`, `privacy`, `terms` ← `blogger/surum-2.0/`
   - 13 dilde `privacy-xx` ve `terms-xx` ← `blogger/surum-2.0/`
3. Temaya dokunulmaz.
4. Android Google Play'de herkese açılınca: `kaynak/gelisim/gelisim.js.in` içindeki `PLAY_URL` doldurulur, `python3 kaynak/gelisim/uret_gelisim.py`. Destek sayfalarındaki "Android sürümü var mı?" yanıtı da o gün değişir.

## Denetim
- 15 dilde ana sayfa, yenilikler, destek, gizlilik; araç sayfalarından studyo, evre, sunum, gozlukyap.
- Telefon 390, iPad 820/1180, bilgisayar 1280; Arapça sağdan sola.

## Geri alma
PR geri alınırsa görünüm ve araç sayfaları eski hâline döner. Blogger sayfalarının eski metni `blogger/sayfalar/` ile `blogger/surum-1.5/` altındadır.
