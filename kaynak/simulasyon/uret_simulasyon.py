#!/usr/bin/env python3
"""Ana sayfalara (/, /p/<dil>.html) "Simülasyonlar" galerisi ekleyen tema eki üretir.
Çıktı: blogger/simulasyon/tema-ek-simulasyon.html (canlı temada </body> önüne, yorum "vizus-simulasyon").
Görseller: img/simulasyon/<dil>/<ad>.jpg (GitHub Pages)."""
import json, os
K = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(K))
metin = json.load(open(os.path.join(K, 'metin.json'), encoding='utf-8'))
liste = json.load(open(os.path.join(R, 'kaynak/araclar/liste.json'), encoding='utf-8'))
# (görsel, araç id, yapay zekâ görseli mi, fotoğrafçı)
KART = [('studyo-1', 'studyo', False, 'Nafinia Putra'), ('gorus-1', 'gorus', False, 'Ben Garratt'),
        ('gorus-2', 'gorus', False, 'Ben Garratt'), ('studyo-3', 'studyo', True, None),
        ('surucu-1', 'surucu', True, None), ('iol-1', 'iol', False, None),
        ('studyo-2', 'studyo', False, None), ('simulator-2', 'simulator', False, None)]
veri = {}
for l, m in metin.items():
    assert len(m['k']) == len(KART), l
    ad = liste[l]['arac']
    veri[l] = {'b': m['baslik'], 'g': m['giris'], 'n': m['not'], 'ai': m['ai'], 'f': m['foto'],
               'k': [[g, i, ad[i]['ad'], m['k'][j], 1 if y else 0, f or ''] for j, (g, i, y, f) in enumerate(KART)]}
for g, *_ in KART:
    for l in metin:
        assert os.path.exists(os.path.join(R, f'img/simulasyon/{l}/{g}.jpg')), (l, g)
CSS = """.simulasyon .sim-iz{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:18px;margin-top:8px}
.simulasyon .sim-k{display:flex;flex-direction:column;background:#fff;border:1px solid #e2e7f1;border-radius:18px;overflow:hidden;color:inherit;text-decoration:none;box-shadow:0 10px 30px -18px rgba(10,40,90,.35);transition:transform .15s,box-shadow .15s}
.simulasyon .sim-k:hover{transform:translateY(-2px);box-shadow:0 16px 36px -18px rgba(10,40,90,.5)}
.simulasyon .sim-k img{display:block;width:100%;height:auto;aspect-ratio:960/548;object-fit:cover;background:#0b1d40}
.simulasyon .sim-y{display:flex;flex-direction:column;gap:6px;padding:14px 16px 16px;flex:1}
.simulasyon .sim-arac{font:700 11px/1.2 var(--baslik,inherit);letter-spacing:.08em;text-transform:uppercase;color:#0A5FD1}
.simulasyon .sim-bas{font:600 16px/1.35 var(--govde,inherit);color:#0f1b3d}
.simulasyon .sim-kun{display:block;width:auto;height:auto;font-size:12px;line-height:1.35;color:#5a6682;margin-top:auto;padding-top:4px}
.simulasyon .sim-kun.ai{align-self:flex-start;max-width:100%;background:#fff6c7;color:#5c4a00;border-radius:6px;padding:3px 8px}
.simulasyon .sim-not{font-size:14px;color:#5a6682;margin-top:18px}"""
JS = """(function(){
 var V=%s,B='https://cagataygulumser.github.io/vizus/img/simulasyon/';
 function dil(){var l=(document.documentElement.lang||'tr').slice(0,2);return V[l]?l:'en';}
 function anaSayfa(){var p=location.pathname;if(p==='/'||p==='')return true;var m=p.match(/^\\/p\\/([a-z]{2})\\.html$/);return !!(m&&V[m[1]]);}
 function yol(l,id){return '/p/arac.html'+(l==='tr'?'?id='+id:'?lang='+l+'&id='+id);}
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
 function kur(){
  if(!anaSayfa()||document.querySelector('section.simulasyon'))return true;
  var hedef=document.querySelector('section.ekranlar');if(!hedef)return false;
  var l=dil(),v=V[l],s=el('section','simulasyon');s.id='simulasyonlar';
  s.appendChild(el('h2',null,v.b));s.appendChild(el('p','giris',v.g));
  var iz=el('div','sim-iz');
  v.k.forEach(function(k){
   var a=el('a','sim-k');a.href=yol(l,k[1]);
   var im=document.createElement('img');im.src=B+l+'/'+k[0]+'.jpg';im.alt=k[3];im.width=960;im.height=548;im.loading='lazy';im.decoding='async';a.appendChild(im);
   var y=el('span','sim-y');y.appendChild(el('span','sim-arac',k[2]));y.appendChild(el('span','sim-bas',k[3]));
   if(k[4])y.appendChild(el('span','sim-kun ai',v.ai));else if(k[5])y.appendChild(el('span','sim-kun',v.f+': '+k[5]+' / Unsplash'));
   a.appendChild(y);iz.appendChild(a);
  });
  s.appendChild(iz);s.appendChild(el('p','sim-not',v.n));
  hedef.parentNode.insertBefore(s,hedef);return true;
 }
 function dene(){if(kur())return;var n=0,t=setInterval(function(){if(kur()||++n>40)clearInterval(t);},250);}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',dene);else dene();
})();"""
html = ('<!-- vizus-simulasyon (kaynak/simulasyon/uret_simulasyon.py) -->\n<style>' + CSS + '</style>\n<script>//<![CDATA[\n'
        + JS % json.dumps(veri, ensure_ascii=False, separators=(',', ':')) + '\n//]]></script>\n')
os.makedirs(os.path.join(R, 'blogger/simulasyon'), exist_ok=True)
open(os.path.join(R, 'blogger/simulasyon/tema-ek-simulasyon.html'), 'w', encoding='utf-8').write(html)
print('yazıldı', len(html), 'bayt')
