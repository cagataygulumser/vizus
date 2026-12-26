// Canlı sayfayı alır, yamaları uygular, yeni sayfaları Hakkımda kalıbına oturtur; ekran görüntüsü ve ölçüm
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const DEPO='/tmp/claude-0/s/depo/kisisel-site/',CIK=process.argv[2]||'/tmp/claude-0/s/cikti/';fs.mkdirSync(CIK,{recursive:true});
const X=fs.readFileSync('tema.xml','utf8'),E=fs.readFileSync('tema-onceki.xml','utf8');
const skin=t=>t.slice(t.indexOf('<b:skin'),t.indexOf(']]></b:skin>')),ekcss=skin(X).slice(skin(E).length);
const js=t=>{const a=t.lastIndexOf("(()=>{'use strict';");return t.slice(a,t.indexOf('//]]>',a))};
const META=JSON.parse(fs.readFileSync('sayfalar/meta.json','utf8'));
const gri=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAABAAAAAJCAIAAAC0SDtlAAAAF0lEQVR4nGO89vQXAymAiSTVoxpopQEAtbUCx8GwRq4AAAAASUVORK5CYII=','base64');
const SAYFA=[['ana','/'],['glokom','/p/glokom.html'],['gozluk','/p/gozluk.html'],['yakin','/p/yakin-gorme.html'],['hakkimda','/p/hakknda.html'],['yazi','/2026/12/blefarit-nedir-kirpik-diplerinde.html']];
const EKRAN=[['iphone-dik',390,664,3,1],['iphone-kucuk',320,568,2,1],['iphone-yatay',844,390,3,1],['ipad-dik',820,1180,2,1],['ipad-yatay',1180,820,2,1],['android-dik',360,740,3,1],['android-tablet',800,1280,2,1],['genis',1440,900,1,0]];
(async()=>{const b=await chromium.launch();const sec=process.argv[3]?process.argv[3].split(','):null;
for(const [en,w,h,d,m] of EKRAN){if(sec&&!sec.includes(en))continue;const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:Math.min(d,2),isMobile:!!m,hasTouch:!!m,locale:'tr-TR'});
 await c.route('**/*',async r=>{const u=new URL(r.request().url());
  if(u.host=='www.cagataygulumser.com'&&r.request().resourceType()=='document'){const s=u.pathname.match(/\/p\/([\w-]+)\.html/),yeni=s&&(META[s[1]]||s[1]=='hakknda');
   const al=await r.fetch({url:yeni?'https://www.cagataygulumser.com/p/hakknda.html':undefined});let t=await al.text();
   t=t.replace(js(E),()=>js(X)).replace('</head>',()=>'<style>'+ekcss+'</style></head>');
   for(const k in META)t=t.split(`href="/search#konu=${encodeURIComponent(META[k].konu)}"`).join(`href="/p/${k}.html"`);
   if(yeni){const a=t.indexOf("<div class='eski post-body entry-content' id='c_eski'>")+54,z=t.indexOf("</div></div>\n<script>",a);if(a<54||z<0)throw Error('kalıp');t=t.slice(0,a)+fs.readFileSync('sayfalar/'+s[1]+'.html','utf8')+t.slice(z);if(META[s[1]])t=t.replace(/<title>[^<]*<\/title>/,'<title>'+META[s[1]].baslik+'</title>')}
   return r.fulfill({response:al,body:t})}
  if(u.host=='cdn.jsdelivr.net'){const p=DEPO+u.pathname.split('/kisisel-site/')[1];if(fs.existsSync(p))return r.fulfill({path:p});return r.fulfill({body:gri,contentType:'image/png'})}
  if(/ytimg|googleusercontent|blogspot/.test(u.host))return r.fulfill({body:gri,contentType:'image/png'});
  if(/cagataygulumser\.com|fonts\.g|raw\.githubusercontent/.test(u.host))return r.continue();
  return r.abort()});
 for(const [n,u] of SAYFA){if(process.argv[4]&&!process.argv[4].split(',').includes(n))continue;const p=await c.newPage();const hata=[];p.on('pageerror',e=>hata.push(String(e).slice(0,160)));
  await p.goto('https://www.cagataygulumser.com'+u,{waitUntil:'load'});await p.waitForTimeout(3500);
  const o=await p.evaluate(()=>{const d=document.documentElement,g=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0},h1=[...document.querySelectorAll('main h1')].find(g),ck=document.getElementById('cg-cookie'),sh=document.querySelector('.acilis .sh');
   const tas=[...document.querySelectorAll('main *')].filter(e=>g(e)&&e.getBoundingClientRect().right>d.clientWidth+1&&!e.closest('.kd,.sh,#c_mt,.acilis')).length;
   return {tasma:d.scrollWidth-d.clientWidth,disari:tas,h1:h1&&[Math.round(h1.getBoundingClientRect().top),Math.round(h1.getBoundingClientRect().bottom),h1.textContent.slice(0,30)],cerez:ck&&!ck.hidden&&Math.round(ck.getBoundingClientRect().height),cerezUst:ck&&!ck.hidden&&Math.round(ck.getBoundingClientRect().top),gorsel:sh&&[Math.round(sh.getBoundingClientRect().top),Math.round(sh.getBoundingClientRect().bottom)],ekran:innerHeight,kn:[...document.querySelectorAll('[id^="c_kn-"]')].map(e=>[e.id,e.children.length,e.querySelectorAll(':scope>[hidden]').length]),dugme:[...document.querySelectorAll('.knd')].map(b=>b.hidden),kucuk:[...document.querySelectorAll('main a,main button,#cg-cookie button')].filter(e=>g(e)&&e.getBoundingClientRect().height<32).map(e=>e.textContent.trim().slice(0,18)).slice(0,6)}});
  console.log(en,n,JSON.stringify(o),hata.length?hata:'');
  await p.screenshot({path:`${CIK}${en}-${n}.png`});
  if(n!='ana'&&n!='yazi'||en=='iphone-dik'){await p.evaluate(()=>{const c=document.getElementById('cg-cookie');if(c)c.hidden=true});await p.screenshot({path:`${CIK}${en}-${n}-tam.png`,fullPage:true})}
  await p.close()}
 await c.close()}
await b.close()})();
