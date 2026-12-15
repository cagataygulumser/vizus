# vizus.cagataygulumser.com

Vizus uygulamasının tanıtım sitesi (Türkçe ve İngilizce; açılış sayfası 15 dilde). Site Blogger'da barınır; bu dal görselleri (GitHub Pages: cagataygulumser.github.io/vizus/) ve üretim betiğini tutar.

- `blogger/tema.xml`: Blogger teması (ana sayfa, üst ve alt bölüm, stil).
- `blogger/sayfalar/*.html`: her Blogger sayfasının gövdesi; dosya adı sayfanın adresidir (`/p/<ad>.html`).

- Sayfalar `kaynak/uret.py` ile üretilir; araç listesi, yasal metinler ve sürüm notları uygulamanın kaynak dosyalarından okunur.
- Üretmek için: `VIZUS_KAYNAK=<uygulama kaynak klasörü> python3 kaynak/uret.py` (çıktı klasörü betikteki `CIKTI` ile ayarlanır).
- Kitap satışa açıldığında betikte `KITAP_YAYINDA = True` yapıp yeniden üretin.
- `main` dalı eski web sürümünü (app.cagataygulumser.com) barındırır; bu dal ondan bağımsızdır.
