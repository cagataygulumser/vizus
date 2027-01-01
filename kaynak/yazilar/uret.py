#!/usr/bin/env python3
"""Vizus yazıları: metin dosyasından Blogger yazı gövdesi ve liste sayfaları üretir.

  VIZUS_METIN=<metin.md> python3 kaynak/yazilar/uret.py        (depo kökünde; pandoc ve ffmpeg gerekir)
  VIZUS_ANIM=<animasyonlar klasörü> verilirse eksik videolar img/yazilar/ altına alınır.

Metin dosyası depoya konmaz: yayınlanmamış yazılar ve editör notları içerir, depo herkese açık.
Yalnız yazilar.json'daki yazılar üretilir. Çıktı: blogger/yazilar/<no>-<dil>.html, yazilar.html, articles.html
"""
import html, json, os, re, shutil, subprocess, sys

K = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(K))
METIN = os.environ.get('VIZUS_METIN', '/mnt/project-files/duet/blog-30-konu/metin.md')
ANIM = os.environ.get('VIZUS_ANIM', '/mnt/project-files/duet/animasyonlar-24')
GH = 'https://cagataygulumser.github.io/vizus/'
AD = json.load(open(os.path.join(K, 'yazilar.json'), encoding='utf-8'))
CIK = os.path.join(R, 'blogger', 'yazilar')

T = {
 'tr': dict(yazilar='Yazılar', liste='/p/yazilar.html', oteki='Read in English', soru='Soru ve cevap', kaynak='Kaynaklar',
   arac='Bu konunun Vizus’taki aracı', indir='Ücretsiz indirilir · iPhone, iPad ve Android', magaza='https://apps.apple.com/tr/app/id6839302205',
   rozet='black-tr-tr.svg', alt='App Store’dan indirin', w=151, ekran='Vizus {} ekranı',
   video='Sessiz anlatım, {} saniye. Altyazıyı oynatıcıdan kapatabilirsiniz.', alty='Türkçe', not_='Eğitim amaçlıdır; tanı ve tedavi kararının yerini tutmaz. Reçeteyi göz hekimi düzenler.'),
 'en': dict(yazilar='Articles', liste='/p/articles.html', oteki='Türkçe oku', soru='Questions and answers', kaynak='Sources',
   arac='The Vizus tool for this topic', indir='Free to download · iPhone, iPad and Android', magaza='https://apps.apple.com/app/id6839302205',
   rozet='black-en-us.svg', alt='Download on the App Store', w=144, ekran='{} screen in Vizus',
   video='Silent animation, {} seconds. Captions can be turned off in the player.', alty='English', not_='For education only; it does not replace a diagnosis or treatment decision. Prescriptions are written by an eye care professional.'),
}
YASAK = {'tr': r'dioptri|yakın ilavesi|montaj haçı|tezg[aâ]h|optometri|yönlendir|kişisel optisyen',
         'en': r'dioptre|centre|colour|metre\b|metres\b|polaris|grey\b|Turkey|Türkiye|\bTL\b'}
US = [('ecentred', 'ecentered'), ('ecentring', 'ecentering'), ('ioptre', 'iopter'), ('entre', 'enter', r'\b([Cc])entre'), ('metre', 'meter'), ('olour', 'olor'), ('olaris', 'olariz'), ('ehaviour', 'ehavior'), ('grey', 'gray'), ('Grey', 'Gray')]


def duzelt(s, d):
    """Yalnız görünen metni düzeltir. Çizelge sütunları kaymasın diye pandoc'tan SONRA çalışır."""
    def tr(x):
        x = re.sub(r'(?<!\w)([Dd])ioptri', lambda m: m[1] + 'iyoptri', x)
        return x.replace('Yakın ilavesi', 'Adisyon').replace('yakın ilavesi', 'adisyon')

    def en(x):
        for e in US:
            x = re.sub(e[2], r'\1enter', x) if len(e) == 3 else x.replace(e[0], e[1])
        return x
    return ''.join(p if p.startswith('<') else (tr if d == 'tr' else en)(p) for p in re.split(r'(<[^>]+>)', s))


def bolumler():
    x = re.split(r'(?m)^# ', open(METIN, encoding='utf-8').read())[3:]
    assert len(x) == 60, len(x)
    return {(i // 2 + 1, 'en' if i % 2 else 'tr'): s for i, s in enumerate(x)}


def pandoc(s):
    return subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html', '--wrap=none'], input=s, capture_output=True, text=True, check=True).stdout


def sure(f):
    return round(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])))


def video(ad, d):
    hd = os.path.join(R, 'img', 'yazilar')
    os.makedirs(hd, exist_ok=True)
    for y in ('yatay', 'dikey'):
        h = os.path.join(hd, f'{ad}-{d}-{y}.mp4')
        if not os.path.exists(h):
            shutil.copyfile(os.path.join(ANIM, f'{ad}-{d}-{y}.mp4'), h)
    p = os.path.join(hd, f'{ad}-{d}-yatay.jpg')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(AD['kapak'][ad]), '-i', p[:-3] + 'mp4', '-frames:v', '1', '-vf', 'scale=1280:-1', '-q:v', '4', p], check=True)
    v = os.path.join(hd, f'{ad}-{d}.vtt')
    if not os.path.exists(v):
        s = open(os.path.join(ANIM, f'{ad}-{d}-yatay.srt'), encoding='utf-8-sig').read()
        open(v, 'w', encoding='utf-8').write('WEBVTT\n\n' + re.sub(r'(\d\d:\d\d:\d\d),(\d{3})', r'\1.\2', s).strip() + '\n')
    u, t = GH + 'img/yazilar/' + ad + '-' + d, T[d]
    return (f'<figure class="yz-video"><video controls muted playsinline preload="none" crossorigin="anonymous" poster="{u}-yatay.jpg">'
            f'<source src="{u}-dikey.mp4" type="video/mp4" media="(max-width:520px) and (orientation:portrait)"><source src="{u}-yatay.mp4" type="video/mp4">'
            f'<track kind="captions" src="{u}.vtt" srclang="{d}" label="{t["alty"]}" default></video>'
            f'<figcaption>{t["video"].format(sure(os.path.join(hd, f"{ad}-{d}-yatay.mp4")))}</figcaption></figure>')


STIL = ('<style>.yz-kapak{margin:20px 0 24px}.yz-kapak img{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:22px;background:#e3edfb}.yz-tablo.duz td:last-child{font-weight:400}.yz-tablo.duz td:first-child{font-weight:700}'
        '.yz-video{margin:24px 0 0}.yz-video video{display:block;width:100%;aspect-ratio:16/9;height:auto;border:1px solid #cdddf5;border-radius:18px;background:#eaf3ff}'
        '@media(max-width:520px) and (orientation:portrait){.yz-video video.oynadi{aspect-ratio:9/16}}'
        '.yz-soru{background:#fff;border:1px solid #cdddf5;border-radius:18px;margin-top:10px}.yz-soru summary{cursor:pointer;font-weight:700;padding:15px 18px}'
        '.yz-soru summary:focus-visible{outline:3px solid #0a5fd1;outline-offset:2px;border-radius:18px}.yz-soru p{margin:0!important;padding:0 18px 16px}'
        '.yz-ust .dl{float:inline-end;font-weight:600}.yz-kaydir{overflow-x:auto;margin-bottom:20px}.yz-rozet{margin-top:28px!important}.yz-not{margin-top:30px!important}.yz ol li,.yz ul li{margin-top:6px}.yz-video figcaption{margin-top:8px}.yz h3{font:700 21px/1.3 "Exo 2",system-ui,sans-serif;margin:26px 0 6px}</style>')


def yazi(no, d, ham, a):
    t, m = T[d], a[d]
    bas = duzelt(ham.split('\n', 1)[0].strip(), d)
    kisa = re.search(r'\*\*(?:Kısa açıklama|Description):\*\*\s*(.*?)\s*\|', ham)[1]; kisa = duzelt(kisa, d)
    g = ham[[x.end() for x in re.finditer(r'(?m)^\+[-=]+\+$', ham)][-1]:]   # başlık kutusu ve kelime sayısı satırı atılır
    g = re.sub(r'(?m)^\\### ', '### ', g).replace('{.underline}', '')
    g = re.sub(r'(?m)^> ?', '', g); g = re.sub(r'(?m)^(\d+)\\\. ', r'\1. ', g)
    g = re.sub(r'\[\[([^\]]+)\]\]', r'[\1]', g)
    govde, kay = g.split('\n## ' + t['kaynak'] + '\n')
    govde, sor = govde.split('\n## ' + t['soru'] + '\n')
    # araç cümlesi sondaki araç kartına taşınır
    par = [p for p in govde.split('\n\n') if 'www.vizus.app/p/arac.html' in p]
    assert len(par) == 1 and f'id={a["arac"]}' in par[0], (no, d, par)
    govde = govde.replace(par[0], '')
    h = duzelt(pandoc(govde).strip(), d)
    for e, y in m.get('degis', []):
        assert h.count(e) == 1, (no, d, e, h.count(e))
        h = h.replace(e, y)
    giris, h = h.split('</p>', 1); giris = giris.replace('<p>', '', 1)
    h = re.sub(r' id="[^"]*"', '', h); h = re.sub(r'<colgroup>.*?</colgroup>', '', h, flags=re.S)
    h = re.sub(r'<table[^>]*>', '<div class="yz-kaydir"><table class="yz-tablo duz">', h).replace('</table>', '</table></div>')
    h = re.sub(r'<th[^>]*><strong>(.*?)</strong></th>', r'<th>\1</th>', h); h = re.sub(r'<(tr|td|th) [^>]*>', r'<\1>', h)
    h = re.sub(r'<li><p>(.*?)</p></li>', r'<li>\1</li>', h, flags=re.S)
    if a.get('anim'):
        n = f'<h2>{m["anim_once"]}</h2>'; assert h.count(n) == 1, n
        h = h.replace(n, video(a['anim'], d) + '\n' + n)
    s = ''.join(f'<details class="yz-soru"><summary>{q}</summary><p>{c}</p></details>\n' for q, c in re.findall(r'<p><strong>(.*?)</strong></p>\s*<p>(.*?)</p>', pandoc(sor), flags=re.S)); s = duzelt(s, d)
    assert s.count('<details') == len(re.findall(r'(?m)^\*\*', sor)), (no, d)
    k = ', '.join(re.findall(r'<a .*?</a>', pandoc(kay), flags=re.S))
    o = a['en' if d == 'tr' else 'tr']
    gors = f'{GH}img/araclar/{d}/{a["arac"]}-1.jpg'
    url = 'https://www.vizus.app'; kap = f'{GH}img/yazilar/kapak/{kapak(a.get("kapak_ad"))}'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': bas, 'description': kisa, 'inLanguage': d, 'datePublished': a['tarih'],
          'image': kap + '.jpg', 'mainEntityOfPage': url + m['adres'], 'author': {'@type': 'Organization', 'name': 'Vizus', 'url': url + '/'}, 'publisher': {'@type': 'Organization', 'name': 'Vizus', 'url': url + '/'}}
    arac = '/p/arac.html?' + ('' if d == 'tr' else 'lang=en&') + 'id=' + a['arac']
    hl = json.dumps({x: url + a[x]['adres'] for x in ('tr', 'en')})
    c = f'''{STIL}<article class="yz" lang="{d}">
<p class="yz-ust"><a class="dl" href="{o['adres']}" hreflang="{'en' if d == 'tr' else 'tr'}" lang="{'en' if d == 'tr' else 'tr'}">{t['oteki']}</a><a href="{t['liste']}">{t['yazilar']}</a> · {m['tur']}</p>
<h1>{html.escape(bas, False)}</h1>
<figure class="yz-kapak"><img src="{kap}.jpg" srcset="{kap}-k.webp 640w, {kap}.webp 1280w" sizes="(max-width:760px) 92vw, 680px" width="1280" height="720" alt="{m['kapak_alt']}" fetchpriority="high"></figure>
<p class="yz-giris">{giris}</p>
{h.strip()}
<h2>{t['soru']}</h2>
{s}<section class="yz-arac"><p class="yz-ust">{t['arac']}</p><h2>{m['arac_bas']}</h2><img src="{gors}" width="1210" height="841" alt="{t['ekran'].format(m['arac_ad'])}" loading="lazy"><p>{m['arac_metin']}</p><p><a class="yz-bag" href="{arac}">{m['arac_bag']}</a></p></section>
<div class="yz-indir yz-rozet"><a class="as-rozet" href="{t['magaza']}"><img src="{GH}img/rozet/{t['rozet']}" width="{t['w']}" height="48" alt="{t['alt']}"></a><small>{t['indir']}</small></div>
<p class="yz-not">{t['kaynak']}: {k}. {t['not_']}</p>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</article>
<script>(function(){{var h={hl},b=document.head;Object.keys(h).forEach(function(l){{var e=document.createElement('link');e.rel='alternate';e.hreflang=l;e.href=h[l];b.appendChild(e)}});var m=document.querySelector('meta[name=description]');if(!m){{m=document.createElement('meta');m.name='description';b.appendChild(m)}}m.content={json.dumps(kisa, ensure_ascii=False)};document.querySelectorAll('.yz-video video').forEach(function(v){{v.addEventListener('play',function(){{v.classList.add('oynadi')}},{{once:true}})}})}})();</script>
'''
    duz = re.sub(r'<script.*?</script>|<style.*?</style>|<a [^>]*>|<[^>]+>', ' ', c.split('class="yz-not"')[0], flags=re.S)
    y = re.findall(YASAK[d], duz, flags=re.I)
    assert not y, (no, d, y)
    assert not re.search(r'kelime\.|words?\.? \[|Listeye dön|\{\.|###|\*\*|\\', duz), (no, d)
    return bas, kisa, c


def kapak(ad):
    """Kapak adı; sahnesi çizilmemişse yedek kapak."""
    if ad and os.path.exists(os.path.join(R, 'img', 'yazilar', 'kapak', ad + '.webp')): return ad
    print('UYARI kapak yok, yedek kondu:', ad); return 'genel'


def kart(d, adres, tur, bas, ozet, kap, dk):
    # https'siz adres: tema, liste sayfalarında https://…github.io/vizus/ adresini eski bir jsDelivr sürümüne çevirir, yeni görseller orada yok
    u = f'{GH[6:]}img/yazilar/kapak/{kapak(kap)}'
    return (f'<a class="k" href="{adres}" data-t="{tur}"><span class="g"><img src="{u}-k.webp" srcset="{u}-k.webp 640w, {u}.webp 1280w" sizes="(max-width:639px) 92vw, 340px" width="640" height="360" alt="" loading="lazy" decoding="async"></span>'
            f'<span class="m"><small>{tur}</small><b>{html.escape(bas, False)}</b><span class="o">{ozet}</span><i>{dk} {"dk okuma" if d == "tr" else "min read"}</i></span></a>')


def liste(d, yaz):
    bas, alt, hep, sz = (('Yazılar', 'Reçete, ölçü ve muayene konularında kısa, örnekli anlatımlar. Her yazının sonunda konunun Vizus’taki aracı var.', 'Tümü', 'Konuya göre süz') if d == 'tr' else
                         ('Articles', 'Short explanations of prescriptions, measurements and lenses, with worked examples. Each article ends with the Vizus tool for the topic.', 'All', 'Filter by topic'))
    st = open(os.path.join(K, 'liste.css'), encoding='utf-8').read().strip()
    tur = list(dict.fromkeys(y[1] for y in yaz))
    suz = '' if len(tur) < 2 else f'<div class="sz" role="group" aria-label="{sz}"><button type="button" aria-pressed="true" data-t="">{hep}</button>' + ''.join(f'<button type="button" aria-pressed="false" data-t="{t}">{t}</button>' for t in tur) + '</div>\n'
    k = [kart(d, *y) for y in yaz]
    k[0] = k[0].replace('class="k"', 'class="k b"').replace(' loading="lazy"', ' fetchpriority="high"').replace('340px"', '(max-width:899px) 92vw, 640px"')
    js = open(os.path.join(K, 'liste.js'), encoding='utf-8').read().strip() if suz else ''
    return f'<style>{st}</style>\n<article class="yzl" lang="{d}"><h1>{bas}</h1><p class="a">{alt}</p>\n{suz}<div class="kl">\n' + '\n'.join(k) + '\n</div>\n</article>\n' + (f'<script>{js}</script>\n' if js else '')


if __name__ == '__main__':
    b = bolumler(); yaz = {'tr': [], 'en': []}
    os.makedirs(CIK, exist_ok=True)
    for a in sorted(AD['yazilar'], key=lambda a: a['sira'], reverse=True):      # yeni yazı üstte
        for d in ('tr', 'en'):
            bas, kisa, c = yazi(a['no'], d, b[(a['no'], d)], a)
            open(os.path.join(CIK, f'{a["no"]:02d}-{d}.html'), 'w', encoding='utf-8').write(c)
            kel = len(re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', c, flags=re.S).split())
            yaz[d].append((a[d]['adres'], a[d]['tur'], bas, a[d]['ozet'], a.get('kapak_ad'), max(2, round(kel / 180))))
            print(a['no'], d, bas, '|', a[d]['adres'])
    yaz['tr'] += [(e['adres'], e['tur'], e['bas'], e['ozet'], e['kapak_ad'], e['dk']) for e in AD['eski_tr']]
    for d, f in (('tr', 'yazilar'), ('en', 'articles')):
        open(os.path.join(CIK, f + '.html'), 'w', encoding='utf-8').write(liste(d, yaz[d]))
