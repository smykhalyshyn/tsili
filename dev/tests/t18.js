const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const A=()=>p.$('article:has-text("Зимовий гардероб")');let a=await A();await a.scrollIntoViewIfNeeded();
// standalone goal with undated tasks (no hill): complete all three
for(let i=0;i<2;i++){a=await A();const c=await a.$('.chk:not(.on)');await c.click();await p.waitForTimeout(i==1?150:120);if(i==0){a=await A();await a.screenshot({path:'__SHOTS__/p1.png'})}}
await p.waitForTimeout(250);a=await A();await a.screenshot({path:'__SHOTS__/p2.png'});
await p.waitForTimeout(900);a=await A();await a.screenshot({path:'__SHOTS__/p3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
