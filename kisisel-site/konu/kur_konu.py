# Konu rehberi sayfalarını, yeni Hakkımda sayfasını ve şablon yamasını üretir.
# Kullanım: python3 kur_konu.py <depo>/kisisel-site/blogger/tema.xml
import json,re,sys,os,html
S='https://www.cagataygulumser.com'
Z=json.load(open('yazilar.json'))
es=lambda s:html.escape(str(s),quote=True)
AY='Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara'.split()
YIL='2026'
tar=lambda d:f"{int(d[8:10])} {AY[int(d[5:7])-1]}"+('' if d[:4]==YIL else ' '+d[:4])
TU={'v':'Videolu yazı','r':'Rehber','h':'Haber'}
def gor(u,w,d=0):
    if re.fullmatch(r'[\w-]{11}',u):return f"https://i.ytimg.com/vi/{u}/{'oar2' if d else 'hqdefault'}.jpg"
    return re.sub(r'/(?:s|w)\d+(?:-[a-z0-9]+)*/(?=[^/]*$)',f'/w{w}-rw/',u)
def sat(x,gizli=False):
    v=x[3]=='v'
    kr=f'<span class="kr{" d" if v else ""}"><img loading="lazy" alt="" src="{es(gor(x[8],400,v))}"/>{"<i class=\"oy\"></i>" if v else ""}</span>' if x[8] else '<span class="kr bos"></span>'
    return f'<a class="ys" href="/{es(x[1])}"{" hidden=\"hidden\"" if gizli else ""}>{kr}<span><span class="tr"><b>{TU[x[3]]}</b> · {tar(x[4])} · {x[5]} dk</span><b class="bs">{es(x[0])}</b><p>{es(x[6])}</p></span></a>'
MUA=['Ne Zaman Muayene?','goz-muayenesi-ne-zaman','Göz muayenesi zamanınız geldi mi?']
REC=['Reçeteni Oku','gozluk-receteni-oku','Reçetenizdeki değerleri girin, ne demek olduğunu görün.']
# konu, adres, sayfa başlığı, giriş, arama açıklaması, araç
K=[
('Gözlük','gozluk','Gözlük rehberi: cam, çerçeve ve reçete','Reçeteyi okumaktan cam ve çerçeve seçmeye, gözlüğün ayarından bakımına kadar gözlükle ilgili yazılarım burada. Optik mağazada en sık duyduğum soruları sade bir dille yanıtlıyorum.','Gözlük camı, çerçeve, reçete ve gözlük bakımı üzerine rehber yazılar, videolu yazılar ve haberler. Optisyen Çağatay Gülümser anlatıyor.',REC),
('Kontakt lens','kontakt-lens','Kontakt lens rehberi: kullanım, bakım ve sorular','Lens türleri, kullanım süresi, bakım ve lens takarken sık yaşanan şikâyetler üzerine yazılarım burada. Lens muayenesi ve lens seçimi göz hekiminin işidir; ben kullanırken bilmeniz gerekenleri anlatıyorum.','Kontakt lens türleri, kullanım süresi, bakım ve sık yaşanan şikâyetler üzerine rehber yazılar, videolu yazılar ve haberler.',['Lens Değişim Takvimi','kontakt-lens-degisim-takvimi','Lensinizi ne zaman değiştireceğinizi izleyin.']),
('Yakın görme','yakin-gorme','Yakın görme ve progresif cam rehberi','40 yaşından sonra yakını görmede zorlanma (presbiyopi), okuma gözlüğü ve progresif camlar üzerine yazılarım burada. Progresif cama alışma süreci, cam türleri ve sık yapılan hatalar da bu sayfada.','Presbiyopi, okuma gözlüğü ve progresif camlar üzerine rehber yazılar ve videolu yazılar. Progresif cama alışma ve sık yapılan hatalar.',REC),
('Güneş gözlüğü','gunes-gozlugu','Güneş gözlüğü rehberi: UV, polarize ve seçim','UV koruması, polarize cam, filtre kategorileri ve güneş gözlüğü seçerken bakılacak işaretler üzerine yazılarım burada.','Güneş gözlüğünde UV koruması, polarize cam ve filtre kategorileri üzerine rehber yazılar, videolu yazılar ve haberler.',['Güneş Gözlüğü Kategorisi','gunes-gozlugu-kategori-okuyucu','Camın üstündeki kategori ne demek?']),
('Çocuk','cocuk-goz-sagligi','Çocuklarda göz sağlığı ve miyopi rehberi','Çocuklarda göz muayenesi, miyopi, göz tembelliği ve gözlüğe alışma üzerine yazılarım burada. Tanı ve tedavi göz hekiminin işidir; ben anne babaların en sık sorduğu soruları anlatıyorum.','Çocuklarda göz muayenesi, miyopi, göz tembelliği ve gözlüğe alışma üzerine rehber yazılar, videolu yazılar ve haberler.',['Çocuk Miyopi Günlüğü','cocuk-miyopi-gunlugu','Dışarıda ve ekranda geçen süreyi izleyin.']),
('Kuru göz ve ekran','kuru-goz-ve-ekran','Kuru göz ve ekran yorgunluğu rehberi','Göz kuruluğu, ekran başında göz yorgunluğu ve mavi ışık üzerine yazılarım burada. Hangi alışkanlığın neye yaradığını kaynaklarıyla anlatıyorum.','Göz kuruluğu, ekran başında göz yorgunluğu ve mavi ışık üzerine rehber yazılar, videolu yazılar ve haberler.',['20-20-20 Zamanlayıcı','20-20-20-ekran-molasi-zamanlayici','Ekran molası için hatırlatıcı kurun.']),
('Glokom','glokom','Glokom (göz tansiyonu) rehberi','Glokom, halk arasındaki adıyla göz tansiyonu, çoğu zaman belirti vermeden ilerleyen bir göz hastalığıdır. Burada glokomun ne olduğunu, muayenede hangi ölçümlerin yapıldığını ve güncel araştırmaları sade bir dille anlatıyorum. Tanı ve tedavi göz hekiminin işidir.','Glokom (göz tansiyonu) nedir, muayenede neler ölçülür? Rehber yazılar, videolu yazılar ve güncel araştırma haberleri tek sayfada.',MUA),
('Katarakt','katarakt','Katarakt rehberi: belirtiler, ameliyat ve mercekler','Katarakt, göz merceğinin zamanla saydamlığını yitirmesidir. Belirtiler, ameliyat süreci ve göz içi mercek türleri üzerine yazılarım burada. Ameliyat kararı ve mercek seçimi göz hekimiyle birlikte verilir.','Katarakt belirtileri, ameliyat süreci ve göz içi mercek türleri üzerine rehber yazılar, videolu yazılar ve güncel araştırma haberleri.',MUA),
('Retina','retina','Retina ve sarı nokta rehberi','Retina, gözün arkasındaki ışığa duyarlı tabakadır. Sarı nokta hastalığı, diyabetin göze etkisi, retina yırtığı ve bu alandaki araştırmalar üzerine yazılarım burada. Ani görme kaybı, ışık çakması ya da görmede perde inmesi gibi belirtilerde beklemeden göz hekimine gidin.','Retina, sarı nokta hastalığı ve diyabetin göze etkisi üzerine rehber yazılar ve güncel araştırma haberleri tek sayfada.',['Amsler Testi','amsler-testi','Çizgilerdeki dalgalanmayı fark edin.']),
('Teknoloji','goz-teknolojisi','Akıllı gözlük ve göz teknolojisi yazıları','Akıllı gözlükler, yapay zekâ ve göz sağlığında kullanılan yeni teknolojiler üzerine yazılarım ve haberler burada.','Akıllı gözlükler, yapay zekâ ve göz sağlığında yeni teknolojiler üzerine rehber yazılar, videolu yazılar ve haberler.',MUA),
('Göz sağlığı','goz-sagligi','Göz sağlığı rehberi: belirtiler ve muayene','Göz muayenesi, sık görülen belirtiler, göz damlaları ve gündelik göz bakımı üzerine yazılarım burada. Bu bilgiler genel bilgidir, muayenenin yerini tutmaz.','Göz muayenesi, sık görülen belirtiler ve gündelik göz bakımı üzerine rehber yazılar, videolu yazılar ve haberler.',MUA),
]
KS={k[0]:k[1] for k in K}
BOL=[('r','Rehber yazılar'),('v','Videolu yazılar'),('h','Haberler ve araştırmalar')]
os.makedirs('sayfalar',exist_ok=True);META={}
for ad,slug,bas,giris,acik,arac in K:
    y=[z for z in Z if ad in z[2]]
    h=f'<div class="yeni">\n<section class="kns" id="c_kn" data-k="{es(ad)}"><nav class="sfy" aria-label="Sayfa yolu"><a href="/search">Yazılar</a><i>/</i><span>{es(ad)}</span></nav><h1>{es(bas)}</h1><p class="by">{es(giris)}</p>'
    for t,b in BOL:
        l=[z for z in y if z[3]==t]
        if not l:continue
        h+=f'\n<div class="knb"><h2>{b}</h2><div class="kart yl ls" id="c_kn-{t}">'+''.join(sat(x,i>=12) for i,x in enumerate(l))+'</div>'
        if len(l)>12:h+=f'<p class="alt"><button type="button" class="dg iki knd" data-t="{t}">Hepsini gösterin</button></p>'
        h+='</div>'
    h+=f'\n<div class="knb"><h2>İlgili araç</h2><div class="ag"><a class="kart as" href="/p/{arac[1]}.html"><b>{es(arac[0])}</b><small>{es(arac[2])}</small></a></div></div>'
    h+='\n<div class="knb"><h2>Diğer konular</h2><div class="kl knk">'+''.join(f'<a href="/p/{s}.html">{es(a)}</a>' for a,s,*_ in K if a!=ad)+'</div></div>'
    h+='\n<p class="knu">Göz hekimi değilim; buradaki yazılar genel bilgi içindir, muayenenin yerini tutmaz. İçeriklerin nasıl hazırlandığı <a href="/p/sorumluluk-reddi.html">Sorumluluk reddi ve editoryal ilke</a> sayfasında yazıyor.</p></section>'
    ld={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","@id":f"{S}/p/{slug}.html#sayfa","url":f"{S}/p/{slug}.html","name":bas,"description":acik,"inLanguage":"tr-TR","isPartOf":{"@id":S+"/#website"},"author":{"@id":S+"/#person"},"mainEntity":{"@type":"ItemList","numberOfItems":len(y),"itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{S}/{x[1]}","name":x[0]} for i,x in enumerate(y)]}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana Sayfa","item":S+"/"},{"@type":"ListItem","position":2,"name":"Yazılar","item":S+"/search"},{"@type":"ListItem","position":3,"name":ad}]}]}
    h+='\n<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>\n</div>'
    open(f'sayfalar/{slug}.html','w').write(h);META[slug]={'ilk_baslik':slug.replace('-',' '),'baslik':bas,'aciklama':acik,'konu':ad,'yazi':len(y),'boyut':len(h)}
    assert len(acik)<=155 and len(bas)<=60,(slug,len(acik),len(bas))
json.dump(META,open('sayfalar/meta.json','w'),ensure_ascii=False,indent=1)
print({k:(v['yazi'],v['boyut']) for k,v in META.items()})
# ---------- şablon yaması
X=open(sys.argv[1]).read();n0=len(X)
def deg(a,b,n=1):
    global X
    assert X.count(a)==n,(a[:70],X.count(a));X=X.replace(a,b)
from urllib.parse import quote
for ad,slug,*_ in K:deg(f'href="/search#konu={quote(ad)}"',f'href="/p/{slug}.html"')
deg("if(kz){kz.textContent=k;kz.href='/search#konu='+encodeURIComponent(k)}","if(kz){kz.textContent=k;kz.href='/p/'+KS[k]+'.html'}")
deg("const AY='Oca Şub","const KS="+json.dumps(KS,ensure_ascii=False,separators=(',',':'))+";\nconst AY='Oca Şub")
JS=open('konu.js').read().strip()
deg("// yazı sayfası\nconst OT=",JS+"\n// yazı sayfası\nconst OT=")
deg("]]></b:skin>",open('konu.css').read()+"\n]]></b:skin>")
from lxml import etree;etree.fromstring(X.encode())
open('tema.xml','w').write(X);print('şablon',n0,'→',len(X))
