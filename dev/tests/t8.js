const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(600);
console.log(await p.$$eval('.rslide',x=>x.map(e=>e.querySelector('.prog').textContent+' / '+e.querySelector('div[style*="17px"]').textContent)));
await p.click('[data-act=rs][data-d="1"]');await p.waitForTimeout(500);await p.click('[data-act=rs][data-d="1"]');await p.waitForTimeout(500);
await p.screenshot({path:'__SHOTS__/h1.png'});console.log('errors',JSON.stringify(errs));await b.close()})();
