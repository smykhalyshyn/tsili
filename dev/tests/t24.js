const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
await p.click('[data-t=goals]');await p.waitForTimeout(200);
await p.click('[data-act=pgc] >> nth=0');await p.click('[data-act=pgc] >> nth=1');await p.waitForTimeout(200);
await p.screenshot({path:'__SHOTS__/v1.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
