"""Ana sayfadaki göz hekimi sözü (15 dil). python3 ekle.py → blogger/gelisim/ana/<dil>.html, img/site20/goz-dibi.webp
Söz gerçek bir göz hekiminin yazılı mesajından, Türkçesi AYNEN alındı (31 Aralık 2026); değiştirilmez, kısaltılmaz. Hekim isimsizdir. İmzadaki şehri
Çağatay Bey istedi (31 Aralık 2026); ad, kurum ya da başka ayrıntı eklenmez. Çeviriler anlamı birebir taşır. Kaldırmak: python3 ekle.py sil
Görsel: uygulamanın güncel sağlıklı göz dibi çizimi (bilgisayar çizimi, fotoğraf değil). Yenilemek: python3 ekle.py gorsel <1600 px PNG>. Tekrar çalıştırmak zararsızdır; ana20.py çalışırsa ardından yeniden çalıştırılır."""
import os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SOZ = {
 'tr': ('Bugüne kadar gördüğüm en başarılı oftalmoloji simülasyon uygulamalarından biri diyebilirim.', 'Bir göz hekimi, Tekirdağ'),
 'en': ('I can say it is one of the most successful ophthalmology simulation apps I have seen so far.', 'An ophthalmologist, Tekirdağ'),
 'es': ('Puedo decir que es una de las aplicaciones de simulación oftalmológica más logradas que he visto hasta ahora.', 'Especialista en oftalmología, Tekirdağ'),
 'de': ('Ich kann sagen, dass es eine der gelungensten Simulations-Apps für die Augenheilkunde ist, die ich bisher gesehen habe.', 'Augenarzt/-ärztin aus Tekirdağ'),
 'pt': ('Posso dizer que é um dos aplicativos de simulação em oftalmologia mais bem-sucedidos que já vi até hoje.', 'Especialista em oftalmologia, Tekirdağ'),
 'it': ('Posso dire che è una delle app di simulazione oftalmologica più riuscite che abbia visto finora.', 'Specialista in oftalmologia, Tekirdağ'),
 'ar': ('أستطيع أن أقول إنه من أنجح تطبيقات المحاكاة في طب العيون التي رأيتها حتى اليوم.', 'طبيب عيون من تكيرداغ'),
 'az': ('Bu günə qədər gördüyüm ən uğurlu oftalmologiya simulyasiya tətbiqlərindən biri deyə bilərəm.', 'Bir göz həkimi, Tekirdağ'),
 'fr': ('Je peux dire que c’est l’une des applications de simulation en ophtalmologie les plus réussies que j’aie vues jusqu’à présent.', 'Ophtalmologiste à Tekirdağ'),
 'zh': ('可以说，这是我迄今为止见过的最成功的眼科模拟应用之一。', '一位眼科医生，泰基尔达'),
 'ja': ('これまでに見た眼科シミュレーションアプリの中で、最もよくできたものの一つと言えます。', 'ある眼科医、テキルダー'),
 'ko': ('지금까지 본 안과 시뮬레이션 앱 가운데 가장 성공적인 앱 중 하나라고 말할 수 있습니다.', '테키르다의 한 안과 의사'),
 'id': ('Bisa saya katakan, ini salah satu aplikasi simulasi oftalmologi paling berhasil yang pernah saya lihat sejauh ini.', 'Seorang dokter mata, Tekirdağ'),
 'ms': ('Boleh saya katakan, ini antara aplikasi simulasi oftalmologi paling berjaya yang pernah saya lihat setakat ini.', 'Seorang doktor mata, Tekirdağ'),
 'hi': ('कह सकते हैं कि यह अब तक मेरे देखे सबसे सफल नेत्र विज्ञान सिमुलेशन ऐप्स में से एक है।', 'एक नेत्र रोग विशेषज्ञ, तेकिरदाग'),
}
CSS = ('.v2 .soz{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(24px,5vw,72px);align-items:center;margin:0;padding:clamp(34px,5.6vw,72px) clamp(26px,5.6vw,76px);background:linear-gradient(135deg,#fff 35%,#E6F1FF)}'
 '.v2 .soz svg{display:block;width:clamp(38px,4.4vw,54px);height:auto;fill:var(--mavi);margin-bottom:clamp(16px,2vw,24px)}[dir=rtl] .v2 .soz svg{transform:scaleX(-1)}'
 '.v2 .soz blockquote{margin:0;padding:0;border:0;background:none;font:700 clamp(23px,2.9vw,36px)/1.32 var(--baslik);letter-spacing:-.018em;color:var(--lacivert);text-wrap:pretty}:is([lang=ar],[lang=hi],[dir=rtl]) .v2 .soz blockquote{letter-spacing:0;line-height:1.5}'
 '.v2 .soz figcaption{margin-top:clamp(18px,2.2vw,28px);display:flex;align-items:center;gap:12px;color:var(--soluk);font-weight:600;font-size:clamp(16px,1.5vw,18px)}.v2 .soz figcaption::before{content:"";width:28px;height:3px;border-radius:2px;background:var(--mavi)}'
 '.v2 .soz img{display:block;width:100%;max-width:360px;height:auto;margin:0 auto;border-radius:50%;filter:drop-shadow(0 22px 26px rgba(19,41,88,.2))}'
 '@media(max-width:640px){.v2 .soz{grid-template-columns:minmax(0,1fr);gap:28px}.v2 .soz img{max-width:230px;order:-1;margin:0}}')
B, S = '<!--soz-->', '<!--/soz-->'
def gorsel(kaynak):
    """1600 px saydam PNG'den: çerçevesiz, kenarı hafif yumuşak daire."""
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.open(kaynak).convert('RGBA'); im = im.crop(im.getchannel('A').getbbox()).resize((900, 900), Image.LANCZOS)
    m = Image.new('L', (900, 900)); ImageDraw.Draw(m).ellipse((9, 9, 890, 890), fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(3.5))); im.save(os.path.join(R, 'img/site20/goz-dibi.webp'), quality=84, method=6)
def bolum(d):
    s, k = SOZ[d]
    return (f'{B}<style>{CSS}</style><section><figure class="kart soz"><div><svg viewBox="0 0 48 36" aria-hidden="true"><path d="M0 24C0 10 7 2 20 0l1.500 4.500C14 6.500 10.500 10 10 15h1a10.500 10.500 0 1 1-11 10.500zM26 24C26 10 33 2 46 0l1.500 4.500C40 6.500 36.500 10 36 15h1a10.500 10.500 0 1 1-11 10.500z"/></svg>'
            f'<blockquote>{s}</blockquote><figcaption>{k}</figcaption></div><img src="https://cagataygulumser.github.io/vizus/img/site20/goz-dibi.webp" alt="" width="900" height="900" loading="lazy"></figure></section>{S}\n')
if __name__ == '__main__':
    sil = sys.argv[1:] == ['sil']
    if sys.argv[1:2] == ['gorsel']: gorsel(sys.argv[2])
    for d in SOZ:
        y = os.path.join(R, f'blogger/gelisim/ana/{d}.html'); t = open(y, encoding='utf-8').read()
        if B in t: i, j = t.index(B), t.index(S) + len(S) + 1; t = t[:i] + t[j:]
        if not sil: i = t.index('<section class="konu">'); t = t[:i] + bolum(d) + t[i:]
        open(y, 'w', encoding='utf-8').write(t)
