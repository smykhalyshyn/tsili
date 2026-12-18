const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const c=p.locator('.rslide:has([data-act=wstats])').first();await c.scrollIntoViewIfNeeded();await c.screenshot({path:'__SHOTS__/wcard.png'});
console.log(await c.innerText());await c.locator('[data-act=wiz]').click();await p.waitForTimeout(400);console.log('wizard',await p.locator('#wiz').isVisible());
console.log('errors',JSON.stringify(errs));await b.close()})();
