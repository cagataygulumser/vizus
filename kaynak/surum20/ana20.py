"""Ana sayfanın 2.0 gövdesi (main#icerik içeriği). python3 ana20.py [dil…] → blogger/gelisim/ana/<dil>.html
Metinlerin çoğu uygulamadan (15 dil); siteye özel metinler SITE sözlüğünde."""
import json, os, re, sys
from html import escape as h
from ortak20 import K, Y, DIL, yaz
P = 'https://cagataygulumser.github.io/vizus/'
L = json.load(open(os.path.join(K, 'kaynak/araclar/liste.json'), encoding='utf-8'))
SITE = {'tr': dict(
    yeni='Yeni', haber='Vizus 2.0 ile gelenler', not_='Ücretsiz indirilir · iPhone ve iPad', and_='Android sürümü yakında',
    kim='Vizus’u nasıl kullanacaksınız?',
    y_b='Vizus 2.0’da neler yeni?', y_t='Baştan sona yenilenen görünüm, yeni araçlar ve yeni oyunlar.', y_h='Bütün yenilikler',
    e_b='Uygulamadan görüntüler', s_b='Simülasyonlar', s_t='Uygulamadan ekran görüntüleri. Eğitim amaçlı ve temsilîdir; gerçek görüş kişiye, cama ve ortama göre değişir.',
    k_b='Bütün araçlar', k_t='Bir bölüm seçin, araçları tek tek inceleyin.', k_n='{n} araç', k_o='{n} oyun', k_h='Araçların tamamı',
    v_b='Vizus’u kısaca izleyin', v_t='Uygulamanın öne çıkan araçları kısa bir videoda.', v_o='Videoyu oynat',
    p_t='Araçların çoğu ücretsizdir. PRO araçlar, PRO olmadan günde iki kez denenebilir; Vizus PRO hepsini sınırsız açar ve reklamları kaldırır.',
    p_y=('Yıllık PRO', 'Yıllık abonelik', '₺449'), p_o=('Ömür boyu PRO', 'Tek ödeme', '₺4.449,99'),
    p_n='Güncel fiyat, satın almadan önce App Store’da gösterilir.', p_l='PRO ile açılan araçlar',
    t_u='Ücretsiz', t=[('Ücretsiz araçlar', 1, 1), ('PRO araçlar', 'Günde 2 deneme', 'Sınırsız'), ('Meslek oyunları', 'Günde 5 tur', 'Sınırsız'), ('Müşteri ve Sipariş Defteri', 0, 1), ('Reklamsız kullanım', 0, 1)],
    b_u='E-kitap', b_b='Optisyenlik 101', b_t='Optisyenler ve öğrenciler için saha rehberi. Konudan ilgili araca, araçtan ilgili konuya geçersiniz.', b_1='Kitabı incele', b_2='Birinci bölümü ücretsiz okuyun',
    u=[('Optik hesaplayıcı', 'Transpoze, vertex ve PD hesaplarını tarayıcınızda ücretsiz yapın.', 'Hesaplayıcıyı aç', 'hesap.html'),
       ('Okullar ve eğitmenler', 'Optisyenlik programlarında Vizus’u ders aracı olarak kullanın.', 'Okullar sayfası', 'okullar.html'),
       ('Verileriniz sizde kalır', 'Hesap açmanız gerekmez. Ölçümleriniz, kayıtlarınız ve kamera görüntüleriniz cihazınızda işlenir.', 'Gizlilik politikası', 'gizlilik.html')],
    son='Vizus’u ücretsiz indirin', yen='/p/yenilikler.html', kitap='/p/kitap.html', oku='/p/kitap-oku.html',
    ekran=[('pd', 'PD ve montaj yüksekliği'), ('antirefle', 'Antirefle karşılaştırması'), ('kalinlik', 'Cam kalınlığı'), ('esel', 'Görme eşeli'), ('okunur', 'Reçete ve etiket okuma')],
    sim=[('studyo-1', 'studyo', 'Progresif camın uzak, ara ve yakın alanları', 'Fotoğraf: Nafinia Putra'), ('studyo-3', 'studyo', 'Polarize cam sudaki parlamayı azaltır', 'Yapay zekâyla hazırlanmış görsel'), ('gorus-1', 'gorus', 'Miyopide uzak görüntünün bulanıklaşması', 'Fotoğraf: Ben Garratt'), ('iol-1', 'iol', 'Göz içi mercekle gece görüşü ve haleler', '')],
    rozet=('black-tr-tr.svg', 'https://apps.apple.com/tr/app/id6839302205', 'App Store’dan indirin'))}
KIM = [('gozluk2', 'Optisyenim', 'Mağazada gösterim, ölçü, atölye, eğitim', 'magaza'), ('gozon', 'Göz doktoruyum', 'Muayene, şaşılık, katarakt ve retina, kodlama', 'muayene'),
       ('esel', 'Kendim için', 'Göz testleri, gözlük ve lens bilgisi, yakınımdaki optik ve göz merkezleri', 'test')]
KONU = [('kaplama', 'Mağazada', 'Anlat ve göster', 'Cam Gösterim Stüdyosu ve Gözlük Camı Simülatörü ile inceltmeyi, kaplamayı ve tasarım farkını müşterinin gözü önünde gösterin.', ['studyo', 'simulator', 'miyopikontrol']),
        ('olcu', 'Ölçü ve hesap', 'Ölçün, hesaplayın, doğrulayın', 'PD ve montaj yüksekliğini kamerayla ölçün, optik hesapları tek ekranda yapın, çerçeve ve lens kutusu ölçülerini okuyun.', ['pdolcer', 'formuller', 'okuyucular']),
        ('esel', 'Muayenede', 'Muayene çantanız cebinizde', 'Görme eşeli, OKN tamburu, Worth 4 nokta ve pupilla ışığı. Eşeli tablette açıp telefonunuzdan yönetebilirsiniz.', ['esel', 'okn', 'worth']),
        ('goz', 'Öğrenin ve oynayın', 'Kitap, sınav, defter ve oyunlar', "Optisyenlik 101'i okuyun, Sınav Merkezi'nde kendinizi deneyin, yanlışlarınızı Ders Defteri'ne atın, %lld oyunla pekiştirin.", ['kitap', 'sinav', 'gunvaka'])]
TR_KONU = ('harita', "Türkiye'ye özel", 'Mevzuat, SGK ve rehber', 'Güncel mevzuat metinleri, SGK katkı payı ve ehliyet göz şartı hesapları, 81 ilin optik mağaza ve göz merkezi rehberi.', ['kanun', 'sgk', 'yakin'])
# (simge, araç, uygulamadaki 2.0 notunun başlığı)
YENI = [('studyo', 'studyo', 'Yenilenen Cam Gösterim Stüdyosu'), ('sunum', 'sunum', 'Müşteriye Özel Sunum'), ('receteoku', 'okuyucular', 'Reçeteyi fotoğraftan okuyun'),
        ('sikayet', 'sikayet', 'Şikâyet Çözücü ve teslim kontrolü'), ('deneme', 'deneme', 'Kendi çerçevelerinizi deneyin'), ('evre', 'evre', 'Yeni klinik araçlar'),
        ('esel', 'esel', 'Eşel büyük ekranda'), ('gozlukyap', 'gozlukyap', 'Yenilenen oyunlar'), (None, None, 'Otomatik yedek')]
ATIF = ['Göz küresi katmanları: HuBMAP Human Reference Atlas 3D Reference Object Library (Visible Human verisi), CC BY 4.0 lisansıyla; Vizus için uyarlanmıştır.',
        'Göz dışı kaslar ve optik sinir: BodyParts3D, © The Database Center for Life Science, CC BY 4.0 lisansıyla; Vizus için uyarlanmıştır.']
KILIT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7 2.6v5.2c0 4.6-2.9 8.2-7 10.2-4.1-2-7-5.600-7-10.200V5.600z"/><rect x="9" y="10.500" width="6" height="5" rx="1.200"/><path d="M10.200 10.500V9.200a1.800 1.800 0 0 1 3.600 0v1.300"/></svg>'

def notlar():
    s = open(os.path.join(os.environ.get('VIZUS_KAYNAK', os.path.join(os.path.dirname(K), 'vizus-kaynak')), 'Vizus/Model/SurumYenilikleri.swift'), encoding='utf-8').read()
    return dict((b, m) for _, b, m in reversed(re.findall(r'\("([^"]+)", "([^"]+)", "([^"]+)"\)', s)))

def uret(d):
    s = SITE[d]; A = L[d]['arac']; G = L[d]['grup']; N = notlar(); q = '' if d == 'tr' else f'lang={d}&amp;'
    var = [j for j, b in A.items() if not b.get('ic')]; oyun = sum(A[j]['grup'] == 'oyun' for j in var)
    U = lambda k: h(Y(k, d).replace('%lld', str(oyun)), quote=False)
    arac = lambda j: f'/p/arac.html?{q}id={j}'
    dizin = lambda g: f'/p/arac.html?{q}grup={g}' if g else '/p/arac.html' + ('' if d == 'tr' else f'?lang={d}')
    nesne = lambda n, ek='loading="lazy"': f'<div class="nesne"><img src="{P}img/site20/{n}.webp" alt="" width="800" height="800" {ek}></div>'
    sim = lambda j, pro=False: f'<span class="sim"><img src="{P}img/ikon/{j}.webp" alt="" width="96" height="96" loading="lazy">{"<i class=pro>PRO</i>" if pro else ""}</span>'
    r = s['rozet']; ind = f'<a class="as-rozet" href="{r[1]}"><img src="{P}img/rozet/{r[0]}" alt="{r[2]}" height="54" width="204"></a>'
    o = [f'''<div class="v2"><section class="acilis"><div><a class="hap" href="{s['yen']}"><b>{s['yeni']}</b>{s['haber']}</a><h1>{U('Anlat ve göster')}.</h1>
<p class="buyuk-yazi">{U('Optisyenler, göz hekimleri ve öğrenciler için eğitim ve iş araçları. Tanı ya da tedavi amacı taşımaz.')}</p><p class="sayi">{U('%lld+ araç · %lld oyun · Optisyenlik 101 kitabı').replace(str(oyun), '120', 1)}</p>
<div class="indir">{ind}<p class="kucuk">{s['not_']}<br>{s['and_']}</p></div></div>{nesne('gozluk', 'fetchpriority="high"')}</section>''']
    o.append(f'<section><div class="baslik-orta"><h2>{s["kim"]}</h2></div><div class="uc">' + ''.join(f'<a class="kart kim2" href="{dizin(g)}">{nesne(n)}<h3>{U(b)}</h3><p>{U(t)}</p></a>' for n, b, t, g in KIM) + '</div></section>')
    for i, (n, u, b, t, a) in enumerate(KONU + ([TR_KONU] if d == 'tr' else [])):
        o.append(f'<section class="konu{" ters" if i % 2 else ""}">{nesne(n)}<div><p class="ust-soz">{U(u)}</p><h2>{U(b)}</h2><p class="buyuk-yazi">{U(t)}</p><div class="kart uclu-arac">'
                 + ''.join(f'<a href="{arac(j)}">{sim(j, A[j].get("pro"))}{h(A[j]["ad"])}</a>' for j in a) + '</div></div></section>')
        if i == 1:
            o.append(f'<section><div class="baslik-orta"><h2>{s["s_b"]}</h2><p>{s["s_t"]}</p></div><div class="sim-sira">' + ''.join(f'<a class="kart" href="{arac(j)}"><img src="{P}img/simulasyon/{d}/{g}.jpg" alt="" width="960" height="548" loading="lazy"><div><b>{b}</b>{f"<small>{k}</small>" if k else ""}</div></a>' for g, j, b, k in s['sim']) + '</div></section>')
    yk = ''.join(f'<li class="kart">{sim(i) if i else f"<span class=sim>{KILIT}</span>"}<h3>{U(b)}</h3><p>{U(N[b])}</p></li>' for i, j, b in YENI)
    o.append(f'<section><div class="baslik-orta"><h2>{s["y_b"]}</h2><p class="buyuk-yazi">{s["y_t"]}</p></div><ul class="yeni2">{yk}</ul><p class="orta"><a class="bagla" href="{s["yen"]}">{s["y_h"]}</a></p></section>')
    o.append(f'<section><div class="baslik-orta"><h2>{s["e_b"]}</h2></div><div class="ekran-sira">' + ''.join(f'<figure><img src="{P}img/site20/ekran/{d}/{g}.webp" alt="{t}" width="600" height="1304" loading="lazy"></figure>' for g, t in s['ekran']) + '</div></section>')
    pu = json.load(open(os.path.join(K, 'kaynak/gelisim/puan.json'), encoding='utf-8')).get(d)
    pk = f'<div class="puan"><b>{pu["puan"]}</b><p>{pu["baslik"]}<br>{pu["say"].replace("{n}", str(pu["adet"]))}</p></div>' if pu else ''
    o.append(f'<section><div class="kart vid"><div><h2>{s["v_b"]}</h2><p class="buyuk-yazi" style="margin-top:14px">{s["v_t"]}</p>{pk}</div><button class="oynat" type="button" aria-label="{s["v_o"]}" data-video="{P}img/tanitim/tanitim-{d}.mp4"><img src="{P}img/tanitim/tanitim-{d}.jpg" alt="" width="720" height="1280" loading="lazy"><i></i></button></div></section>')
    ilk = lambda g: next(j for j in var if A[j]['grup'] == g and os.path.exists(f'{K}/img/ikon/{j}.webp'))
    say = lambda g: sum(A[j]['grup'] == g for j in var)
    o.append(f'<section><div class="baslik-orta"><h2>{s["k_b"]}</h2><p>{s["k_t"]}</p></div><div class="kat">' + ''.join(f'<a class="kart" href="{dizin(g)}">{sim(ilk(g))}<span>{h(ad)}<small>{s["k_o" if g == "oyun" else "k_n"].format(n=say(g))}</small></span></a>' for g, ad in G.items() if say(g)) + f'</div><p class="orta"><a class="bagla" href="{dizin("")}">{s["k_h"]}</a></p></section>')
    hc = lambda x: '<span class="tik2" role="img" aria-label="✓"></span>' if x == 1 else ('–' if x == 0 else x)
    prolar = ', '.join(h(A[j]['ad']) for j in var if A[j].get('pro') and j != 'musteridosya')
    plan = ''.join(f'<div><span><b>{a}</b><small>{b}</small></span>{f"<strong>{c}</strong>" if c else ""}</div>' for a, b, c in (s['p_y'], s['p_o']))
    o.append(f'<section><div class="kart pro2"><div><h2>Vizus <i class="pro">PRO</i></h2><p style="margin-top:14px">{s["p_t"]}</p><div class="plan">{plan}</div><p class="kucuk">{s["p_n"]}</p></div><div><table><thead><tr><td></td><th scope="col">{s["t_u"]}</th><th scope="col" class="p">PRO</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row">{a}</th><td>{hc(b)}</td><td class="p">{hc(c)}</td></tr>' for a, b, c in s['t']) + f'</tbody></table><p class="kucuk" style="margin-top:18px"><b>{s["p_l"]}:</b> {prolar}.</p></div></div></section>')
    o.append(f'<section class="konu">{nesne("kitap")}<div><p class="ust-soz">{s["b_u"]}</p><h2>{s["b_b"]}</h2><p class="buyuk-yazi">{s["b_t"]}</p><p><a class="bagla" href="{s["kitap"]}">{s["b_1"]}</a></p><p><a class="bagla" href="{s["oku"]}">{s["b_2"]}</a></p></div></section>')
    o.append('<section><div class="ikili2">' + ''.join(f'<div class="kart"><h3>{a}</h3><p>{b}</p><a class="bagla" href="/p/{e}">{c}</a></div>' for a, b, c, e in s['u']) + '</div></section>')
    o.append(f'<section class="kapanis">{nesne("gozluk2")}<h2>{s["son"]}</h2><div class="indir">{ind}<p class="kucuk">{s["not_"]} · {s["and_"]}</p></div></section>')
    o.append('<section class="kaynakca">' + ''.join(f'<p>{U(x)}</p>' for x in ATIF) + '</section></div>')
    yaz(f'blogger/gelisim/ana/{d}.html', '\n'.join(o) + '\n')

for d in sys.argv[1:] or list(SITE): uret(d); print(d)
