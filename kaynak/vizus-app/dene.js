const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');
const E='https://vizus.cagataygulumser.com',Y='https://www.vizus.app',eski=fs.readFileSync('kaynak/vizus-app/gecis-eski.html','utf8'),yeni=fs.readFileSync('kaynak/vizus-app/gecis-yeni.html','utf8');
const mem={};const cek=u=>mem[u]??=execFileSync('curl',['-sS',u],{maxBuffer:5e7}).toString();
(async()=>{const b=await chromium.launch(),c=await b.newContext({locale:'tr-TR'});let html='';
await c.route('**/*',r=>{const u=new URL(r.request().url());
 if(u.pathname.startsWith('/vizus/'))try{return r.fulfill({body:fs.readFileSync('.'+decodeURI(u.pathname.slice(6))),headers:{'access-control-allow-origin':'*'}})}catch(e){return r.fulfill({status:404,body:''})}
 if(u.origin===E||u.origin===Y){let t=cek(E+u.pathname+u.search.replace(/[?&]gdil=\w+/,''));if(u.pathname.startsWith('/feeds'))return r.fulfill({body:t,contentType:'application/json'});
  t=t.replace('<head>','<head>\n'+(u.origin===E?eski:yeni));if(u.origin===Y)t=t.replaceAll(E,Y);return r.fulfill({body:t,contentType:'text/html'});}
 return r.abort();});
const f=JSON.parse(cek(E+'/feeds/pages/default?alt=json&max-results=150')).feed.entry.map(x=>x.link.find(a=>a.rel=='alternate').href.replace(E,''));
const g=JSON.parse(cek(E+'/feeds/posts/default?alt=json&max-results=50')).feed.entry.map(x=>x.link.find(a=>a.rel=='alternate').href.replace(E,''));
const D='tr en es de pt it ar az fr zh ja ko id ms hi'.split(' ');
const L=[...f,...g,...D.map(d=>'/p/arac.html?lang='+d+'&id=atlas'),...D.map(d=>'/p/pro-kod.html?lang='+d+'#instagram'),'/p/android.html?k=reels','/p/destek.html?utm_source=a%20b&x=1#sss'];
let ok=0,k=[];for(const a of L){const p=await c.newPage();try{await p.goto(E+a,{waitUntil:'commit'}).catch(()=>{});await p.waitForURL(u=>u.origin===Y,{timeout:20000});await p.waitForLoadState('domcontentloaded');await p.waitForTimeout(700);
 const u=p.url().replace(Y,''),l=await p.evaluate(()=>({l:document.documentElement.lang,c:document.querySelector('link[rel=canonical]')?.href,m:document.querySelector('main')?.innerText.length}));
 if(u===a)ok++;else k.push([a,u]);if(!(l.c||'').startsWith(Y)||!l.m)k.push(['İÇERİK',a,l.c,l.m]);}catch(e){k.push([a,String(e).slice(0,90)])}await p.close();}
console.log('denenen',L.length,'aynı adrese geçen',ok);console.log(k.slice(0,25).map(x=>x.join(' | ')).join('\n'));
const p=await c.newPage();await p.goto(E+'/?eski=1');await p.evaluate(()=>localStorage.setItem('vizus-dil','de'));await p.goto(E+'/').catch(()=>{});await p.waitForTimeout(3000);console.log('kayıtlı Almanca:',p.url(),await p.evaluate(()=>[document.documentElement.lang,localStorage.getItem('vizus-dil')].join()));
await b.close()})()
