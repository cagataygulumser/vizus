# Vizus yazıları (TR + EN)

1. Metni iki dilde baştan sona oku. `yazilar.json`'a yazıyı ekle (`sira` bir artar; `degis` = metinde düzeltilecek yerler, yalnız bir kez geçmeli; `anim_once` = videonun önüne konacağı başlık). Videonun iki dilini izle, `kapak`'a kapak saniyesini yaz.
2. `python3 kaynak/yazilar/uret.py`, sonra `node kaynak/yazilar/dene.js <klasör> <no>`; görüntülere bak.
3. vizus-site'a birleştir (görsel ve video GitHub Pages'ten gelir), Pages'te açıldığını gör.
4. Blogger (blog 4236355803542724952): iki yeni yayın (HTML görünümü, adres aşağıdaki yolla), sonra `yazilar` ve `articles` sayfalarının gövdesi.
5. Canlıda iki dili ve iki liste sayfasını denetle.

İngilizce yazının adresi `-en.html` ile biter: tema dili buradan anlar (`tema.js`, `tema-dil.js`, `tema-nav-en.html`; canlı temada).
Yayın sırası ve metin dosyası depoda değil, proje dosyalarında.

**Adres:** Blogger'da "Özel Kalıcı Bağlantı" kaydedilmiyor (1 Ocak 2027: üç denemede de `blog-post_NN` çıktı) ve yayınlanan yazının adresi sonradan değişmiyor. Yol: yeni yayında ÖNCE başlığa adresi boşluklu yaz (`gozluk recetesi nasil okunur`), gövdeyi koy, Kalıcı Bağlantı bölümünde otomatik adresin doğru olduğunu gör, yayınla; sonra gerçek başlığı yazıp Güncelle. Adresi `/feeds/posts/default?alt=json` ile denetle. Yanlış adresli kopya taslağa döndürülür.

**Kapaklar:** `kapak.py` her konu için yazısız 3B sahne çizer (Blender, `pip install bpy`; bir kapak yaklaşık 1,5 dakika). Yeni yazı: `kapak.py`'ye konunun sahnesini ekle (adı = `yazilar.json` → `kapak_ad`, iki dilde `kapak_alt`), `TASLAK=1` ile bak, sonra tam çiz. Çizimdeki optik bilgi hesapla kurulur. Sahnesi olmayan yazıya `genel` kapağı konur. Görselde yazı yoktur, bütün dillerde aynısı kullanılır. Liste sayfası büyük kartı, konu süzgecini ve okuma süresini kendisi kurar. 2026'daki 11 yazı `eski_tr` listesindedir.

Yazının ilk görseli kapaktır: `src` JPG (paylaşım önizlemesi bunu kullanır), ekranda `srcset` ile WebP iner. Kapağın önüne başka görsel koyma.
