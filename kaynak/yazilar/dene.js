// Yazıları canlı temanın kopyasında dört yerleşimde açar. Depo kökünde: node kaynak/yazilar/dene.js <çıktı klasörü> [no]
const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');
const Y='https://www.vizus.app',O=process.argv[2]||'/tmp/yazi',NO=process.argv[3];fs.mkdirSync(O,{recursive:true});
const A=JSON.parse(fs.readFileSync('kaynak/yazilar/yazilar.json')).yazilar.filter(a=>!NO||a.no==NO);
let tema=execFileSync('curl',['-sS',Y+'/2026/12/sferik-esdeger-hesaplama.html'],{maxBuffer:5e7}).toString();
const ek=f=>fs.readFileSync('kaynak/yazilar/'+f,'utf8').trim();fs.writeFileSync(O+'/tema.html',tema=require('./tema.js')(tema,ek('tema-dil.js'),ek('tema-nav-en.html')));
const oku=f=>fs.readFileSync('blogger/yazilar/'+f,'utf8'),p2=n=>String(n).padStart(2,'0');
const H=[...A.flatMap(a=>['tr','en'].map(d=>[a[d].adres,oku(p2(a.no)+'-'+d+'.html'),p2(a.no)+'-'+d])),['/p/yazilar.html',oku('yazilar.html'),'liste-tr'],['/p/articles.html',oku('articles.html'),'liste-en']];
const feed=JSON.stringify({feed:{entry:H.map(h=>({content:{$t:h[1]},title:{$t:h[0]},link:[{rel:'alternate',href:Y+h[0]}]}))}});
const Yer={'telefon-dikey':[393,852],'telefon-yatay':[852,393],'tablet-dikey':[820,1180],'tablet-yatay':[1180,820]};
const tur={svg:'image/svg+xml',js:'text/javascript',vtt:'text/vtt',jpg:'image/jpeg',mp4:'video/mp4',css:'text/css',json:'application/json',webp:'image/webp',png:'image/png'};
(async()=>{const b=await chromium.launch();let hata=0;
await Promise.all(Object.entries(Yer).map(async([y,[w,h]])=>{const c=await b.newContext({viewport:{width:w,height:h},locale:'tr-TR'});
 await c.route('**/*',r=>{const u=new URL(r.request().url()),m=u.pathname.match(/^\/(?:gh\/cagataygulumser\/)?vizus(?:@[0-9a-f]+)?\/(.*)/);
  if(m&&/jsdelivr/.test(u.host)&&/^img\/yazilar/.test(m[1]))return r.fulfill({status:404,body:''});   // canlıda eski sürüm: yeni görsel yok
  if(m&&/github\.io|jsdelivr/.test(u.host))try{return r.fulfill({body:fs.readFileSync(decodeURI(m[1])),headers:{'access-control-allow-origin':'*'},contentType:tur[m[1].split('.').pop()]||'text/html'})}catch(e){return r.fulfill({status:404,body:''})}
  if(u.origin===Y){if(u.pathname.startsWith('/feeds'))return r.fulfill({body:feed,contentType:'application/json'});return r.fulfill({body:tema,contentType:'text/html'})}
  return r.abort()});
 for(const [a,,ad] of H){const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.goto(Y+a);await p.waitForSelector('main h1');await p.waitForTimeout(600);
  const o=await p.evaluate(()=>({tasma:document.documentElement.scrollWidth-innerWidth,dil:document.documentElement.lang,bas:document.title,hl:document.querySelectorAll('link[hreflang]').length,aciklama:(document.querySelector('meta[name=description]')||{}).content||'',bosBag:[...document.querySelectorAll('footer.alt a,header.ust nav a')].filter(a=>a.offsetParent&&!a.innerText.trim()&&!a.querySelector('svg,img')).length,bozuk:[...document.querySelectorAll('main img')].filter(i=>i.complete&&!i.naturalWidth&&i.loading!='lazy').length}));
  await p.evaluate(async()=>{for(let i=0;i<document.body.scrollHeight;i+=500){scrollTo(0,i);await new Promise(r=>setTimeout(r,30))}scrollTo(0,0)});await p.evaluate(()=>document.querySelectorAll('main img').forEach(i=>i.loading='eager'));await p.waitForTimeout(700);
  await p.screenshot({path:`${O}/${ad}-${y}.png`,fullPage:true});
  const v=ad.slice(-2);if(o.tasma>0||o.dil!==v||er.length||o.bozuk||o.bosBag||(/^\d/.test(ad)&&(!o.aciklama||o.hl<2))){hata++;console.log('HATA',ad,y,JSON.stringify(o),er.slice(0,2))}else console.log('iyi',ad,y,o.bas);await p.close()}
}));await b.close();process.exit(hata?1:0)})()
