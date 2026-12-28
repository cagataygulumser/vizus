"""Kullanım Kılavuzu sayfası (yalnız Türkçe): blogger/gelisim/kullanim-kilavuzu/tr.html, Blogger gövdesi ve Türkçe ana sayfadaki kart.
Belgeler sayfanın içindeki okuyucuda açılır: blogger/gelisim/kilavuz.js (kilavuz.js.in + okuyucu.css; sayfa görselleri sayfalar.py).
Tekrar çalıştırmak zararsızdır; ana20.py çalışırsa ardından yeniden çalıştırılır. PDF ve görseller kilavuz/ altında; PDF yenilenince ad değişmez.
2.1 App Store'da yayımlanınca NOT metni kısaltılır. Destek, Araçlar ve alt bilgi bağlantıları kaynak/gelisim/gelisim.js.in içindedir."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = 'https://cagataygulumser.github.io/vizus/kilavuz/'
SAYFA = '/p/kullanim-kilavuzu.html'
NOT = "Bazı ekranlar yakında gelecek Vizus 2.1 sürümündendir. Müşteri adları ve reçeteler örnektir."
def boy(ad):
    n = os.path.getsize(os.path.join(R, 'kilavuz', ad)) / 1e6
    return f'{max(1, round(n))} MB'
def img(ad, alt='', ek=' loading="lazy"'): return f'<img src="{P}gorsel/{ad}.webp" alt="{alt}" width="900" height="1273"{ek}>'
CSS = ('.v2 .kv-bas{padding-bottom:0!important}.v2 .kv-bas h1{font-size:clamp(38px,6vw,68px)}.v2 .kv-bas .buyuk-yazi{margin:14px 0 0}'
 '.v2 .kv-iki{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}'
 '.v2 .kv-k{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:clamp(18px,2.4vw,30px);align-items:center;padding:clamp(18px,2.4vw,30px)}'
 '.kv-kp{display:block;line-height:0;border-radius:12px;overflow:hidden;border:1px solid var(--cizgi);box-shadow:0 18px 34px -24px rgba(19,41,88,.55)}.kv-kp img{width:100%;height:auto;display:block}'
 '.v2 .kv-k h2{font-size:clamp(23px,2.5vw,30px)}.v2 .kv-k p{margin:8px 0 0;font-size:16px}.v2 .kv-k .kv-boy{color:var(--soluk);font-size:14px;margin-top:6px}'
 '.kv-d{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.kv-inler{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}@media(max-width:640px){.v2 .kv-inler .kv-in{width:100%}}.v2 .kv-d a{margin:0;display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:14px;background:var(--mavi-zemin);color:var(--mavi);font:700 16px/1 var(--govde);text-decoration:none}.v2 .kv-d a:hover{background:#cfe3fd}.v2 .kv-bas+section a:focus-visible,.v2 .kv-o a:focus-visible{outline:3px solid #FFD60A;outline-offset:2px}'
 '.v2 .kv-not{margin:16px 0 0}.v2 .kv-o h2{font-size:clamp(24px,3vw,34px);margin-bottom:18px}'
 '.kv-s{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.v2 .kv-s a{color:var(--lacivert);font-weight:600;font-size:15px;line-height:1.35;text-decoration:none}.v2 .kv-s a:hover{color:var(--mavi)}.kv-s .kv-kp{margin-bottom:10px}'
 '@media(max-width:980px){.v2 .kv-k{grid-template-columns:112px minmax(0,1fr);gap:16px;align-items:start;align-content:space-between}.v2 .kv-k .kv-d{grid-column:1/-1;margin-top:0}.v2 .kv-k>div{display:contents}.kv-d>*{flex:1}}'
 '@media(max-width:640px){.v2 .kv-iki{grid-template-columns:minmax(0,1fr);gap:14px}.v2 .kv-o{padding-inline:0!important}.v2 .kv-o h2{padding-inline:20px}.kv-s{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding:0 20px 10px;scrollbar-width:none}.kv-s::-webkit-scrollbar{display:none}.kv-s a{flex:0 0 66%;scroll-snap-align:center}}')
# ortak indirme düğmesi (kılavuz sayfası ve ana sayfa kartı); işi kilavuz.js görür
DCSS = ('.v2 .kv-in{box-sizing:border-box;border:0;cursor:pointer;margin:0;display:inline-flex;align-items:center;gap:12px;min-height:56px;padding:8px 22px 8px 18px;border-radius:14px;background:#0A5FD1;color:#fff;font:700 17px/1.2 var(--govde);text-align:start;-webkit-tap-highlight-color:transparent}.v2 .kv-in:hover{background:#084FB0}.v2 .kv-in svg{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}'
 '.v2 .kv-in b{display:block;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}.v2 .kv-in small{display:block;font-size:13px;font-weight:500;margin-top:2px;white-space:nowrap}.v2 .kv-in.sade{background:var(--mavi-zemin);color:var(--mavi)}.v2 .kv-in.sade:hover{background:#cfe3fd}.v2 .kv-in:focus-visible{outline:3px solid #FFD60A;outline-offset:2px}.v2 .kv-in[disabled]{cursor:default}')
def indir(k, yazi, alt, sade=''):
    return (f'<button type="button" class="kv-in{sade}" data-indir="{k}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg><span><b>{yazi}</b><small>{alt}</small></span></button>')
def kart(gor, ad, sayfa, metin, pdf, k, adr):
    return (f'<div class="kart kv-k"><a class="kv-kp" href="#{adr}" tabindex="-1" aria-hidden="true">{img(gor, "", "")}</a><div><div class="kv-y"><h2>{ad}</h2><p class="kv-boy">{sayfa} sayfa</p><p>{metin}</p></div>'
            f'<div class="kv-d"><a href="#{adr}" aria-label="{ad}: sitede okuyun">Sitede okuyun</a></div></div></div>')
K, H = 'vizus-kullanim-kilavuzu.pdf', 'vizus-hizli-baslangic.pdf'
ORNEK = [('icindekiler', 'icindekiler', 'İçindekiler'), ('cam-gosterim-studyosu', 'cam-gosterim-studyosu', 'Cam Gösterim Stüdyosu'), ('gozluk-cami-simulatoru', 'gozluk-cami-simulatoru', 'Gözlük Camı Simülatörü'), ('optik-hesaplayici', 'optik-hesaplayici', 'Optik Hesaplayıcı')]
g = (f'<style>{CSS}{DCSS}</style><div class="v2"><section class="kv-bas"><h1>Kullanım Kılavuzu</h1><p class="buyuk-yazi">Optik mağazalar ve optisyenler için. Her araç, adım adım.</p><div class="kv-inler">'
     + indir('k', 'Kılavuzu indir', f'PDF, 53 sayfa, {boy(K)}') + indir('h', 'Hızlı başlangıcı indir', f'PDF, 2 sayfa, {boy(H)}', ' sade') + '</div></section>'
     '<section><div class="kv-iki">'
     + kart('kapak', 'Kullanım Kılavuzu', 53, 'Her aracın ekranı, ne işe yaradığı ve adımları.', K, 'k', 'kilavuz')
     + kart('hizli-baslangic', 'Hızlı başlangıç', 2, 'Uygulamayı indirin, düzeninizi seçin, mağazanızı tanıtın.', H, 'h', 'hizli-baslangic')
     + f'</div><p class="kucuk kv-not">{NOT}</p></section>'
     '<section class="kv-o"><h2>Kılavuzdan sayfalar</h2><div class="kv-s">'
     + ''.join(f'<a href="#{n}"><span class="kv-kp">{img(a)}</span>{t}</a>' for a, n, t in ORNEK)
     + '</div></section></div>\n')
def yaz(y, t):
    y = os.path.join(R, 'blogger/gelisim', y); os.makedirs(os.path.dirname(y), exist_ok=True); open(y, 'w', encoding='utf-8').write(t)
yaz('kullanim-kilavuzu/tr.html', g); yaz('sayfa-kullanim-kilavuzu.html', f'<div id="vizus-gelisim"><div class="sayfa-govde">{g}</div></div>\n')

# Türkçe ana sayfa: "Vizus'u nasıl kullanacaksınız?" bölümünden sonra kart
B, S = '<!--kilavuz-->', '<!--/kilavuz-->'
ACSS = ('.v2 section.kv-ana{padding-top:0!important}.v2 .kv-ak{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px clamp(24px,5vw,64px);align-items:center;padding:0 clamp(22px,4.5vw,56px);overflow:hidden;transition:border-color .2s}.v2 .kv-ak:hover{border-color:var(--mavi)}.v2 .kv-ak .bagla::before{content:"";position:absolute;inset:0;border-radius:inherit}.v2 .kv-ak .bagla:focus-visible{outline:3px solid #FFD60A;outline-offset:2px}.v2 .kv-ak .kv-in{position:relative;z-index:1}.kv-ad{display:flex;flex-wrap:wrap;align-items:center;gap:10px 24px}'
 '.kv-ak>div{padding:28px 0}.v2 .kv-ak h2{font-size:clamp(25px,3vw,36px)}.v2 .kv-ak p{margin:10px 0 16px}.v2 .kv-ak .bagla{color:var(--mavi);font-weight:700;font-size:16px;display:inline-flex;align-items:center;gap:7px;min-height:44px;text-decoration:none}.kv-ak .bagla::after{content:"";width:8px;height:8px;border:solid currentColor;border-width:2.4px 2.4px 0 0;transform:rotate(45deg)}'
 '.kv-yg{display:flex;align-self:end;padding-top:26px;height:250px;box-sizing:border-box}.kv-yg img{width:190px;height:auto;align-self:flex-start;border-radius:10px 10px 0 0;border:1px solid var(--cizgi);box-shadow:0 14px 34px -18px rgba(19,41,88,.5);background:#fff}.kv-yg img+img{margin:26px 0 0 -56px}'
 '@media(max-width:760px){.v2 .kv-ak{grid-template-columns:minmax(0,1fr) 104px;gap:14px;padding:0 0 0 20px}.kv-ak>div{padding:20px 0}.v2 .kv-ak h2{font-size:22px}.v2 .kv-ak p{font-size:16px;margin:6px 0 14px}.v2 .kv-ak .kv-in{padding:8px 16px 8px 14px;gap:10px;font-size:16px}.kv-yg{height:100%;min-height:150px;padding-top:24px}.kv-yg img{width:150px;max-width:none;border-radius:10px 0 0 0}.kv-yg img+img{display:none}}')
y = os.path.join(R, 'blogger/gelisim/ana/tr.html'); t = open(y, encoding='utf-8').read()
t = re.sub(re.escape(B) + '.*?' + re.escape(S), '', t, flags=re.S)
i = t.index('</section>', t.index('class="kart kim2"')) + len('</section>')
span = lambda a: img(a)
t = t[:i] + (f'{B}<style>{ACSS}{DCSS}</style><section class="kv-ana"><div class="kart kv-ak"><div><h2>Kullanım Kılavuzu</h2><p>Optisyenler için araçlar ekran ekran, adım adım. İki sayfalık hızlı başlangıç da burada.</p><div class="kv-ad">{indir("k", "Kılavuzu indir", "PDF, " + boy(K))}<a class="bagla" href="{SAYFA}">Kılavuza bakın</a></div></div>'
     f'<span class="kv-yg" aria-hidden="true">{span("kapak")}{span("cam-gosterim-studyosu")}</span></div></section>{S}') + t[i:]
# açılıştaki kısa bağlantı (telefonda ilk ekranda görünür)
B2, S2 = '<!--kv-bag-->', '<!--/kv-bag-->'; t = re.sub(re.escape(B2) + '.*?' + re.escape(S2), '', t, flags=re.S)
j = t.index('<!--/at-bag-->') + len('<!--/at-bag-->'); assert j < t.index('class="tut"')
t = t[:j] + f'{B2}<style>.v2 a.kv-bag{{display:flex;align-items:center;min-height:44px;width:max-content;max-width:100%;color:var(--mavi);font-weight:700;font-size:15px;text-decoration:underline;text-underline-offset:4px}}</style><a class="kv-bag" href="{SAYFA}">Kullanım Kılavuzu</a>{S2}' + t[j:]
open(y, 'w', encoding='utf-8').write(t); css = re.sub(r'\s*\n\s*', '', open(os.path.join(R, 'kaynak/kilavuz/okuyucu.css'), encoding='utf-8').read())
js = open(os.path.join(R, 'kaynak/kilavuz/kilavuz.js.in'), encoding='utf-8').read()
srm = json.load(open(os.path.join(R, 'kilavuz/okur/icerik.json'), encoding='utf-8'))['s']
js = js.replace('@@BOY_K@@', boy(K)).replace('@@BOY_H@@', boy(H))
yaz('kilavuz.js', js.replace('@@CSS@@', json.dumps(css, ensure_ascii=False)).replace('@@SRM@@', json.dumps(srm))); print('tamam')
