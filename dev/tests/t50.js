const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='__SHOTS__/';const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.screenshot({path:D+'w1.png'});
await p.tap('[data-act=wiz]');await p.waitForTimeout(600);await p.screenshot({path:D+'w2.png'});
await p.tap('[data-act=wzgo][data-d="1"]');await p.waitForTimeout(900);await p.screenshot({path:D+'w3.png'});
for(const v of [7,8,6,7,5,6,6,7]){await p.tap(`.wzb[data-v="${v}"]`);await p.waitForTimeout(250);if(v===8)await p.screenshot({path:D+'w4.png'});await p.waitForTimeout(500)}
await p.waitForTimeout(900);await p.screenshot({path:D+'w5.png'});
await p.tap('[data-act=wzsave]');await p.waitForTimeout(500);await p.screenshot({path:D+'w6.png'});
await p.tap('[data-t=programs]');await p.waitForTimeout(300);await p.locator('text=Колеса балансу').scrollIntoViewIfNeeded();await p.screenshot({path:D+'w7.png'});
await p.tap('[data-act=editwheel]');await p.waitForTimeout(300);await p.screenshot({path:D+'w8.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
