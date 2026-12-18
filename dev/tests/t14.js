const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
await p.click('[data-t=goals]');await p.click('text=Подовжити виплати до червня 2027');await p.waitForTimeout(200);
const c=await p.$$('.card');await c[0].screenshot({path:'__SHOTS__/m1.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
