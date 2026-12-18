const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.waitForTimeout(200);const sec=p.locator('h2:has-text("Колесо балансу")').first();await sec.scrollIntoViewIfNeeded();
console.log('newwheel btn',await p.locator('[data-act=newwheel]').count(),'tiles',await p.locator('section:has([data-act=editwheel])').count());
await p.locator('section:has([data-act=editwheel])').screenshot({path:'__SHOTS__/tile1.png'});
await p.click('[data-act=editwheel]');await p.waitForTimeout(300);console.log('prog select',await p.locator('#w_prog').count());await p.click('#sheet button[type=submit]');await p.waitForTimeout(300);
await p.click('[data-act=wstats]');await p.waitForTimeout(300);console.log('h1',await p.locator('#view h1').first().innerText());
console.log('errors',JSON.stringify(errs));await b.close()})();
