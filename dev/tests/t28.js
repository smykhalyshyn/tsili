const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);await p.click('[data-t=goals]');await p.waitForTimeout(200);
console.log(await p.$$eval('#view button.card.gl',x=>x.map(e=>(e.querySelector('.prog')||{}).textContent+' | '+e.querySelector('div[style*="17px"]').textContent+' | '+((e.querySelector('.sub')||{}).textContent||''))));
await p.screenshot({path:'__SHOTS__/y1.png'});console.log('errors',JSON.stringify(errs));await b.close()})();
