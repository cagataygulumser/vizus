# Vizus veri dosyaları

Uygulama bu klasördeki dosyaları günde en fazla bir kez indirir ve bir sonraki açılışta kullanır.

- `rehberverisi-hamoptik.txt`: optik mağazalar
- `rehberverisi-hamgoz.txt`: göz sağlığı merkezleri

Biçim: il satırı `@il¦plaka¦boylam¦enlem`, kayıt satırı `ad¦ilçe¦tür¦adres¦telefon¦web`.
Uygulama yalnızca en az 70 il başlığı ve 100 kayıt satırı olan dosyayı kabul eder.
