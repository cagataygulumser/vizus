# Vizus yazıları (TR + EN)

1. Metni iki dilde baştan sona oku. `yazilar.json`'a yazıyı ekle (`sira` bir artar; `degis` = metinde düzeltilecek yerler, yalnız bir kez geçmeli; `anim_once` = videonun önüne konacağı başlık). Videonun iki dilini izle, `kapak`'a kapak saniyesini yaz.
2. `python3 kaynak/yazilar/uret.py`, sonra `node kaynak/yazilar/dene.js <klasör> <no>`; görüntülere bak.
3. vizus-site'a birleştir (görsel ve video GitHub Pages'ten gelir), Pages'te açıldığını gör.
4. Blogger (blog 4236355803542724952): iki yeni yayın (HTML görünümü, özel kalıcı bağlantı `yazilar.json`'daki adres), sonra `yazilar` ve `articles` sayfalarının gövdesi.
5. Canlıda iki dili ve iki liste sayfasını denetle.

İngilizce yazının adresi `-en.html` ile biter: tema dili buradan anlar (`tema.js`, `tema-dil.js`, `tema-nav-en.html`; canlı temada).
Yayın sırası ve metin dosyası depoda değil, proje dosyalarında.
