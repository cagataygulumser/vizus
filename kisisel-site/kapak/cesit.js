const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const sv=http.createServer((q,s)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{s.writeHead(e?404:200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html;charset=utf-8'});s.end(d)})}).listen(8141,async()=>{
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('http://127.0.0.1:8141/oge.html');await p.waitForFunction('window.hazir',{timeout:30000});
const N=JSON.parse(fs.readFileSync(__dirname+'/acilar.json'));
for(const [ad,l] of Object.entries(N))for(let i=0;i<l.length;i++)fs.writeFileSync(`${__dirname}/c/${ad}-${i+1}.png`,Buffer.from((await p.evaluate(([a,c])=>ciz(a,c),[ad,l[i]])).split(',')[1],'base64'));
await b.close();sv.close()})
