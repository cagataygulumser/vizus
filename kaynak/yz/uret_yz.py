#!/usr/bin/env python3
"""'Vizus'ta yapay zekâ' sayfası (15 dil).
Çıktı: blogger/yz/<dil>.html (gövde, GitHub Pages'ten yüklenir), blogger/yz/tema-ek-yz.html (canlı temada </body> önüne,
yorum "vizus-yz"), blogger/yz/sayfa.html (Blogger'daki "yapay-zeka" sayfasının gövdesi)."""
import json, os, re, html
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K))
M = json.load(open(os.path.join(K, 'metin.json'), encoding='utf-8'))
L = json.load(open(os.path.join(R, 'kaynak/araclar/liste.json'), encoding='utf-8'))
E = 'vizus@cagataygulumser.com'
os.makedirs(os.path.join(R, 'blogger/yz'), exist_ok=True)
def arac_url(l, i): return '/p/arac.html' + ('?id=' + i if l == 'tr' else f'?lang={l}&amp;id={i}')
for l, m in M.items():
    def yer(t):
        def f(x):
            k = x.group(1)
            if k == 'eposta': return f'<a href="mailto:{E}">{E}</a>'
            return f'<a href="{arac_url(l, k)}">{html.escape(L[l]["arac"][k]["ad"])}</a>'
        return re.sub(r'\{([a-z0-9-]+)\}', f, html.escape(t, quote=False))
    g = [f'<article class="yz-sayfa"><h1>{html.escape(m["h1"])}</h1>', f'<p class="giris">{html.escape(m["giris"])}</p>']
    for b, t in m['b']:
        g.append(f'<section><h2>{html.escape(b)}</h2><p>{yer(t)}</p></section>')
    g.append(f'<p class="yz-tarih">{html.escape(m["tarih"])}</p></article>')
    assert '{' not in ''.join(g), l
    open(os.path.join(R, f'blogger/yz/{l}.html'), 'w', encoding='utf-8').write('\n'.join(g) + '\n')
veri = {l: [m['bag'], m['h1'], m['not']] for l, m in M.items()}
JS = r"""(function(){
 var V=%s,B='https://cagataygulumser.github.io/vizus/blogger/yz/',Y='/p/yapay-zeka.html';
 var q=new URLSearchParams(location.search).get('lang');
 function dil(){if(location.pathname===Y&&V[q])return q;var l=(document.documentElement.lang||'tr').slice(0,2);return V[l]?l:'en';}
 function yol(l){return Y+(l==='tr'?'':'?lang='+l);}
 function alt(){var l=dil();document.querySelectorAll('footer.alt .alt-bag').forEach(function(p){if(p.querySelector('.yz-bag'))return;
  var a=document.createElement('a');a.className='yz-bag';a.href=yol(l);a.textContent=V[l][0];p.appendChild(document.createTextNode(' \u00b7 '));p.appendChild(a);});
  var n=document.querySelector('section.simulasyon .sim-not');if(n&&!n.querySelector('a')){var a=document.createElement('a');a.href=yol(l);a.textContent=V[l][2];n.appendChild(document.createTextNode(' '));n.appendChild(a);}}
 function sayfa(){if(location.pathname!==Y)return;var l=dil();document.documentElement.lang=l==='zh'?'zh-Hans':l;document.documentElement.dir=l==='ar'?'rtl':'ltr';
  document.title=V[l][1]+' \u00b7 Vizus';
  fetch(B+l+'.html').then(function(r){if(!r.ok)throw 0;return r.text();}).catch(function(){return fetch('https://raw.githubusercontent.com/cagataygulumser/vizus/vizus-site/blogger/yz/'+l+'.html').then(function(r){return r.text();});}).then(function(t){
   var h=document.getElementById('vizus-yz')||document.querySelector('main');if(!h)return;var k=document.createElement('div');k.className='sayfa-govde';k.innerHTML=t;h.replaceChildren(k);});}
 function bas(){alt();sayfa();var n=0,t=setInterval(function(){alt();if(++n>20)clearInterval(t);},300);}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',bas);else bas();
})();"""
CSS = ".yz-sayfa section{margin-top:28px}.yz-sayfa h2{font-size:clamp(20px,2.6vw,26px);margin-bottom:8px}.yz-sayfa p{max-width:42em;line-height:1.6}.yz-tarih{color:#5a6682;font-size:14px;margin-top:30px}.sim-not a{color:#0A5FD1}"
ek = ('<!-- vizus-yz (kaynak/yz/uret_yz.py) -->\n<style>' + CSS + '</style>\n<script>//<![CDATA[\n'
      + JS % json.dumps(veri, ensure_ascii=False, separators=(',', ':')) + '\n//]]></script>\n')
open(os.path.join(R, 'blogger/yz/tema-ek-yz.html'), 'w', encoding='utf-8').write(ek)
open(os.path.join(R, 'blogger/yz/sayfa.html'), 'w', encoding='utf-8').write('<div id="vizus-yz"></div>\n')
print('tamam', len(M))
