// node gorsel.js → img/site20/android.webp öncesi png
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:1000}});
await p.goto('file://'+__dirname+'/gorsel.html');await p.waitForTimeout(500);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()
