const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(600);
const a=await p.$$('article .crit');await a[0].screenshot({path:'__SHOTS__/j0.png'});
await p.click('[data-act=hidec] >> nth=0');await p.waitForTimeout(200);
const a2=await p.$$('article .crit');await a2[1].screenshot({path:'__SHOTS__/j1.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
