const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
const art=(await p.$$('article'))[0];const c=await art.$('.chk:not(.on)');await c.click();await p.waitForTimeout(300);
const a2=(await p.$$('article'))[0];await a2.screenshot({path:'__SHOTS__/l1.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
