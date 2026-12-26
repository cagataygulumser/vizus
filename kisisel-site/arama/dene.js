// Canlı sayfaya yamalı şablonun kodunu oturtup aramayı dener: node dene.js <önceki tema> <yeni tema> <çıktı klasörü>
const {chromium}=require('playwright'),fs=require('fs');
const DEPO='/tmp/claude-0/s/depo/kisisel-site/',[,,EP,XP,CIK]=process.argv;fs.mkdirSync(CIK,{recursive:true});
const X=fs.readFileSync(XP,'utf8'),E=fs.readFileSync(EP,'utf8');
const skin=t=>t.slice(t.indexOf('<b:skin'),t.indexOf(']]></b:skin>')),ekcss=skin(X).slice(skin(E).length);
const js=t=>{const a=t.lastIndexOf("(()=>{'use strict';");return t.slice(a,t.indexOf('//]]>',a))};
const gri=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAABAAAAAJCAIAAAC0SDtlAAAAF0lEQVR4nGO89vQXAymAiSTVoxpopQEAtbUCx8GwRq4AAAAASUVORK5CYII=','base64');
const SOR=['gözlük camı seçimi','gozluk cami secimi','katarkt ameliyatı','göz tansiyonu','lensler göz yanması','ekran çocuk miyop','progresife alışma','sgk','yakın gözlüğü','polarize','reçete','akıllı gözlük','kornea nakli','asdfgh','göz'];
const EKRAN=[['telefon',390,740,1],['telefon-kucuk',320,568,1],['telefon-yatay',844,390,1],['tablet',820,1180,1],['tablet-yatay',1180,820,1],['genis',1440,900,0]];
(async()=>{const b=await chromium.launch();
for(const [en,w,h,m] of EKRAN){if(process.argv[5]&&!process.argv[5].split(',').includes(en))continue;const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:2,isMobile:!!m,hasTouch:!!m,locale:'tr-TR'});
 await c.route('**/*',async r=>{const u=new URL(r.request().url());
  if(u.host=='www.cagataygulumser.com'&&r.request().resourceType()=='document'){const al=await r.fetch();let t=await al.text();if(!t.includes(js(E)))console.log('UYARI: canlı kod eşleşmedi');t=t.replace(js(E),()=>js(X)).replace('</head>',()=>'<style>'+ekcss+'</style></head>');return r.fulfill({response:al,body:t})}
  if(u.host=='cdn.jsdelivr.net'){const p=DEPO+u.pathname.split('/kisisel-site/')[1];if(fs.existsSync(p))return r.fulfill({path:p});return r.fulfill({body:gri,contentType:'image/png'})}
  if(/ytimg|googleusercontent|blogspot/.test(u.host))return r.fulfill({body:gri,contentType:'image/png'});
  if(/cagataygulumser\.com|fonts\.g/.test(u.host))return r.continue();return r.abort()});
 const p=await c.newPage();const hata=[];p.on('pageerror',e=>hata.push(String(e).slice(0,200)));
 await p.goto('https://www.cagataygulumser.com/search#ara',{waitUntil:'load'});await p.waitForTimeout(4000);await p.evaluate(()=>{const c=document.getElementById('cg-cookie');if(c)c.hidden=true});
 for(const q of SOR){await p.fill('#c_aq',q);await p.waitForTimeout(450);
  const o=await p.evaluate(()=>{const d=document.documentElement,a=document.getElementById('c_as');return{tasma:d.scrollWidth-d.clientWidth,not:[...a.querySelectorAll('.anot')].map(x=>x.textContent.slice(0,90)),tur:[...a.querySelectorAll('.at button')].map(x=>x.textContent.replace(/\D+/,'')).join('/'),arac:[...a.querySelectorAll('.as b')].map(x=>x.textContent).slice(0,4),ilk:[...a.querySelectorAll('.ys .bs')].slice(0,5).map(x=>x.textContent.slice(0,70)),bos:a.textContent.includes('Sonuç çıkmadı')}});
  if(en=='genis')console.log('\n['+q+']',o.tur,o.not.join(' | '),o.bos?'BOŞ':'','\n  araç:',o.arac.join(', '),'\n  '+o.ilk.join('\n  '));else if(o.tasma>0)console.log(en,q,'TAŞMA',o.tasma);
  if(['gozluk cami secimi','katarkt ameliyatı','asdfgh'].includes(q)||q=='göz tansiyonu'&&en!='genis')await p.screenshot({path:`${CIK}/${en}-${q.replace(/\s+/g,'-')}.png`})}
 // tür düğmesi, daha fazla, yazılar listesindeki süzgeç
 await p.fill('#c_aq','göz');await p.waitForTimeout(450);const t1=await p.evaluate(()=>{const a=document.getElementById('c_as');a.querySelector('.at button[data-t=v]').click();const v=a.querySelectorAll('.ys').length;const d=a.querySelector('[data-d]');if(d)d.click();return[v,document.getElementById('c_as').querySelectorAll('.ys').length,location.search]});
 await p.goto('https://www.cagataygulumser.com/search',{waitUntil:'load'});await p.waitForTimeout(3500);await p.fill('#c_q','katarakt merceği');await p.waitForTimeout(500);const t2=await p.evaluate(()=>[document.getElementById('c_sy').textContent,document.querySelector('#c_ls .bs')&&document.querySelector('#c_ls .bs').textContent.slice(0,60)]);
 await p.goto('https://www.cagataygulumser.com/search?q=kuru%20g%C3%B6z',{waitUntil:'load'});await p.waitForTimeout(3500);const t3=await p.evaluate(()=>[document.getElementById('c_aq').value,document.querySelectorAll('#c_as .ys').length,document.querySelectorAll('#c_as mark').length]);
 console.log(en,'tür/dahafazla',JSON.stringify(t1),'liste',JSON.stringify(t2),'adres',JSON.stringify(t3),hata.length?hata:'hata yok');await c.close()}
await b.close()})();
