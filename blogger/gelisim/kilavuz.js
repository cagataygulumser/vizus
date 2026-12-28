/* Kullanım Kılavuzu okuyucusu. Kaynak: kaynak/kilavuz/ (ekle.py üretir), sayfa görselleri: sayfalar.py. Elle değiştirme.
   Adresler: #kilavuz, #hizli-baslangic, #sayfa-8, #cam-gosterim-studyosu (içindekilerdeki her araç) */
(function(){
 if(window.vizusKilavuz)return;window.vizusKilavuz=1;
 var K='https://cagataygulumser.github.io/vizus/kilavuz/',RAW='https://raw.githubusercontent.com/cagataygulumser/vizus/vizus-site/kilavuz/',CSS=".okr{position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;background:linear-gradient(#E7F1FF,#D9E9FF);color:var(--lacivert,#132958);font:500 16px/1.4 var(--govde,sans-serif)}.okr[hidden],.okr [hidden]{display:none!important}.okr button,.okr input{font:inherit;color:inherit;margin:0}.okr button{border:0;background:none;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}.okr :focus-visible{outline:3px solid #FFD60A;outline-offset:2px}.okr-u{flex:none;display:flex;align-items:center;gap:6px;height:60px;padding:0 12px;background:#fff;border-bottom:1px solid var(--cizgi,#CDDDF5)}.okr-u svg.okr-lg{width:32px;height:32px;flex:none;margin-inline:4px 6px;border-radius:9px;background:linear-gradient(#3FA0FF,#0A5FD1)}.okr-ad{flex:1;min-width:0}.okr-ad b,.okr-ad span{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.okr-ad b{font-weight:800;font-size:17px;line-height:1.2;letter-spacing:-.01em}.okr-ad span{color:var(--soluk,#4A5674);font-size:13.5px;line-height:1.3;margin-top:1px}.okr-u button{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-width:44px;height:44px;border-radius:12px;font-weight:700;font-size:15px;flex:none}.okr-u button:hover{background:var(--mavi-zemin,#E2EEFE)}.okr svg.i{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}.okr-u .okr-in{background:var(--mavi,#0A5FD1);color:#fff;padding:0 16px;font-variant-numeric:tabular-nums}.okr-u .okr-in:hover{background:#084FB0}.okr-in[disabled]{opacity:.8;cursor:default}.okr-u .okr-ic,.okr-u .okr-py{padding:0 12px;color:var(--mavi,#0A5FD1)}.okr-a{flex:1;min-height:0;display:flex;position:relative}.okr-g{flex:1;min-width:0;overflow:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;touch-action:pan-x pan-y;outline:0!important;position:relative}.okr-l{margin:0 auto;padding:16px 0 90px;transform-origin:0 0}.okr-s{position:relative;display:block;width:100%;margin:0 0 16px;aspect-ratio:2000/2829;background:#F6FAFF;border-radius:6px;overflow:hidden;box-shadow:0 1px 2px rgba(19,41,88,.14),0 16px 34px -26px rgba(19,41,88,.6)}.okr-s img{position:absolute;inset:0;width:100%;height:100%;display:block;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}.okr-s a{position:absolute;border-radius:6px}.okr-s a:hover{background:rgba(10,95,209,.09)}.okr-y{flex:none;width:310px;display:flex;flex-direction:column;background:#fff;border-inline-end:1px solid var(--cizgi,#CDDDF5)}.okr-y label{flex:none;padding:14px 14px 10px}.okr-y input{width:100%;height:46px;box-sizing:border-box;border:1px solid #8FA6C9;border-radius:12px;background:#fff;padding:0 14px;font-size:16px}.okr-y nav{flex:1;min-height:0;overflow:auto;overscroll-behavior:contain;padding:0 8px 24px}.okr-y a{display:flex;gap:10px;align-items:baseline;padding:9px 10px;border-radius:10px;color:inherit;text-decoration:none;font-size:15px;line-height:1.3}.okr-y a span{flex:1;min-width:0}.okr-y a i{font-style:normal;color:var(--soluk,#4A5674);font-size:13.5px;font-variant-numeric:tabular-nums}.okr-y a.bas{font-weight:800;color:var(--mavi,#0A5FD1);margin-top:12px}.okr-y a:hover{background:#F0F6FF}.okr-y a[aria-current]{background:var(--mavi-zemin,#E2EEFE);font-weight:700}.okr-y p{margin:14px 10px;color:var(--soluk,#4A5674);font-size:15px}.okr-z{position:absolute;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));display:flex;align-items:center;background:#fff;border:1px solid var(--cizgi,#CDDDF5);border-radius:999px;box-shadow:0 12px 28px -14px rgba(19,41,88,.5);padding:0 4px}.okr-z button{width:44px;height:46px;display:grid;place-items:center;color:var(--mavi,#0A5FD1)}.okr-z button[disabled]{opacity:.35;cursor:default}.okr-z output{min-width:52px;text-align:center;font-size:14px;font-weight:700;font-variant-numeric:tabular-nums}.okr-n{position:absolute;left:50%;bottom:84px;transform:translateX(-50%);width:max-content;max-width:calc(100% - 32px);box-sizing:border-box;background:#132958;color:#fff;border-radius:14px;padding:11px 16px;font-size:15px;line-height:1.35;text-align:center;pointer-events:none}.okr-kapat-y{display:none}@media(max-width:1023px){.okr-y{position:absolute;inset:0 auto 0 0;z-index:3;width:min(340px,86vw);box-shadow:0 0 60px rgba(19,41,88,.35)}.okr-y:not(.ac){display:none}.okr-y.ac+.okr-kapat-y{display:block;position:absolute;inset:0;z-index:2;background:rgba(19,41,88,.35)}}@media(min-width:1024px){.okr-u .okr-ic{display:none}}@media(max-width:700px){.okr-u{padding:0 6px;gap:2px;height:56px}.okr-u button span{display:none}.okr-u .okr-lg{display:none}.okr-u .okr-in{padding:0 11px}.okr-u .okr-in.yuk span{display:inline}.okr-u .okr-ic,.okr-u .okr-py{padding:0}.okr-l{padding-top:8px}.okr-s{border-radius:3px;margin-bottom:10px}}@media(max-height:480px){.okr-u{height:50px}.okr-u button{height:42px}}",SRM="1";
 var B={k:{ad:'Kullanım Kılavuzu',pdf:'vizus-kullanim-kilavuzu.pdf',in:'Vizus-Kullanim-Kilavuzu.pdf',ana:'kilavuz'},h:{ad:'Hızlı başlangıç',pdf:'vizus-hizli-baslangic.pdf',in:'Vizus-Hizli-Baslangic.pdf',ana:'hizli-baslangic'}};
 var veri,yuk,kok,govde,liste,yan,nav,ara,cikti,not_,altad,btnIn,btnIc,belge,acik=false,icten=false,z=1,simdi=0,oran=2829/2000,sayfa=[],slug={},ters={},odak,notZ;
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
 function ik(d){var s=document.createElementNS('http://www.w3.org/2000/svg','svg'),p=document.createElementNS('http://www.w3.org/2000/svg','path');s.setAttribute('viewBox','0 0 24 24');s.setAttribute('class','i');s.setAttribute('aria-hidden','true');p.setAttribute('d',d);s.appendChild(p);return s;}
 function dug(c,d,ad,yz,f){var b=el('button',c);b.type='button';b.setAttribute('aria-label',ad);b.title=ad;b.appendChild(ik(d));if(yz)b.appendChild(el('span','',yz));b.addEventListener('click',f);return b;}
 function getir(y,ne){function al(k){return fetch(k+y).then(function(c){if(!c.ok)throw 0;return ne?ne(c):c.json();});}return al(K).catch(function(){return al(RAW);});}
 function yukle(){if(!yuk)yuk=getir('okur/icerik.json?v='+SRM).then(function(v){veri=v;v.ic.forEach(function(b){[b].concat(b[3]).forEach(function(x){if(!slug[x[2]]&&x[2]!=='hizli-baslangic'){slug[x[2]]=x[1];if(!ters[x[1]])ters[x[1]]=x[2];}});});slug.icindekiler=4;ters[4]='icindekiler';}).catch(function(e){yuk=null;throw e;});return yuk;}
 /* adresten belge ve sayfa; okuyucu adresi değilse null */
 function coz(){var h='';try{h=decodeURIComponent(location.hash.slice(1));}catch(e){}if(h==='kilavuz')return ['k',1];if(h==='hizli-baslangic')return ['h',1];var m=/^sayfa-(\d{1,2})$/.exec(h);if(m)return ['k',Math.min(veri.k.length,Math.max(1,+m[1]))];return slug.hasOwnProperty(h)?['k',slug[h]]:null;}
 function adresi(n){return '#'+(belge==='h'?B.h.ana:n===1?'kilavuz':ters[n]||'sayfa-'+n);}
 function bildir(t,s){clearTimeout(notZ);not_.textContent=t;not_.hidden=false;notZ=setTimeout(function(){not_.hidden=true;},s||3500);}

 function kur(){
  var st=el('style');st.textContent=CSS;document.head.appendChild(st);
  kok=el('div','okr');kok.hidden=true;kok.lang='tr';kok.dir='ltr';kok.setAttribute('role','dialog');kok.setAttribute('aria-modal','true');
  var u=el('div','okr-u'),lg=document.querySelector('.ust .marka svg'),a=el('div','okr-ad');
  u.appendChild(dug('okr-x','M6 6l12 12M18 6L6 18','Kapat','',kapat));if(lg){lg=lg.cloneNode(true);lg.setAttribute('class','okr-lg');lg.removeAttribute('width');lg.removeAttribute('height');lg.style.color='#fff';u.appendChild(lg);}
  a.appendChild(el('b'));altad=el('span');a.appendChild(altad);u.appendChild(a);
  btnIc=dug('okr-ic','M4 6h16M4 12h16M4 18h10','İçindekiler','İçindekiler',function(){yanAc(!yan.classList.contains('ac'));});btnIc.setAttribute('aria-expanded','false');u.appendChild(btnIc);
  u.appendChild(dug('okr-py','M10 14a4 4 0 0 0 5.700.300l3-3a4 4 0 0 0-5.700-5.700l-1.200 1.200M14 10a4 4 0 0 0-5.700-.300l-3 3a4 4 0 0 0 5.700 5.700l1.200-1.200','Bu sayfanın bağlantısını paylaş','Paylaş',paylas));
  btnIn=dug('okr-in','M12 4v11M7 10.500l5 5 5-5M5 20h14','PDF olarak indir','İndir',function(){indir(belge,btnIn);});u.appendChild(btnIn);kok.appendChild(u);
  var o=el('div','okr-a');yan=el('div','okr-y');var lb=el('label');ara=el('input');ara.type='search';ara.placeholder='Araç ya da konu ara';ara.setAttribute('aria-label','Kılavuzda ara');ara.autocomplete='off';lb.appendChild(ara);nav=el('nav');nav.setAttribute('aria-label','İçindekiler');yan.appendChild(lb);yan.appendChild(nav);
  var pr=el('div','okr-kapat-y');pr.addEventListener('click',function(){yanAc(false);});ara.addEventListener('input',icindekiler);
  govde=el('div','okr-g');govde.tabIndex=-1;liste=el('div','okr-l');govde.appendChild(liste);
  var zk=el('div','okr-z');zk.appendChild(dug('','M6 12h12','Küçült','',function(){buyut(z/1.300);}));cikti=el('output');zk.appendChild(cikti);zk.appendChild(dug('','M12 6v12M6 12h12','Büyüt','',function(){buyut(z*1.300);}));
  not_=el('div','okr-n');not_.setAttribute('role','status');not_.hidden=true;
  [yan,pr,govde,zk,not_].forEach(function(x){o.appendChild(x);});kok.appendChild(o);document.body.appendChild(kok);
  govde.addEventListener('scroll',function(){if(!govde.t)govde.t=requestAnimationFrame(function(){govde.t=0;izle();});},{passive:true});
  var son;window.addEventListener('resize',function(){if(!acik)return;if(!son)son=yerAl(0,0);clearTimeout(kok.t);kok.t=setTimeout(function(){olc();yerKoy(son,0,0);son=null;izle();},120);});
  kok.addEventListener('keydown',function(e){
   if(e.key==='Escape'){e.preventDefault();if(yan.classList.contains('ac'))yanAc(false);else kapat();}
   else if(e.key==='Tab'){var f=[].filter.call(kok.querySelectorAll('button,input,a[href]'),function(x){return x.offsetParent&&!x.disabled;}),i=f[0],s=f[f.length-1];if(e.shiftKey&&(document.activeElement===i||document.activeElement===govde)){e.preventDefault();s.focus();}else if(!e.shiftKey&&document.activeElement===s){e.preventDefault();i.focus();}}});
  dokunma();
 }
 function yanAc(a){yan.classList.toggle('ac',a);btnIc.setAttribute('aria-expanded',a);if(a){var s=nav.querySelector('[aria-current]');if(s)s.scrollIntoView({block:'center'});}else if(yan.contains(document.activeElement))govde.focus({preventScroll:true});}
 function sade(s){return s.toLocaleLowerCase('tr').replace(/ı/g,'i').normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
 function satir(ad,n,c){var a=el('a',c||'');a.href='#'+(ters[n]&&n!==1?ters[n]:'sayfa-'+n);a.dataset.n=n;a.appendChild(el('span','',ad));a.appendChild(el('i','',n));a.addEventListener('click',function(e){e.preventDefault();yanAc(false);git(n);});return a;}
 function icindekiler(){var q=sade(ara.value.trim()),g={},n=0;nav.textContent='';
  if(!q){veri.ic.forEach(function(b){nav.appendChild(satir(b[0],b[1],'bas'));b[3].forEach(function(x){nav.appendChild(satir(x[0],x[1]));});});isaretle();return;}
  veri.ic.forEach(function(b){[b].concat(b[3]).forEach(function(x){if(sade(x[0]).indexOf(q)>=0){g[x[1]]=1;n++;nav.appendChild(satir(x[0],x[1]));}});});
  if(q.length>1)veri.k.forEach(function(s,i){if(i!==3&&!g[i+1]&&sade(s.ad+' '+s.m).indexOf(q)>=0){n++;nav.appendChild(satir(s.ad,i+1));}});
  if(!n)nav.appendChild(el('p','','Sonuç bulunamadı'));}
 function isaretle(){var s=null;[].forEach.call(nav.querySelectorAll('a'),function(a){a.removeAttribute('aria-current');if(+a.dataset.n<=simdi&&(!s||+a.dataset.n>=+s.dataset.n&&!(+a.dataset.n===+s.dataset.n&&!s.classList.contains('bas'))))s=a;});if(s){s.setAttribute('aria-current','true');if(yan.offsetParent){var y=s.offsetTop-nav.offsetTop;if(y<nav.scrollTop||y>nav.scrollTop+nav.clientHeight-50)nav.scrollTop=y-nav.clientHeight/2;}}}

 function diz(b){
  belge=b;z=1;simdi=0;liste.textContent='';sayfa=veri[b].map(function(s,i){var d=el('div','okr-s'),g=el('img');g.alt='Sayfa '+(i+1)+': '+s.ad+'. '+s.m;g.decoding='async';g.draggable=false;g.hidden=true;d.appendChild(g);
   s.b.forEach(function(k){var a=el('a');a.style.cssText='left:'+k[0]+'%;top:'+k[1]+'%;width:'+k[2]+'%;height:'+k[3]+'%';a.setAttribute('aria-label',k[5]);
    if(typeof k[4]==='number'){a.href='#sayfa-'+k[4];a.addEventListener('click',function(e){e.preventDefault();git(k[4]);});}else{a.href=k[4];if(/^http/.test(k[4])){a.target='_blank';a.rel='noopener';}}d.appendChild(a);});
   liste.appendChild(d);return {d:d,g:g,k:0};});
  kok.querySelector('.okr-ad b').textContent=B[b].ad;kok.setAttribute('aria-label',B[b].ad);yan.hidden=btnIc.hidden=b==='h';yanAc(false);ara.value='';if(b==='k')icindekiler();olc();}
 function taban(){var w=govde.clientWidth;return Math.min(w-(w<=700?12:40),900);}
 function olc(){liste.style.width=Math.round(taban()*z)+'px';cikti.textContent='%'+Math.round(z*100);var b=kok.querySelectorAll('.okr-z button');b[0].disabled=z<=1.001;b[1].disabled=z>=3.999;}
 /* görünür kutudaki (cx,cy) noktasının hangi sayfanın neresinde olduğu */
 function yerAl(cx,cy){var y=govde.scrollTop+cy,i=0;while(i<sayfa.length-1&&sayfa[i+1].d.offsetTop<=y)i++;var d=sayfa[i].d;return [i,(y-d.offsetTop)/d.offsetHeight,(govde.scrollLeft+cx-d.offsetLeft)/d.offsetWidth];}
 function yerKoy(p,cx,cy){var d=sayfa[p[0]].d;govde.scrollTop=d.offsetTop+p[1]*d.offsetHeight-cy;govde.scrollLeft=d.offsetLeft+p[2]*d.offsetWidth-cx;}
 function buyut(y,cx,cy){y=Math.max(1,Math.min(4,y));if(cx==null){cx=govde.clientWidth/2;cy=govde.clientHeight/3;}var p=yerAl(cx,cy);z=y;olc();yerKoy(p,cx,cy);izle();}
 function git(n){var d=sayfa[n-1].d;govde.scrollTop=d.offsetTop-8;if(z>1)govde.scrollLeft=d.offsetLeft-6;izle();}
 function koy(s,i,k){if(s.k>=k)return;s.k=k;var a='okur/'+belge+'-'+(i+1)+'-'+k+'.webp?v='+SRM,t=new Image(),b=belge,ham=false;t.onload=function(){if(b!==belge||s.k!==k&&s.son>k)return;s.son=k;s.g.src=t.src;s.g.hidden=false;};t.onerror=function(){if(!ham){ham=true;t.src=RAW+a;}else if(s.k===k)s.k=s.son||0;};t.src=K+a;}
 function izle(){
  if(!acik||!sayfa.length)return;var t=govde.scrollTop,h=govde.clientHeight,o=t+h*.4,n=1,net=sayfa[0].d.offsetWidth*(window.devicePixelRatio||1)>1050;
  sayfa.forEach(function(s,i){var y=s.d.offsetTop,b=y+s.d.offsetHeight;if(y<=o)n=i+1;if(b>t-h&&y<t+h*2.500)koy(s,i,1000);});
  clearTimeout(liste.t);liste.t=setTimeout(function(){if(!acik)return;if(net)sayfa.forEach(function(s,i){var y=s.d.offsetTop;if(y+s.d.offsetHeight>t-40&&y<t+h+40)koy(s,i,2000);});try{if(location.hash!==adresi(n))history.replaceState(history.state,'',adresi(n));}catch(e){}},260);
  if(n!==simdi){simdi=n;altad.textContent='Sayfa '+n+' / '+sayfa.length;if(belge==='k'&&!ara.value)isaretle();}}

 function dokunma(){
  var p=null,sonT=0,sx=0,sy=0;function kutu(){return govde.getBoundingClientRect();}
  function iki(e){var a=e.touches[0],b=e.touches[1],r=kutu();return [Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY),(a.clientX+b.clientX)/2-r.left,(a.clientY+b.clientY)/2-r.top];}
  govde.addEventListener('touchstart',function(e){if(e.touches.length===2){var t=iki(e);p={u:t[0],x:t[1],y:t[2],r:1,yer:yerAl(t[1],t[2])};liste.style.transformOrigin=(govde.scrollLeft+t[1]-liste.offsetLeft)+'px '+(govde.scrollTop+t[2]-liste.offsetTop)+'px';}},{passive:true});
  govde.addEventListener('touchmove',function(e){if(!p||e.touches.length!==2)return;if(e.cancelable)e.preventDefault();var t=iki(e);p.r=Math.max(1/z*.850,Math.min(4/z,t[0]/p.u));p.nx=t[1];p.ny=t[2];liste.style.transform='translate('+(t[1]-p.x)+'px,'+(t[2]-p.y)+'px) scale('+p.r+')';},{passive:false});
  function bit(e){if(!p||e.touches.length>1)return;var q=p;p=null;liste.style.transform='';if(q.nx==null)return;z=Math.max(1,Math.min(4,z*q.r));if(z<1.060)z=1;olc();yerKoy(q.yer,q.nx,q.ny);izle();sonT=0;}
  govde.addEventListener('touchend',bit);govde.addEventListener('touchcancel',bit);
  ['gesturestart','gesturechange'].forEach(function(o){kok.addEventListener(o,function(e){e.preventDefault();});});
  /* iki kez dokunma ya da çift tıklama: büyüt / sığdır */
  liste.addEventListener('click',function(e){if(e.target.closest('a')){sonT=0;return;}var s=Date.now(),r=kutu();if(s-sonT<350&&Math.abs(e.clientX-sx)<30&&Math.abs(e.clientY-sy)<30){sonT=0;buyut(z>1.050?1:(govde.clientWidth<700?2.200:1.700),e.clientX-r.left,e.clientY-r.top);}else{sonT=s;sx=e.clientX;sy=e.clientY;}});
  govde.addEventListener('wheel',function(e){if(!e.ctrlKey)return;e.preventDefault();var r=kutu();buyut(z*Math.exp(-e.deltaY/180),e.clientX-r.left,e.clientY-r.top);},{passive:false});
 }

 function goster(b,n){
  if(!acik){acik=true;odak=document.activeElement;kok.hidden=false;document.documentElement.style.overflow='hidden';[].forEach.call(document.body.children,function(x){if(x!==kok&&!x.inert){x.inert=true;x.dataset.okr='1';}});}
  if(belge!==b||!sayfa.length)diz(b);else olc();git(n);govde.focus({preventScroll:true});
  try{if(matchMedia('(pointer:coarse)').matches&&!sessionStorage.getItem('vz-okr')){sessionStorage.setItem('vz-okr','1');bildir('Büyütmek için sayfaya iki kez dokunun',4000);}}catch(e){}}
 function gizle(){if(!acik)return;acik=false;clearTimeout(liste.t);kok.hidden=true;not_.hidden=true;document.documentElement.style.overflow='';[].forEach.call(document.querySelectorAll('[data-okr]'),function(x){x.inert=false;delete x.dataset.okr;});if(odak&&odak.focus)odak.focus({preventScroll:true});}
 function kapat(){if(icten){icten=false;history.back();setTimeout(gizle,60);}else{history.replaceState(null,'',location.pathname+location.search);gizle();}}
 function bak(e){yukle().then(function(){var y=coz();if(!y){icten=false;gizle();return;}if(e&&!acik)icten=true;if(!kok)kur();goster(y[0],y[1]);}).catch(function(){if(!/^#./.test(location.hash))return;uyar('Kılavuz açılamadı. Bağlantınızı denetleyip yeniden deneyin.');});}
 function uyar(t){if(!kok)kur();if(acik){bildir(t,6000);return;}var n=not_.cloneNode();n.hidden=false;n.textContent=t;n.style.cssText='position:fixed;z-index:99999;bottom:24px';n.className='okr-n';document.body.appendChild(n);setTimeout(function(){n.remove();},6500);}

 function paylas(){var a=location.href,t='Vizus '+B[belge].ad;function yaz(){return navigator.clipboard.writeText(a).then(function(){bildir('Bağlantı kopyalandı');});}
  if(navigator.share&&matchMedia('(pointer:coarse)').matches)navigator.share({title:t,url:a}).catch(function(e){if(e&&e.name!=='AbortError')yaz().catch(function(){});});else if(navigator.clipboard)yaz().catch(function(){bildir('Bağlantı kopyalanamadı');});}
 /* dosya sayfadan ayrılmadan iner */
 function indir(b,d){var y=d.querySelector('span')||d,eski=y.textContent;if(d.disabled)return;
  if(/Instagram|FBAN|FBAV|musical_ly|BytedanceWebview|TikTok/i.test(navigator.userAgent)){uyar('Bu uygulamanın içinde dosya inmiyor. Menüden sayfayı tarayıcıda açıp yeniden deneyin.');return;}
  d.disabled=true;d.classList.add('yuk');y.textContent='%0';
  getir(B[b].pdf,function(c){var top=+c.headers.get('content-length')||0;if(!c.body||!c.body.getReader||!top)return c.blob();var r=c.body.getReader(),p=[],al=0;return (function oku(){return r.read().then(function(s){if(s.done)return new Blob(p,{type:'application/pdf'});p.push(s.value);al+=s.value.length;y.textContent='%'+Math.min(99,Math.round(al/top*100));return oku();});})();})
  .then(function(bl){var a=el('a'),u=URL.createObjectURL(new Blob([bl],{type:'application/pdf'}));a.href=u;a.download=B[b].in;a.style.display='none';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u);},60000);})
  .catch(function(){uyar('Dosya indirilemedi. Bağlantınızı denetleyip yeniden deneyin.');}).then(function(){d.disabled=false;d.classList.remove('yuk');y.textContent=eski;});}

 document.addEventListener('click',function(e){var d=e.target.closest&&e.target.closest('[data-indir]');if(d)indir(d.dataset.indir,d);});
 window.addEventListener('hashchange',bak);if(location.hash.length>1)bak();else setTimeout(function(){yukle().catch(function(){});},1200);
})();
