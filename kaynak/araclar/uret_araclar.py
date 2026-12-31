#!/usr/bin/env python3
"""Araç tanıtım sayfaları: blogger/araclar/<dil>/<id>.html (+ index.html) ve Blogger sayfası blogger/sayfalar/arac.html.
Metinler kaynak/araclar/metin/<dil>.json; ad, kısa açıklama, grup, PRO bilgisi liste.json'dan (yayındaki 1.4 sayfalarından).
Çalıştır: python3 kaynak/araclar/uret_araclar.py [REF]   (REF: jsDelivr'de sabitlenecek commit; yoksa vizus-site)"""
import json, os, sys, html
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(B))
e = html.escape
VARLIK = 'https://cagataygulumser.github.io/vizus/'
DIL = ['tr','en','es','de','pt','it','ar','az','fr','zh','ja','ko','id','ms','hi']
ROZET = {'tr': 'black-tr-tr'}
L = json.load(open(os.path.join(B, 'liste.json'), encoding='utf-8'))
ET = json.load(open(os.path.join(B, 'etiket.json'), encoding='utf-8'))
MAGAZA = 'https://apps.apple.com/%sapp/id6839302205'
REF = sys.argv[1] if len(sys.argv) > 1 else 'vizus-site'
PRO_YALNIZ = {'musteridosya', 'defter'}  # PRO listesinde; günlük deneme sözü verilmez
YENI21 = json.load(open(os.path.join(B, 'yeni21.json'), encoding='utf-8'))  # 2.1 notları (kaynak/surum21/arac21.py)
NOTLU = {'prizmali'}  # erişimi 2.1 notunda yazar; "Ücretsiz araç" denmez
GORME_TESTI = {'test', 'anket', 'muayene', 'sasilik'}  # bu gruplarda "muayenenin yerini tutmaz" notu

def metin(d):
    p = os.path.join(B, 'metin', d + '.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def var(yol): return os.path.exists(os.path.join(K, yol))

def gorsel(d, i, ad):
    """Öncelik: iPad yatay (img/araclar/<dil>/<id>-N.jpg) > eski iPad dikey > telefon > simge."""
    yat = [f'img/araclar/{d}/{i}-{n}.jpg' for n in (1, 2, 3) if var(f'img/araclar/{d}/{i}-{n}.jpg')]
    if yat:
        ilk = f'<div class="cihaz tablet yatay"><div class="ekran"><img src="{VARLIK}{yat[0]}" alt="{e(ad)}" width="1210" height="841" /></div></div>'
        diger = ''.join(f'<div class="cihaz tablet yatay"><div class="ekran"><img src="{VARLIK}{y}" alt="" width="1210" height="841" loading="lazy" /></div></div>' for y in yat[1:])
        return ilk, diger
    for y, sinif, w, h in ((f'img/{d}-ipad-{i}.jpg', 'tablet', 834, 1210), (f'img/{d}-{i}-0.jpg', 'telefon', 660, 1434)):
        if var(y):
            return f'<div class="cihaz {sinif}"><div class="ekran"><img src="{VARLIK}{y}" alt="{e(ad)}" width="{w}" height="{h}" /></div></div>', ''
    return f'<div class="arac-simge"><img src="{VARLIK}img/ikon/{i}.webp" alt="" width="160" height="160" /></div>', ''

def bag(d, i): return '/p/arac.html?' + ('' if d == 'tr' else f'lang={d}&amp;') + f'id={i}'

def rozet(d):
    r = ROZET.get(d, 'black-en-us')
    return f'<a class="as-rozet buyuk" href="{MAGAZA % ("tr/" if d == "tr" else "")}"><img src="{VARLIK}img/rozet/{r}.svg" alt="App Store" width="120" height="40" /></a>'

def sayfa(d, i, a, m, et):
    ad = a['ad']; ilk, diger = gorsel(d, i, ad)
    pro = '<i class="pro">PRO</i>' if a['pro'] else ''
    notlar = [et['pro_yalniz'] if i in PRO_YALNIZ else et['pro_n'] if a['pro'] else et['oyun_n'] if a.get('sinirli') else et['ucretsiz_n']]
    if i in NOTLU: notlar = []
    ana = L[d]['arac'].get(a.get('ic'))  # başka bir aracın içinde açılan araç
    ic_not = f'<p class="arac-ic"><a href="{bag(d, a["ic"])}"><img src="{VARLIK}img/ikon/{a["ic"]}.webp" alt="" width="32" height="32" /><span>{e(et["ic_n"].format(x=ana["ad"]))}</span></a></p>' if ana else ''
    if a['grup'] in GORME_TESTI: notlar.append(et['egitim_n'])
    h = f'''<section class="kahraman arac-k"><div class="kahraman-yazi">
<p class="ust-yazi"><a href="{'/p/arac.html' + ('' if d == 'tr' else '?lang=' + d)}">{e(et['tum'])}</a> · {e(L[d]['grup'][a['grup']])}</p>
<h1><img class="ai" src="{VARLIK}img/ikon/{i}.webp" alt="" width="56" height="56" />{e(ad)} {pro}</h1>
<p class="giris">{e(m.get('ne') or a['kisa'])}</p>
{ic_not}<p class="arac-not">{' · '.join(e(n) for n in notlar)}</p>
{rozet(d)}
</div><div class="kahraman-gorsel">{ilk}</div></section>'''
    if m.get('ozellik'):
        h += f'<section class="izgara"><h2>{e(et["ne_b"])}</h2><div class="uclu{" dortlu" if len(m["ozellik"]) == 4 else ""}">' + ''.join(f'<div><h3>{e(b)}</h3><p>{e(t)}</p></div>' for b, t in m['ozellik']) + '</div></section>'
    if i in YENI21[d]['n']:
        n21 = YENI21[d]['n'][i]
        h += f'<section class="izgara"><h2>{e(YENI21[d]["b"])}</h2><div class="uclu">' + ''.join(f'<div><h3>{e(b)}</h3><p>{e(t)}</p></div>' for b, t in n21) + '</div></section>'
    if diger: h += f'<section class="arac-galeri">{diger}</section>'
    if var(f'img/araclar/{d}/{i}.mp4') or var(f'img/araclar/en/{i}.mp4'):
        v = f'img/araclar/{d}/{i}.mp4' if var(f'img/araclar/{d}/{i}.mp4') else f'img/araclar/en/{i}.mp4'
        h += f'<section class="arac-video"><h2>{e(et["video_b"])}</h2><video src="{VARLIK}{v}" controls="controls" muted="muted" playsinline="playsinline" preload="metadata"></video></section>'
    def liste(baslik, es):
        return f'<section class="arac-benzer"><h2>{e(baslik)}</h2><ul class="arac ikonlu">' + ''.join(
            f'<li><a href="{bag(d, j)}"><img class="ai" src="{VARLIK}img/ikon/{j}.webp" alt="" width="38" height="38" loading="lazy" /><div><b>{e(b["ad"])}</b>{" <i class=\"pro\">PRO</i>" if b["pro"] else ""}<span>{e(b["kisa"])}</span></div></a></li>' for j, b in es) + '</ul></section>'
    icinde = [(j, b) for j, b in L[d]['arac'].items() if b.get('ic') == i]
    if icinde: h += liste(et['ic_b'], icinde)
    if m.get('nasil'):
        h += f'<section class="arac-adim"><h2>{e(et["nasil_b"])}</h2><ol>' + ''.join(f'<li>{e(s)}</li>' for s in m['nasil']) + '</ol></section>'
    es = [(j, b) for j, b in L[d]['arac'].items() if b['grup'] == a['grup'] and j != i and not b.get('ic')]
    if es: h += liste(et['benzer_b'], es)
    h += f'<section class="son">{rozet(d)}</section>'
    return h

from dizin import dizin as _dizin
def dizin(d, et): return _dizin(d, et, L, bag, VARLIK, rozet)

def eski_dizin(d, et):
    h = f'<section class="metin arac-dizin"><h1>{e(et["liste_b"])}</h1><p class="giris">{e(et["liste_alt"])}</p>'
    for gid, gad in L[d]['grup'].items():
        ar = [(j, b) for j, b in L[d]['arac'].items() if b['grup'] == gid]
        h += f'<h2>{e(gad)}</h2><ul class="arac ikonlu">' + ''.join(f'<li><a href="{bag(d, j)}"><img class="ai" src="{VARLIK}img/ikon/{j}.webp" alt="" width="38" height="38" loading="lazy" /><div><b>{e(b["ad"])}</b>{" <i class=\"pro\">PRO</i>" if b["pro"] else ""}<span>{e(b["kisa"])}</span></div></a></li>' for j, b in ar) + '</ul>'
    return h + '</section>'

CSS = open(os.path.join(B, 'arac.css'), encoding='utf-8').read()
def yukleyici():
    et = {d: {k: ET.get(d, ET['en'])[k] for k in ('yok', 'yukleniyor', 'tum')} for d in DIL}
    return f'''<div id="vizus-arac" class="arac-sayfa"><p class="arac-yuk">…</p></div>
<style>{CSS}</style>
<script>
(function(){{
 var q=new URLSearchParams(location.search), DL={json.dumps(DIL)}, ET={json.dumps(et, ensure_ascii=False)};
 var l=(q.get('lang')||document.documentElement.lang||'tr').slice(0,2); if(DL.indexOf(l)<0) l='en';
 var id=(q.get('id')||'').replace(/[^a-z0-9-]/g,'')||'index', kok=document.getElementById('vizus-arac');
 kok.firstChild.textContent=ET[l].yukleniyor;
 if(l==='ar') kok.setAttribute('dir','rtl');
 var ref='{REF}', yol='/blogger/araclar/'+l+'/'+id+'.html';
 function al(u){{return fetch(u).then(function(r){{if(!r.ok)throw Error(r.status);return r.text();}});}}
 al('https://cagataygulumser.github.io/vizus'+yol+'?v='+ref.slice(0,8))
  .catch(function(){{return al('https://raw.githubusercontent.com/cagataygulumser/vizus/'+ref+yol);}})
  .then(function(t){{kok.innerHTML=t; kok.querySelectorAll('script').forEach(function(s){{var n=document.createElement('script');n.text=s.textContent;s.parentNode.replaceChild(n,s);}}); var h=kok.querySelector('h1'); if(h) document.title=h.textContent.trim()+' · Vizus'; window.scrollTo(0,0);}})
  .catch(function(){{kok.innerHTML='<p class="arac-yuk">'+ET[l].yok+' <a href="/p/arac.html'+(l==='tr'?'':'?lang='+l)+'">'+ET[l].tum+'</a></p>';}});
}})();
</script>'''

TEMA_EK_BAS = """<!-- vizus-arac-dil (kaynak/araclar/uret_araclar.py) -->
<script>//<![CDATA[
(function(){if(!/^\\/p\\/(arac|yapay-zeka|hesap|okullar|kitap-oku|pro-kod)\\.html$/.test(location.pathname))return;var l=new URLSearchParams(location.search).get('lang')||'tr';if(/^(tr|en|es|de|pt|it|ar|az|fr|zh|ja|ko|id|ms|hi)$/.test(l))try{localStorage.setItem('vizus-dil',l)}catch(e){}})();
//]]></script>
"""


def tema_ek():
    """Temaya </body> öncesine eklenir: araç listelerini sayfalara bağlar, menüye "Araçlar" ekler."""
    menu = {d: ET[d]['menu'] for d in DIL}
    return """<!-- vizus-arac-bag (kaynak/araclar/uret_araclar.py) -->
<style>.arac-bag{display:contents;color:inherit;text-decoration:none}ul.arac li:has(.arac-bag){cursor:pointer;border-radius:12px;transition:background .15s}ul.arac li:has(.arac-bag):hover{background:rgba(47,134,255,.08)}</style>
<script>//<![CDATA[
(function(){
 var M=%s;
 function dil(){var l=(document.documentElement.lang||'tr').slice(0,2);return M[l]?l:'en';}
 function yol(l,id){return '/p/arac.html'+(l==='tr'?(id?'?id='+id:''):'?lang='+l+(id?'&id='+id:''));}
 function bagla(){
  var l=dil();
  document.querySelectorAll('li').forEach(function(li){
   if(li.querySelector('.arac-bag')||li.closest('#vizus-arac')||li.closest('a'))return;
   var im=li.querySelector('img.ai[src*="/ikon/"]'); if(!im)return;
   var id=(im.getAttribute('src').match(/ikon\\/([a-z0-9-]+)\\.webp/)||[])[1]; if(!id)return;
   var a=document.createElement('a');a.className='arac-bag';a.href=yol(l,id);
   while(li.firstChild)a.appendChild(li.firstChild);li.appendChild(a);
  });
  document.querySelectorAll('header.ust nav').forEach(function(n){
   if(n.querySelector('.menu-arac'))return;
   var a=document.createElement('a');a.className='menu-arac';a.href=yol(l,'');
   a.innerHTML='<svg class="mi" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/></svg><span></span>';
   a.lastChild.textContent=M[l];
   if(location.pathname==='/p/arac.html')a.setAttribute('aria-current','page');
   var ilk=n.children[1]; n.insertBefore(a,ilk||null);
  });
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(bagla,60);});else setTimeout(bagla,60);
 window.addEventListener('load',function(){setTimeout(bagla,200);});
})();
//]]></script>""" % json.dumps(menu, ensure_ascii=False)

if __name__ == '__main__':
    n = 0
    for d in DIL:
        m = metin(d); et = ET.get(d)
        if not et: continue
        cik = os.path.join(K, 'blogger', 'araclar', d); os.makedirs(cik, exist_ok=True)
        for i, a in L[d]['arac'].items():
            open(os.path.join(cik, i + '.html'), 'w', encoding='utf-8').write(sayfa(d, i, a, m.get(i, {}), et)); n += 1
        open(os.path.join(cik, 'index.html'), 'w', encoding='utf-8').write(dizin(d, et))
    open(os.path.join(K, 'blogger', 'sayfalar', 'arac.html'), 'w', encoding='utf-8').write(yukleyici())
    open(os.path.join(K, 'blogger', 'araclar', 'tema-ek.html'), 'w', encoding='utf-8').write(tema_ek())
    # Canlı temada <head> hemen sonrasına (dil betiğinden ÖNCE): araç sayfasında ?lang'ı temanın dil tercihine yazar
    open(os.path.join(K, 'blogger', 'araclar', 'tema-ek-bas.html'), 'w', encoding='utf-8').write(TEMA_EK_BAS)
    print('araç sayfası:', n)
