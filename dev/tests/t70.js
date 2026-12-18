const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const q of ['','?egg=1']){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__'+q);await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.locator('.task:not(.done) [data-act=toggle]').first().tap();await p.waitForTimeout(1200);
console.log(q||'(none)','egg shown',await p.locator('#egg').count());if(q){await p.screenshot({path:'__SHOTS__/e1.png'});await p.waitForTimeout(2300);await p.screenshot({path:'__SHOTS__/e2.png'});await p.tap('[data-egg-close]');await p.waitForTimeout(500);console.log('closed',await p.locator('#egg').count())}
await p.close()}
console.log('errors',JSON.stringify(errs));await b.close()})();
