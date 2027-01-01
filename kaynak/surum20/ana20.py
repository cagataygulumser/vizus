"""Ana sayfanın 2.0 gövdesi (main#icerik içeriği). python3 ana20.py [dil…] → blogger/gelisim/ana/<dil>.html
Metinlerin çoğu uygulamadan (15 dil); siteye özel metinler SITE sözlüğünde."""
import json, os, re, sys
from html import escape as h
from ortak20 import K, Y, DIL, yaz
from acilis import ZEMIN, sahne
P = 'https://cagataygulumser.github.io/vizus/'
L = json.load(open(os.path.join(K, 'kaynak/araclar/liste.json'), encoding='utf-8'))
sys.path[:0] = [os.path.join(K, 'kaynak/gelisim')]
from metin import M
O = lambda y: json.load(open(os.path.join(K, y), encoding='utf-8'))
APP, SIM = O('kaynak/gelisim/app.json'), O('kaynak/simulasyon/metin.json'); ETK = O('kaynak/araclar/etiket.json')
SON = {'tr': 'Vizus’u ücretsiz indirin', 'en': 'Download Vizus for free', 'es': 'Descarga Vizus gratis', 'de': 'Vizus kostenlos laden', 'pt': 'Baixe o Vizus grátis', 'it': 'Scarica Vizus gratis',
       'ar': 'نزّل Vizus مجانًا', 'az': 'Vizus-u pulsuz yükləyin', 'fr': 'Téléchargez Vizus gratuitement', 'zh': '免费下载 Vizus', 'ja': 'Vizusを無料でダウンロード', 'ko': 'Vizus 무료 다운로드',
       'id': 'Unduh Vizus gratis', 'ms': 'Muat turun Vizus secara percuma', 'hi': 'Vizus मुफ़्त डाउनलोड करें'}
FIYAT = {'tr': ('₺599', '₺5.999,99'), 'en': ('US $19.99', 'US $199.99')}  # öbür dillerde mağaza gösterir
SIMK = [('studyo-1', 'studyo', 0, None), ('studyo-3', 'studyo', 3, None), ('gorus-1', 'gorus', 1, 'Ben Garratt'), ('simulator-2', 'simulator', 7, '')]
EKRAN = {'01': 'studyo', '02': 'studyo', '03': 'pdolcer', '04': 'atlas3b', '05': 'studyo', '06': 'esel', '07': 'kitap', '08': 'gozlukyap', '09': 'okuyucular', '10': 'studyo'}  # 2.0 mağaza görselleri, img/site20/ekran/<dil>/NN.webp
def site(d):
    """Siteye özgü metinler: uygulama + hesap/okul metinleri + yayındaki sayfanın kendi cümleleri."""
    t = open(os.path.join(K, 'kaynak/surum20/ana-tr-1.5.html' if d == 'tr' else f'blogger/surum-1.5/{d}.html'), encoding='utf-8').read()
    def al(sinif, etiket):
        m = re.search(rf"""<section class=['"]{sinif}['"].*?</section>""", t, re.S).group(0)
        return re.sub('<[^>]+>', '', re.search(etiket, m, re.S).group(1)).strip()
    p = lambda c: rf"""<p class=['"]{c}['"]>(.*?)</p>"""
    y = lambda k: h(Y(k, d), quote=False); m, a, s = M[d], {k: h(str(v), quote=False) for k, v in APP[d].items()}, SIM[d]; f = FIYAT.get(d, ('', ''))
    bes = y('Günde %lld tur').replace('%lld', '5')
    fc = Y("Vizus PRO yıllık, kendiliğinden yenilenen bir aboneliktir. Açtığı özellikler ve güncel fiyat, satın almadan önce PRO ekranında gösterilir. PRO olmadan seçkin araçların çoğu günde iki kez denenebilir. Meslek oyunlarında PRO olmadan günde toplam beş tur oynanabilir; bu sayı değişebilir.\n\nÖdeme Apple hesabınızdan alınır. Abonelik, dönem bitmeden en az 24 saat önce iptal edilmezse yenilenir. Fiyat değişirse Apple sizi önceden bilgilendirir. Aboneliği Apple hesabı ayarlarından yönetir ve iptal edersiniz; iptal ettiğinizde PRO dönem sonuna kadar açık kalır. İade talepleri Apple'a yapılır. Satıcı: Seviye Gülümser, vizus@cagataygulumser.com. Tüketici olarak yasadan doğan haklarınız saklıdır.", d)
    q = '' if d == 'tr' else f'?lang={d}'
    return dict(yeni=y('Yeni'), haber='Vizus 2.0', not_=al('vitrin', p('not')), and_=m['and_'], slogan=a['slogan'],
        kim=y("Vizus'u nasıl kullanacaksınız?"), y_b=m['y15'].replace('1.5', '2.0'), y_t=y('Baştan sona yenilenen görünüm'), y_h=y('Yenilikler'),
        e_b=al('ekranlar', '<h2>(.*?)</h2>'), s_b=s['baslik'], s_t=s['not'],
        k_b=ETK[d]['liste_b'], k_h=ETK[d]['tum'], k_t=ETK[d]['liste_alt'], v_b=m['vid'], v_t=m['ses'],
        p_t=al('pro-b', p('giris')), p_y=(y('Yıllık abonelik'), '', f[0]), p_o=(y('Ömür boyu PRO'), y('Tek ödeme, abonelik yok'), f[1]),
        p_n=re.split(r'(?<=[.。।])\s*', fc)[1], p_l=a['proarac'], t_u=a['ucretsiz'],
        t=[(m['ucr'], 1, 1), (a['proarac'], a['gunde'], a['sinirsiz']), (y('Meslek oyunları'), bes, a['sinirsiz'])] + [(a[k], a['gunde'] if k == 'kumanda' else 0, 1) for k in ('defter', 'kumanda', 'marka', 'kaydet', 'reklamsiz')],
        b_b=y('Optisyenlik 101'), b_t=y('Optisyenlik 101 baştan sona yeniden tasarlandı. Konudan ilgili araca, araçtan ilgili konuya geçin.') if d == 'tr' else al('kitap-t', p('giris')), b_2=m['oku'],
        u=[(a['hesap'], m['hes'], a['hesap'], '/p/hesap.html' + q), (m['ok'][0], m['ok'][2], m['ok'][0], '/p/okullar.html' + q),
           (al('gizli', '<h2>(.*?)</h2>'), al('gizli', p('giris')), y('Gizlilik politikası'), '/p/gizlilik.html' if d == 'tr' else '/p/privacy.html' if d == 'en' else f'/p/privacy-{d}.html')],
        son=SON[d], yen='/p/yenilikler.html' if d == 'tr' else '/p/whats-new.html' + ('' if d == 'en' else q), kitap='/p/kitap.html' if d == 'tr' else '/p/book.html' + ('' if d == 'en' else q), oku='/p/kitap-oku.html' + q,
        sim=[(g, j, s['k'][i], s['ai'] if f_ is None else f"{s['foto']}{'：' if d in ('zh', 'ja') else ': '}{f_} / Unsplash" if f_ else '') for g, j, i, f_ in SIMK],
        rozet=('black-tr-tr.svg', 'https://apps.apple.com/tr/app/id6839302205', 'App Store’dan indirin') if d == 'tr' else ('black-en-us.svg', 'https://apps.apple.com/app/id6839302205', 'Download on the App Store'))
KIM = [('gozluk2', 'Optisyenim', 'Mağazada gösterim, ölçü, atölye, eğitim', 'magaza'), ('gozon', 'Göz doktoruyum', 'Muayene, şaşılık, katarakt ve retina, kodlama', 'muayene'),
       ('esel', 'Kendim için', 'Göz testleri, gözlük ve lens bilgisi, yakınımdaki optik ve göz merkezleri', 'test')]
KONU = [('kaplama', 'Mağazada', 'Anlat ve göster', 'Cam Gösterim Stüdyosu ve Gözlük Camı Simülatörü ile inceltmeyi, kaplamayı ve tasarım farkını müşterinin gözü önünde gösterin.', ['studyo', 'simulator', 'miyopikontrol']),
        ('olcu', 'Ölçü ve hesap', 'Ölçün, hesaplayın, doğrulayın', 'PD ve montaj yüksekliğini kamerayla ölçün, optik hesapları tek ekranda yapın, çerçeve ve lens kutusu ölçülerini okuyun.', ['pdolcer', 'formuller', 'okuyucular']),
        ('esel', 'Muayenede', 'Muayene çantanız cebinizde', 'Görme eşeli, OKN tamburu, Worth 4 nokta ve pupilla ışığı. Eşeli tablette açıp telefonunuzdan yönetebilirsiniz.', ['esel', 'okn', 'worth']),
        ('goz', 'Öğrenin ve oynayın', 'Kitap, sınav, defter ve oyunlar', "Optisyenlik 101'i okuyun, Sınav Merkezi'nde kendinizi deneyin, yanlışlarınızı Ders Defteri'ne atın, %lld oyunla pekiştirin.", ['kitap', 'sinav', 'gunvaka'])]
TR_KONU = ('harita', "Türkiye'ye özel", 'Mevzuat, SGK ve rehber', 'Güncel mevzuat metinleri, SGK katkı payı ve ehliyet göz şartı hesapları, 81 ilin optik mağaza ve göz merkezi rehberi.', ['kanun', 'sgk', 'yakin'])
# (simge, araç, uygulamadaki 2.0 notunun başlığı)
YENI = [('ev', None, 'Yenilenen ana ekran'), ('ayar', None, 'Ana ekranı düzenleyin'), ('kare', None, "Kitap ve araç widget'ları"),
        ('studyo', 'studyo', 'Yenilenen Cam Gösterim Stüdyosu'), ('sunum', 'sunum', 'Müşteriye Özel Sunum'), ('receteoku', 'okuyucular', 'Reçeteyi fotoğraftan okuyun'),
        ('sikayet', 'sikayet', 'Şikâyet Çözücü ve teslim kontrolü'), ('deneme', 'deneme', 'Kendi çerçevelerinizi deneyin'), ('evre', 'evre', 'Yeni klinik araçlar'),
        ('esel', 'esel', 'Eşel büyük ekranda'), ('gozlukyap', 'gozlukyap', 'Yenilenen oyunlar'), ('kilit', None, 'Otomatik yedek')]
ATIF = ['Göz küresi katmanları: HuBMAP Human Reference Atlas 3D Reference Object Library (Visible Human verisi), CC BY 4.0 lisansıyla; Vizus için uyarlanmıştır.',
        'Göz dışı kaslar ve optik sinir: BodyParts3D, © The Database Center for Life Science, CC BY 4.0 lisansıyla; Vizus için uyarlanmıştır.']
CIZIM = {'ev': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.500 11.500L12 4l8.500 7.500"/><path d="M5.800 9.800V20h12.400V9.800"/><path d="M10 20v-5h4v5"/></svg>', 'ayar': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h9M18 7h2M4 12h2M11 12h9M4 17h8M17 17h3"/><circle cx="15.500" cy="7" r="2.200"/><circle cx="8.500" cy="12" r="2.200"/><circle cx="14.500" cy="17" r="2.200"/></svg>', 'kare': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="16" height="7" rx="2"/></svg>', 'kilit': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7 2.600v5.200c0 4.600-2.900 8.200-7 10.200-4.100-2-7-5.600-7-10.200V5.600z"/><rect x="9" y="10.500" width="6" height="5" rx="1.200"/><path d="M10.200 10.500V9.200a1.800 1.800 0 0 1 3.600 0v1.300"/></svg>'}

def notlar():
    s = open(os.path.join(os.environ.get('VIZUS_KAYNAK', os.path.join(os.path.dirname(K), 'vizus-kaynak')), 'Vizus/Model/SurumYenilikleri.swift'), encoding='utf-8').read()
    return dict((b, m) for _, b, m in reversed(re.findall(r'\("([^"]+)", "([^"]+)", "([^"]+)"\)', s)))

def uret(d):
    s = site(d); A = L[d]['arac']; G = L[d]['grup']; N = notlar(); q = '' if d == 'tr' else f'lang={d}&amp;'
    var = [j for j, b in A.items() if not b.get('ic')]; oyun = sum(A[j]['grup'] == 'oyun' for j in var)
    U = lambda k: h(Y(k, d).replace('%lld', str(oyun)), quote=False)
    arac = lambda j: f'/p/arac.html?{q}id={j}'
    dizin = lambda g: f'/p/arac.html?{q}grup={g}' if g else '/p/arac.html' + ('' if d == 'tr' else f'?lang={d}')
    nesne = lambda n, ek='loading="lazy"': f'<div class="nesne"><img src="{P}img/site20/{n}.webp" alt="" width="800" height="800" {ek}></div>'
    sim = lambda j, pro=False: f'<span class="sim"><img src="{P}img/ikon/{j}.webp" alt="" width="96" height="96" loading="lazy">{"<i class=pro>PRO</i>" if pro else ""}</span>'
    r = s['rozet']; ind = f'<a class="as-rozet" href="{r[1]}"><img src="{P}img/rozet/{r[0]}" alt="{r[2]}" height="54" width="204"></a>'
    o = [f'''<div class="v2"><section class="acilis sahne">{ZEMIN}<div><a class="hap" href="{s['yen']}"><b>{s['yeni']}</b>{s['haber']}</a><h1>{s['slogan']}</h1>
<p class="buyuk-yazi">{U('Optisyenler, göz hekimleri ve öğrenciler için eğitim ve iş araçları. Tanı ya da tedavi amacı taşımaz.')}</p><p class="sayi">{U('%lld+ araç · %lld oyun · Optisyenlik 101 kitabı').replace(str(oyun), '120', 1)}</p>
<div class="indir">{ind}<p class="kucuk">{s['not_']}<span class="android"><br>{s['and_']}</span></p></div></div>{sahne(d)}</section>''']
    o.append(f'<section><div class="baslik-orta"><h2>{s["kim"]}</h2></div><div class="uc">' + ''.join(f'<a class="kart kim2" href="{dizin(g)}">{nesne(n)}<h3>{U(b)}</h3><p>{U(t)}</p></a>' for n, b, t, g in KIM) + '</div></section>')
    for i, (n, u, b, t, a) in enumerate(KONU + ([TR_KONU] if d == 'tr' else [])):
        o.append(f'<section class="konu{" ters" if i % 2 else ""}">{nesne(n)}<div><p class="ust-soz">{U(u)}</p><h2>{U(b)}</h2><p class="buyuk-yazi">{U(t)}</p><div class="kart uclu-arac">'
                 + ''.join(f'<a href="{arac(j)}">{sim(j, A[j].get("pro"))}{h(A[j]["ad"])}</a>' for j in a) + '</div></div></section>')
        if i == 1:
            o.append(f'<section><div class="baslik-orta"><h2>{s["s_b"]}</h2><p>{s["s_t"]}</p></div><div class="sim-sira">' + ''.join(f'<a class="kart" href="{arac(j)}"><img src="{P}img/simulasyon/{d}/{g}.jpg" alt="" width="960" height="548" loading="lazy"><div><b>{b}</b>{f"<small>{k}</small>" if k else ""}</div></a>' for g, j, b, k in s['sim']) + '</div></section>')
    yk = ''.join(f'<li class="kart">{f"<span class=sim>{CIZIM[i]}</span>" if i in CIZIM else sim(i)}<h3>{U(b)}</h3><p>{U(N[b])}</p></li>' for i, j, b in YENI)
    o.append(f'<section><div class="baslik-orta"><h2>{s["y_b"]}</h2><p class="buyuk-yazi">{s["y_t"]}</p></div><ul class="yeni2">{yk}</ul><p class="orta"><a class="bagla" href="{s["yen"]}">{s["y_h"]}</a></p></section>')
    ek = [g for g in EKRAN if os.path.exists(f'{K}/img/site20/ekran/{d}/{g}.webp')]
    if ek: o.append(f'<section><div class="baslik-orta"><h2>{s["e_b"]}</h2></div><div class="ekran-sira" tabindex="0" role="group" aria-label="{s["e_b"]}">' + ''.join(f'<figure><img src="{P}img/site20/ekran/{d}/{g}.webp" alt="{h(A[EKRAN[g]]["ad"])}" width="600" height="1304" loading="lazy"></figure>' for g in ek) + '</div></section>')
    pu = json.load(open(os.path.join(K, 'kaynak/gelisim/puan.json'), encoding='utf-8')).get(d)
    pk = f'<div class="puan"><b>{pu["puan"]}</b><p>{pu["baslik"]}<br>{pu["say"].replace("{n}", str(pu["adet"]))}</p></div>' if pu else ''
    o.append(f'<section><div class="kart vid"><div><h2>{s["v_b"]}</h2><p class="buyuk-yazi" style="margin-top:14px">{s["v_t"]}</p>{pk}</div><button class="oynat" type="button" aria-label="{s["v_b"]}" data-video="{P}img/tanitim/tanitim-{d}.mp4"><img src="{P}img/tanitim/tanitim-{d}.jpg" alt="" width="720" height="1280" loading="lazy"><i></i></button></div></section>')
    ilk = lambda g: next(j for j in var if A[j]['grup'] == g and os.path.exists(f'{K}/img/ikon/{j}.webp'))
    ad_o = Y('%lld+ araç · %lld oyun · Optisyenlik 101 kitabı', d).split(' · ')[1]
    sayi = lambda g: h((ad_o if g == 'oyun' else Y('%lld araç', d)).replace('%lld', str(say(g))))
    say = lambda g: sum(A[j]['grup'] == g for j in var)
    o.append(f'<section><div class="baslik-orta"><h2>{s["k_b"]}</h2><p>{s["k_t"]}</p></div><div class="kat">' + ''.join(f'<a class="kart" href="{dizin(g)}">{sim(ilk(g))}<span>{h(ad)}<small>{sayi(g)}</small></span></a>' for g, ad in G.items() if say(g)) + f'</div><p class="orta"><a class="bagla" href="{dizin("")}">{s["k_h"]}</a></p></section>')
    hc = lambda x: '<span class="tik2" role="img" aria-label="✓"></span>' if x == 1 else ('–' if x == 0 else x)
    prolar = ', '.join(h(A[j]['ad']) for j in var if A[j].get('pro') and j != 'musteridosya')
    plan = ''.join(f'<div><span><b>{a}</b>{f"<small>{b}</small>" if b else ""}</span>{f"<strong>{c}</strong>" if c else ""}</div>' for a, b, c in (s['p_y'], s['p_o']))
    o.append(f'<section><div class="kart pro2"><div><h2>Vizus <i class="pro">PRO</i></h2><p style="margin-top:14px">{s["p_t"]}</p><div class="plan">{plan}</div><p class="kucuk">{s["p_n"]}</p></div><div><table><thead><tr><td></td><th scope="col">{s["t_u"]}</th><th scope="col" class="p">PRO</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row">{a}</th><td>{hc(b)}</td><td class="p">{hc(c)}</td></tr>' for a, b, c in s['t']) + f'</tbody></table><p class="kucuk" style="margin-top:18px"><b>{s["p_l"]}:</b> {prolar}.</p></div></div></section>')
    o.append(f'<section class="konu">{nesne("kitap")}<div><h2>{s["b_b"]}</h2><p class="buyuk-yazi">{s["b_t"]}</p><p><a class="bagla" href="{s["kitap"]}">{s["b_b"]}</a></p><p><a class="bagla" href="{s["oku"]}">{s["b_2"]}</a></p></div></section>')
    o.append('<section><div class="ikili2">' + ''.join(f'<div class="kart"><h3>{a}</h3><p>{b}</p><a class="bagla" href="{e}">{c}</a></div>' for a, b, c, e in s['u']) + '</div></section>')
    o.append(f'<section class="kapanis">{nesne("gozluk2")}<h2>{s["son"]}</h2><div class="indir">{ind}<p class="kucuk">{s["not_"]}<span class="android"> · {s["and_"]}</span></p></div></section>')
    o.append('<section class="kaynakca">' + ''.join(f'<p>{U(x)}</p>' for x in ATIF) + '</section></div>')
    yaz(f'blogger/gelisim/ana/{d}.html', '\n'.join(o) + '\n')

for d in sys.argv[1:] or DIL: uret(d); print(d)
