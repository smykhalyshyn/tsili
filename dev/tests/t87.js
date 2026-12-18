const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('[data-act=editwheel]');await p.waitForTimeout(300);
await p.locator('#sheet').screenshot({path:'__SHOTS__/wform2.png'});
console.log('inputs',await p.locator('#sheet [data-sec], #w_min, #w_max').count());
const cnt=()=>p.locator('section:has([data-act=editwheel]) .wzl li').count();const before=await cnt();
await p.click('#sheet button[type=submit]');await p.waitForTimeout(300);
console.log('sectors',before,await cnt());
// delete and recreate
await p.click('[data-act=editwheel]');await p.waitForTimeout(300);await p.click('[data-act=delwheel]');await p.waitForTimeout(300);
const c=p.locator('button:has-text("Видалити")').last();if(await c.isVisible().catch(()=>false))await c.click();await p.waitForTimeout(300);
console.log('create btn',await p.locator('[data-act=newwheel]').count());
if(await p.locator('[data-act=newwheel]').count()){await p.click('[data-act=newwheel]');await p.waitForTimeout(300);await p.click('#sheet button[type=submit]');await p.waitForTimeout(300);
console.log('new sectors',await cnt(),(await p.locator('section:has([data-act=editwheel]) .wzl').innerText()).replace(/\n/g,' '))}
console.log('errors',JSON.stringify(errs));await b.close()})();
