#!/usr/bin/env python3
"""SEO çıktıları üretir (kaynak/seo/metin.json + kaynak/araclar/liste.json):
  blogger/seo/tema-bas-seo.xml  -> canlı temada <head> içindeki canonical satırının YERİNE konur
  blogger/seo/tema-ek-seo.html  -> canlı temada </body> önüne (yorum "vizus-seo")
  blogger/seo/sitemap-vizus.xml -> GitHub Pages'ten yayınlanır, Blogger robots.txt'de Sitemap satırı
"""
import json, os, html
from xml.sax.saxutils import escape
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K))
# VIZUS_ALAN + VIZUS_SEO_CIKTI ile başka adres için ayrı klasöre üretilir (kaynak/vizus-app).
S = os.environ.get('VIZUS_ALAN', 'https://vizus.cagataygulumser.com')
SEO = os.environ.get('VIZUS_SEO_CIKTI', 'blogger/seo')
M = json.load(open(os.path.join(K, 'metin.json'), encoding='utf-8'))
L = json.load(open(os.path.join(R, 'kaynak/araclar/liste.json'), encoding='utf-8'))
D = list(M)  # tr en es de pt it ar az fr zh ja ko id ms hi
HL = {'zh': 'zh-Hans'}
hl = lambda l: HL.get(l, l)
DESTEK = {'tr': 'destek', 'en': 'support', 'es': 'soporte', 'de': 'hilfe', 'pt': 'suporte', 'it': 'assistenza', 'ar': 'daam', 'az': 'destek-az'}
TRX = ('ana', 'yz', 'hesap', 'okullar', 'kitap-oku', 'pro-kod', 'android')
def p(s): return f'{S}/p/{s}.html'
GRUP = {
 'ana':     {l: (S + '/' if l == 'tr' else p(l)) for l in D},
 'kitap':   {l: (p('kitap') if l == 'tr' else p('book') if l == 'en' else p('book') + '?lang=' + l) for l in D},
 'yeni':    {l: (p('yenilikler') if l == 'tr' else p('whats-new') if l == 'en' else p('whats-new') + '?lang=' + l) for l in D},
 'destek':  {l: (p(DESTEK[l]) if l in DESTEK else p('support') + '?lang=' + l) for l in D},
 'gizlilik':{l: (p('gizlilik') if l == 'tr' else p('privacy') if l == 'en' else p('privacy-' + l)) for l in D},
 'yz':      {l: (p('yapay-zeka') + ('' if l == 'tr' else '?lang=' + l)) for l in D},
 **{g: {l: (p(g) + ('' if l == 'tr' else '?lang=' + l)) for l in D} for g in ('hesap', 'okullar', 'kitap-oku', 'pro-kod', 'android')},
 'kosullar':{l: (p('kosullar') if l == 'tr' else p('terms') if l == 'en' else p('terms-' + l)) for l in D},
}
def arac_url(l, i): return p('arac') + ('?id=' + i if l == 'tr' else f'?lang={l}&id={i}')
def a(s): return html.escape(s, quote=True)

# ---------- 1) <head> parçası (Blogger XML) ----------
sorgulu = [p('arac'), p('book'), p('whats-new'), p('support'), p('yapay-zeka'), p('hesap'), p('okullar'), p('kitap-oku'), p('pro-kod'), p('android')]
b = ['<!-- vizus-seo-bas (kaynak/seo/uret_seo.py) -->']
b.append("<b:if cond='!(data:view.url.canonical in [" + ', '.join('&quot;%s&quot;' % u for u in sorgulu) + "])'>"
         "<link expr:href='data:view.url.canonical' rel='canonical'/></b:if>")
def kosul(urls):
    urls = sorted(set(u.split('?')[0] for u in urls))
    return "data:view.url.canonical in [" + ', '.join('&quot;%s&quot;' % u for u in urls) + "]"
# hreflang: tüm gruplar
for g, harita in GRUP.items():
    satir = ''.join(f'<link href="{a(u)}" hreflang="{hl(l)}" rel="alternate"/>' for l, u in harita.items())
    satir += f'<link href="{a(harita["tr"] if g in ("ana", "yz") else harita["en"])}" hreflang="x-default" rel="alternate"/>'
    if g in ('kitap', 'yeni', 'destek'):
        # sorgulu sayfalarda (book?lang=xx) liste aynı; sorgusuz canonical'lar üzerinden eşleşir
        b.append(f"<b:if cond='{kosul(harita.values())}'>{satir}</b:if>")
    else:
        b.append(f"<b:if cond='{kosul(harita.values())}'>{satir}</b:if>")
# açıklamalar (sorgusuz sayfalar): TR ana sayfada açıklama zaten var, yalnız og:description eklenir
for l in D:
    u = GRUP['ana'][l]
    meta = (f'<meta content="{a(M[l]["ana"])}" property="og:description"/>' if l == 'tr' else
            f'<meta content="{a(M[l]["ana"])}" name="description"/><meta content="{a(M[l]["ana"])}" property="og:description"/>')
    b.append(f"<b:if cond='data:view.url.canonical == &quot;{u}&quot;'>{meta}</b:if>")
for l, u in (('tr', p('yenilikler')), ('en', p('whats-new'))):
    b.append(f"<b:if cond='data:view.url.canonical == &quot;{u}&quot;'><meta content=\"{a(M[l]['yeni'])}\" name=\"description\"/></b:if>")
for l, u in (('tr', p('kitap')), ('en', p('book'))):
    k = L[l]['arac']['kitap']
    b.append(f"<b:if cond='data:view.url.canonical == &quot;{u}&quot;'><meta content=\"{a(k['ad'] + ': ' + k['kisa'] + '.')}\" name=\"description\"/></b:if>")
# yapılandırılmış veri: ana sayfa grubu, dile göre
for l in D:
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": M[l]['ad'], "alternateName": "Vizus",
          "description": M[l]['ana'], "url": GRUP['ana'][l], "inLanguage": hl(l),
          "operatingSystem": "iOS, iPadOS, Android", "applicationCategory": "EducationalApplication",
          "downloadUrl": "https://apps.apple.com/app/id6839302205", "installUrl": "https://apps.apple.com/app/id6839302205",
          "image": "https://cagataygulumser.github.io/vizus/ikon-512.png",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    if l == 'tr': ld['offers']['priceCurrency'] = 'TRY'
    js = json.dumps(ld, ensure_ascii=False, separators=(',', ':'))
    b.append(f"<b:if cond='data:view.url.canonical == &quot;{GRUP['ana'][l]}&quot;'><script type='application/ld+json'>{escape(js)}</script></b:if>")
# site adı (Google arama sonucunda "Vizus" görünsün): yalnız kök adreste WebSite verisi, her sayfada og:site_name
site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Vizus", "alternateName": ["Vizus App"], "url": S + "/"}
b.append("<!-- vizus-site-adi --><meta content='Vizus' property='og:site_name'/>"
         f"<b:if cond='data:view.url.canonical == &quot;{S}/&quot;'><script type='application/ld+json'>{json.dumps(site, separators=(',', ':'))}</script></b:if>")
os.makedirs(os.path.join(R, SEO), exist_ok=True)
open(os.path.join(R, SEO, 'tema-bas-seo.xml'), 'w', encoding='utf-8').write('\n'.join(b) + '\n')

# paylaşım görseli: Türkçe sayfalarda tr, kalanında İngilizce kapak (canlı temadaki tek og:image satırının yerine).
# DİKKAT: liste kısa tutulur; 50 adreslik "in [...]" listesi Blogger'da tüm siteye HTTP 500 verdirdi (22 Ara 2026).
turkce = [S + '/'] + [p(x) for x in ('destek', 'kitap', 'yenilikler', 'gizlilik', 'kosullar', 'arac', 'yapay-zeka', 'hesap', 'okullar', 'kitap-oku', 'pro-kod', 'android', 'kullanim-kilavuzu')]
og = lambda d: f"<meta content='https://cagataygulumser.github.io/vizus/img/paylasim-{d}.jpg' property='og:image'/>"
open(os.path.join(R, SEO, 'tema-og-gorsel.xml'), 'w', encoding='utf-8').write(
    f"<b:if cond='{kosul(turkce)}'>{og('tr')}<b:else/>{og('en')}</b:if>\n")

# ---------- 2) </body> öncesi JS ----------
yalniz_tr = [i for i in L['tr']['arac'] if i not in L['en']['arac']]
veri = {'d': D, 'm': {l: M[l]['arac'] for l in D}, 't': yalniz_tr}
JS = r"""(function(){
 var V=%s,S=%s,q=new URLSearchParams(location.search),yol=location.pathname;
 function meta(ad,ic,ozel){var s=ozel?'meta[property="'+ad+'"]':'meta[name="'+ad+'"]',m=document.head.querySelector(s);if(!m){m=document.createElement('meta');m.setAttribute(ozel?'property':'name',ad);document.head.appendChild(m);}m.setAttribute('content',ic);}
 function link(rel,href,hl){var m=document.createElement('link');m.rel=rel;m.href=href;if(hl)m.hreflang=hl;document.head.appendChild(m);return m;}
 function kanon(u){var c=document.head.querySelector('link[rel="canonical"]')||link('canonical',u);c.href=u;meta('og:url',u,1);}
 var l=q.get('lang');if(V.d.indexOf(l)<0)l=null;
 if(yol==='/p/arac.html'){
  var dil=l||'tr',id=q.get('id');if(id&&!/^[a-z0-9-]+$/.test(id))id=null;
  if(id){
   kanon(S+yol+(dil==='tr'?'?id='+id:'?lang='+dil+'&id='+id));
   (V.t.indexOf(id)>=0?['tr']:V.d).forEach(function(x){link('alternate',S+yol+(x==='tr'?'?id='+id:'?lang='+x+'&id='+id),x==='zh'?'zh-Hans':x);});
   var n=0,t=setInterval(function(){var h=document.querySelector('.arac-k h1'),g=document.querySelector('.arac-k p.giris');
    if(h&&g){clearInterval(t);var ad=h.childNodes,ttl='';for(var i=0;i<ad.length;i++)if(ad[i].nodeType===3)ttl+=ad[i].textContent;ttl=ttl.replace(/\s+/g,' ').trim();
     document.title=ttl+' \u00b7 Vizus';meta('og:title',ttl+' \u00b7 Vizus',1);var ac=g.textContent.replace(/\s+/g,' ').trim();if(ac.length>155)ac=ac.slice(0,152).replace(/\s\S*$/,'')+'\u2026';meta('description',ac);meta('og:description',ac,1);}
    else if(++n>60)clearInterval(t);},150);
  }else{kanon(S+yol+(dil==='tr'?'':'?lang='+dil));meta('description',V.m[dil]);meta('og:description',V.m[dil],1);
   V.d.forEach(function(x){link('alternate',S+yol+(x==='tr'?'':'?lang='+x),x==='zh'?'zh-Hans':x);});}
 }else if(/^\/p\/(yapay-zeka|hesap|okullar|kitap-oku|pro-kod|android)\.html$/.test(yol)){kanon(S+yol+(l&&l!=='tr'?'?lang='+l:''));
 }else if(yol==='/p/book.html'||yol==='/p/whats-new.html'||yol==='/p/support.html'){
  kanon(S+yol+(l&&l!=='en'?'?lang='+l:''));
 }
})();"""
ek = ('<!-- vizus-seo (kaynak/seo/uret_seo.py) -->\n<script>//<![CDATA[\n'
      + JS % (json.dumps(veri, ensure_ascii=False, separators=(',', ':')), "'%s'" % S) + '\n//]]></script>\n')
open(os.path.join(R, SEO, 'tema-ek-seo.html'), 'w', encoding='utf-8').write(ek)

# ---------- 3) site haritası ----------
x = ['<?xml version="1.0" encoding="UTF-8"?>',
     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
def ekle(harita, xdef):
    alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{hl(k)}" href="{escape(u)}"/>' for k, u in harita.items())
    alt += f'<xhtml:link rel="alternate" hreflang="x-default" href="{escape(xdef)}"/>'
    for u in harita.values(): x.append(f'<url><loc>{escape(u)}</loc>{alt}</url>')
for g, h in GRUP.items(): ekle(h, h['tr'] if g in TRX else h['en'])
ekle({l: p('arac') + ('' if l == 'tr' else '?lang=' + l) for l in D}, p('arac') + '?lang=en')
for i in L['tr']['arac']:
    h = {l: arac_url(l, i) for l in D if i in L[l]['arac']}
    ekle(h, h.get('en', h['tr']))
x.append('</urlset>')
open(os.path.join(R, SEO, 'sitemap-vizus.xml'), 'w', encoding='utf-8').write('\n'.join(x) + '\n')
print('tamam:', len(x) - 3, 'URL')
