const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const open=async()=>{await p.tap('[data-t=programs]');await p.waitForTimeout(200);await p.tap('[data-act=settings]');await p.waitForTimeout(300);await p.locator('[data-act=admin]').scrollIntoViewIfNeeded();await p.tap('[data-act=admin]');await p.waitForTimeout(300)};
await open();
await p.fill('#ad_user','wife@example.com');await p.tap('[data-act=aduseradd]');await p.waitForTimeout(300);
await p.fill('#ad_user','mom@example.com');await p.tap('[data-act=aduseradd]');await p.waitForTimeout(300);
await p.locator('[data-eggu]').first().check();await p.locator('[data-eggu]').nth(1).check();await p.fill('#egg_new','friend@example.com');await p.tap('[data-act=eggadd]');await p.waitForTimeout(500);
console.log('rows',await p.locator('[data-act=eggdel]').count(),'cands',await p.locator('[data-eggu]').count(),'users',await p.locator('[data-act=aduserdel]').count());
// simulate wife having seen it
await p.evaluate(()=>{const k=Object.keys(localStorage).find(k=>/^tsili-v2-demo-\d+$/.test(k));const R=JSON.parse(localStorage.getItem(k));const S=R['demo-fin']||R;const e=S.eggs.find(e=>e.to==='wife@example.com');e.shownAt=Date.now()-3600e3;e.upd=Date.now();localStorage.setItem(k,JSON.stringify(R))});
await p.reload();await p.waitForTimeout(500);await open();
await p.locator('text=Пасхалка із серцем').scrollIntoViewIfNeeded();await p.screenshot({path:'__SHOTS__/g5.png'});
console.log((await p.locator('.card:has([data-act=eggadd])').innerText()).replace(/\n+/g,' | '));
console.log('errors',JSON.stringify(errs));await b.close()})();
