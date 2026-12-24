"""Kanalın son videolarını ana sayfa için kisisel-site/videolar.json dosyasına yazar.

uzun: tablet + sıçrayan dört kapak, kisa: telefon + "Son videolar" bandı. İş birliği videoları alınmaz.
Liste eksik gelirse dosyaya dokunulmaz; site eski listeyle çalışmayı sürdürür.
"""
import json, pathlib, re, sys, time, urllib.request, urllib.error
import xml.etree.ElementTree as ET

KANAL = 'oUNq8T783xNrux68YEbcjw'
AKIS = {'uzun': ('UULF', 5, 'maxresdefault'), 'kisa': ('UUSH', 9, 'oar2')}
ISBIRLIGI = re.compile(r'#reklam\b|katkılarıyla|sponsor|ücretli (?:iş|tanıtım|ortaklık)|iş ?birliği|\|[^|\n]*eyewear', re.I)
NS = {'a': 'http://www.w3.org/2005/Atom', 'y': 'http://www.youtube.com/xml/schemas/2015', 'm': 'http://search.yahoo.com/mrss/'}
DOSYA = pathlib.Path(__file__).resolve().parent.parent / 'videolar.json'


def al(adres):
    for n in range(4):
        try:
            with urllib.request.urlopen(adres, timeout=20) as r:
                return r.read()
        except urllib.error.URLError as h:
            print('yeniden denenecek:', h)
            time.sleep(5 * (n + 1))
    sys.exit('YouTube akışı alınamadı')


def ad(t):
    t = t.split('|')[0]
    t = re.sub(r'[^\w\s.,:;?!%&\'’"()/+-]', '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t.split('?')[0] + '?' if '?' in t else t


def kapak(v, tur):
    adres = f'https://i.ytimg.com/vi/{v}/{tur}.jpg'
    try:
        urllib.request.urlopen(urllib.request.Request(adres, method='HEAD'), timeout=15).close()
        return adres
    except urllib.error.HTTPError as h:
        return adres.replace(tur, 'hqdefault') if h.code == 404 else adres
    except urllib.error.URLError:
        return adres


sonuc = {}
for anahtar, (onek, adet, tur) in AKIS.items():
    kok = ET.fromstring(al(f'https://www.youtube.com/feeds/videos.xml?playlist_id={onek}{KANAL}'))
    liste = []
    for e in sorted(kok.findall('a:entry', NS), key=lambda e: e.findtext('a:published', '', NS), reverse=True):
        v, baslik = e.findtext('y:videoId', '', NS), e.findtext('a:title', '', NS)
        if re.fullmatch(r'[\w-]{11}', v) and not ISBIRLIGI.search(baslik + '\n' + (e.findtext('m:group/m:description', '', NS) or '')):
            liste.append((v, ad(baslik)))
    if len(liste) < adet:
        sys.exit(f'{anahtar}: yalnız {len(liste)} video geldi, liste değiştirilmedi')
    sonuc[anahtar] = [[v, b, kapak(v, tur)] for v, b in liste[:adet]]
DOSYA.write_text(json.dumps(sonuc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(DOSYA.read_text(encoding='utf-8'))
