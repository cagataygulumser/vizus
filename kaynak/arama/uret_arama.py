"""Site araması: blogger/arama/<dil>.json (araçlar) + blogger/arama/tema-ek-arama.html (canlı temaya </body> önüne eklenir).
Araç verisi kaynak/araclar/liste.json'dan; sayfa bağlantıları çalışırken sayfanın kendi menü/alt bilgi bağlantılarından okunur.
Çalıştır: python3 kaynak/arama/uret_arama.py"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L = json.load(open(os.path.join(R, 'kaynak/araclar/liste.json')))
for l, v in L.items():
    g = v['grup']
    out = [[i, a['ad'], a['kisa'], g.get(a['grup'], ''), 1 if a['pro'] else 0]
           for i, a in v['arac'].items() if os.path.exists(os.path.join(R, f'blogger/araclar/{l}/{i}.html'))]
    json.dump(out, open(os.path.join(R, f'blogger/arama/{l}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(l, len(out))
M = {  # ara, yer tutucu, sonuç yok, araçlar, sayfalar, kapat
 'tr': ['Ara', 'Araç veya sayfa ara', 'Sonuç bulunamadı', 'Araçlar', 'Sayfalar', 'Kapat'],
 'en': ['Search', 'Search tools and pages', 'No results', 'Tools', 'Pages', 'Close'],
 'es': ['Buscar', 'Buscar herramientas y páginas', 'Sin resultados', 'Herramientas', 'Páginas', 'Cerrar'],
 'de': ['Suchen', 'Werkzeuge und Seiten suchen', 'Keine Treffer', 'Werkzeuge', 'Seiten', 'Schließen'],
 'pt': ['Buscar', 'Buscar ferramentas e páginas', 'Nenhum resultado', 'Ferramentas', 'Páginas', 'Fechar'],
 'it': ['Cerca', 'Cerca strumenti e pagine', 'Nessun risultato', 'Strumenti', 'Pagine', 'Chiudi'],
 'ar': ['بحث', 'ابحث عن أداة أو صفحة', 'لا توجد نتائج', 'الأدوات', 'الصفحات', 'إغلاق'],
 'az': ['Axtar', 'Alət və ya səhifə axtar', 'Nəticə tapılmadı', 'Alətlər', 'Səhifələr', 'Bağla'],
 'fr': ['Rechercher', 'Rechercher un outil ou une page', 'Aucun résultat', 'Outils', 'Pages', 'Fermer'],
 'zh': ['搜索', '搜索工具和页面', '没有结果', '工具', '页面', '关闭'],
 'ja': ['検索', 'ツールやページを検索', '見つかりませんでした', 'ツール', 'ページ', '閉じる'],
 'ko': ['검색', '도구와 페이지 검색', '결과가 없습니다', '도구', '페이지', '닫기'],
 'id': ['Cari', 'Cari alat dan halaman', 'Tidak ada hasil', 'Alat', 'Halaman', 'Tutup'],
 'ms': ['Cari', 'Cari alat dan halaman', 'Tiada hasil', 'Alat', 'Halaman', 'Tutup'],
 'hi': ['खोजें', 'टूल और पेज खोजें', 'कोई परिणाम नहीं', 'टूल', 'पेज', 'बंद करें'],
}
JS = r"""
(function(){
 var M=@@M@@, P='https://cagataygulumser.github.io/vizus/', V={}, ac=false;
 function dil(){var l=(document.documentElement.lang||'tr').slice(0,2);return M[l]?l:'en';}
 function yol(l,id){return '/p/arac.html'+(l==='tr'?'?id='+id:'?lang='+l+'&id='+id);}
 function sade(s){return (s||'').toLocaleLowerCase('tr').replace(/ı/g,'i').normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
 function gorunur(e){return e&&e.offsetParent!==null;}
 function sayfalar(){var o=[],g={};
  document.querySelectorAll('header.ust nav a, footer.alt .alt-bag a').forEach(function(a){if(!gorunur(a))return;var t=a.textContent.trim(),h=a.getAttribute('href');
   if(!t||!h||/^mailto:/.test(h)||g[h])return;g[h]=1;o.push({t:t,h:h});});return o;}
 var kat,inp,lst,bos,idx=0,res=[];
 function kur(){
  if(kat)return; var l=dil(),m=M[l];
  kat=document.createElement('div');kat.id='vz-ara';kat.setAttribute('role','dialog');kat.setAttribute('aria-modal','true');kat.setAttribute('aria-label',m[0]);kat.hidden=true;
  kat.innerHTML='<div class="vz-pen"><div class="vz-ust"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><input type="search" autocomplete="off" spellcheck="false" enterkeyhint="go"><button type="button" class="vz-kapat"></button></div><div class="vz-lst" role="listbox"></div><p class="vz-bos" hidden></p></div>';
  document.body.appendChild(kat);
  inp=kat.querySelector('input');lst=kat.querySelector('.vz-lst');bos=kat.querySelector('.vz-bos');
  inp.placeholder=m[1];inp.setAttribute('aria-label',m[1]);bos.textContent=m[2];
  var k=kat.querySelector('.vz-kapat');k.textContent=m[5];k.addEventListener('click',kapat);
  kat.addEventListener('click',function(e){if(e.target===kat)kapat();});
  inp.addEventListener('input',function(){idx=0;ciz();});
  inp.addEventListener('keydown',function(e){
   if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!res.length)return;idx=(idx+(e.key==='ArrowDown'?1:res.length-1))%res.length;isaret();}
   else if(e.key==='Enter'){var r=res[idx];if(r)location.href=r.h;}
   else if(e.key==='Escape'){kapat();}
  });
 }
 function veri(l,f){if(V[l])return f(V[l]);fetch(P+'blogger/arama/'+l+'.json').then(function(r){return r.json()}).then(function(j){V[l]=j;f(j);}).catch(function(){V[l]=[];f([]);});}
 function ciz(){
  var l=dil(),m=M[l],q=sade(inp.value.trim()),pg=sayfalar();
  veri(l,function(A){
   res=[];var ts=[];
   var kel=q?q.split(/\s+/):[];
   function uy(s){if(!kel.length)return 1;var x=sade(s);for(var i=0;i<kel.length;i++)if(x.indexOf(kel[i])<0)return 0;return 1;}
   A.forEach(function(a){var ad=sade(a[1]);var p=!q?0:(ad.indexOf(q)===0?3:(ad.indexOf(q)>0?2:1));
    if(uy(a[1]+' '+a[2]+' '+a[3]))ts.push({p:p,t:a[1],d:a[2],g:a[3],pro:a[4],h:yol(l,a[0]),i:P+'img/ikon/'+a[0]+'.webp'});});
   ts.sort(function(x,y){return y.p-x.p||x.t.localeCompare(y.t,l)});
   if(!q)ts=ts.slice(0,8);
   var ps=pg.filter(function(s){return uy(s.t)});
   lst.innerHTML='';
   function baslik(t){var h=document.createElement('div');h.className='vz-bas';h.textContent=t;lst.appendChild(h);}
   function satir(r){var a=document.createElement('a');a.className='vz-sat';a.href=r.h;a.setAttribute('role','option');
    if(r.i){var im=document.createElement('img');im.src=r.i;im.alt='';im.width=36;im.height=36;im.loading='lazy';a.appendChild(im);}
    else{var s=document.createElement('span');s.className='vz-sayfa';a.appendChild(s);}
    var d=document.createElement('span');d.className='vz-yazi';var b=document.createElement('b');b.textContent=r.t;d.appendChild(b);
    if(r.pro){var p=document.createElement('i');p.className='pro';p.textContent='PRO';b.appendChild(document.createTextNode(' '));b.appendChild(p);}
    if(r.d){var k=document.createElement('small');k.textContent=r.d;d.appendChild(k);}
    a.appendChild(d);a.addEventListener('mousemove',function(){idx=res.indexOf(r);isaret();});lst.appendChild(a);res.push(r);}
   if(ps.length){baslik(m[4]);ps.forEach(satir);}
   if(ts.length){baslik(m[3]);ts.forEach(satir);}
   bos.hidden=res.length>0;if(idx>=res.length)idx=0;isaret();
  });
 }
 function isaret(){var s=lst.querySelectorAll('.vz-sat');s.forEach(function(e,i){e.classList.toggle('aktif',i===idx);e.setAttribute('aria-selected',i===idx)});
  if(s[idx]&&inp.value)s[idx].scrollIntoView({block:'nearest'});}
 function ac_(){kur();kat.hidden=false;ac=true;document.documentElement.classList.add('vz-ara-acik');inp.value='';idx=0;ciz();setTimeout(function(){inp.focus()},30);}
 function kapat(){if(!kat)return;kat.hidden=true;ac=false;document.documentElement.classList.remove('vz-ara-acik');}
 function dugme(){
  document.querySelectorAll('header.ust .ust-sag').forEach(function(u){
   if(u.querySelector('.vz-dugme'))return;var m=M[dil()];
   var b=document.createElement('button');b.type='button';b.className='vz-dugme';b.setAttribute('aria-label',m[0]);b.title=m[0];
   b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><span></span>';
   b.lastChild.textContent=m[0];b.addEventListener('click',ac_);u.insertBefore(b,u.firstChild);
  });
 }
 document.addEventListener('keydown',function(e){
  var t=e.target,yz=t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
  if((e.key==='k'||e.key==='K')&&(e.metaKey||e.ctrlKey)){e.preventDefault();ac?kapat():ac_();}
  else if(e.key==='/'&&!yz&&!ac){e.preventDefault();ac_();}
  else if(e.key==='Escape'&&ac)kapat();
 });
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(dugme,80);});else setTimeout(dugme,80);
 window.addEventListener('load',function(){setTimeout(dugme,250);});
})();
"""
CSS = """.vz-dugme{display:inline-flex;align-items:center;gap:6px;height:38px;padding:0 12px;border:1px solid rgba(10,95,209,.18);border-radius:999px;background:rgba(255,255,255,.7);color:inherit;font:600 14px/1 var(--baslik,inherit);cursor:pointer;margin-inline-end:8px;transition:background .15s,border-color .15s}
.vz-dugme:hover{background:#fff;border-color:rgba(10,95,209,.4)}.vz-dugme svg,#vz-ara .vz-ust svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;flex:none}
@media (max-width:720px){.vz-dugme span{display:none}.vz-dugme{width:38px;padding:0;justify-content:center}}
html.vz-ara-acik{overflow:hidden}
#vz-ara{position:fixed;inset:0;z-index:9999;background:rgba(6,20,48,.45);backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px);display:flex;justify-content:center;align-items:flex-start;padding:max(12px,env(safe-area-inset-top)) 12px 12px}
#vz-ara[hidden]{display:none}
#vz-ara .vz-pen{width:100%;max-width:640px;max-height:min(78vh,640px);margin-top:min(10vh,80px);background:#fff;color:#0f1b3d;border-radius:20px;box-shadow:0 30px 80px -20px rgba(6,20,48,.55);display:flex;flex-direction:column;overflow:hidden}
@media (max-height:500px){#vz-ara .vz-pen{margin-top:0;max-height:calc(100vh - 24px)}}
#vz-ara .vz-ust{display:flex;align-items:center;gap:10px;padding:14px 14px 14px 18px;border-bottom:1px solid #e6ecf5;color:#0A5FD1}
#vz-ara input{flex:1;min-width:0;border:0;outline:0;font:500 18px/1.3 inherit;font-family:inherit;color:#0f1b3d;background:transparent;-webkit-appearance:none}
#vz-ara input::-webkit-search-cancel-button{display:none}
#vz-ara .vz-kapat{border:0;background:#eef3fb;color:#0A5FD1;font:600 13px/1 inherit;font-family:inherit;padding:8px 12px;border-radius:10px;cursor:pointer;white-space:nowrap}
#vz-ara .vz-lst{overflow-y:auto;-webkit-overflow-scrolling:touch;padding:6px 8px 12px;overscroll-behavior:contain}
#vz-ara .vz-bas{font:700 11px/1 inherit;font-family:inherit;letter-spacing:.08em;text-transform:uppercase;color:#6b7da3;padding:14px 10px 6px}
#vz-ara .vz-sat{display:flex;align-items:center;gap:12px;padding:9px 10px;border-radius:12px;color:inherit;text-decoration:none;min-height:44px}
#vz-ara .vz-sat.aktif{background:rgba(47,134,255,.1)}
#vz-ara .vz-sat img{width:36px;height:36px;border-radius:9px;flex:none}
#vz-ara .vz-sayfa{width:36px;height:36px;border-radius:9px;flex:none;background:linear-gradient(135deg,#3FA0FF,#0A5FD1)}
#vz-ara .vz-yazi{display:flex;flex-direction:column;min-width:0;gap:2px}
#vz-ara .vz-yazi b{font-weight:600;font-size:15px;overflow-wrap:anywhere}
#vz-ara .vz-yazi small{font-size:13px;color:#5a6b8c;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#vz-ara .vz-yazi i.pro{font-style:normal;font-size:10px;font-weight:800;background:#ffd400;color:#0f1b3d;border-radius:5px;padding:2px 5px;vertical-align:2px}
#vz-ara .vz-bos{padding:22px;text-align:center;color:#5a6b8c;margin:0}"""
tema = ('<!-- vizus-arama (kaynak/arama/uret_arama.py) -->\n<style>' + CSS + '</style>\n<script>//<![CDATA[' +
        JS.replace('@@M@@', json.dumps(M, ensure_ascii=False)) + '//]]></script>\n')
open(os.path.join(R, 'blogger/arama/tema-ek-arama.html'), 'w').write(tema)
print('tema-ek-arama.html', len(tema))
