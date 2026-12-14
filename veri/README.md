# Vizus veri dosyaları

Uygulama bu klasördeki dosyaları günde en fazla bir kez indirir ve bir sonraki açılışta kullanır.

- `rehberverisi-hamoptik.txt`: optik mağazalar
- `rehberverisi-hamgoz.txt`: göz sağlığı merkezleri

Biçim: il satırı `@il¦plaka¦boylam¦enlem`, kayıt satırı `ad¦ilçe¦tür¦adres¦telefon¦web`.
Uygulama yalnızca en az 70 il başlığı ve 100 kayıt satırı olan dosyayı kabul eder.

## Güvenlik

- Formdan gelen başvurular kendiliğinden eklenmez; her biri kontrol edilip elle eklenir ve `DEGISIKLIKLER.md`'ye yazılır.
- Her gönderimde GitHub Actions `denetle.py`'yi çalıştırır: biçim, plaka, koordinat, telefon ve web biçimi, yinelenen kayıt, kayıt sayısında %5'ten fazla düşüş.
- Uygulama da indirdiği dosyayı reddeder: tek bir bozuk satır varsa ya da uygulamayla gelen veriden daha az il veya %5'ten fazla eksik kayıt içeriyorsa eski veri kullanılır.
- Her değişiklik GitHub'daki geçmişte satır satır görülebilir ve geri alınabilir.
