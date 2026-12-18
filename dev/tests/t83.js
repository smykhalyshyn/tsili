const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const btn=()=>p.locator('.rslide [data-act=wiz]').first().innerText();console.log('before',await btn());
await p.locator('.rslide [data-act=wiz]').first().click();await p.waitForTimeout(500);
for(let k=0;k<8;k++){await p.focus('#spw').catch(()=>{});await p.keyboard.press('ArrowUp');await p.keyboard.press('ArrowUp');await p.click('#wznext');await p.waitForTimeout(350)}
await p.click('[data-act=wzsave]');await p.waitForTimeout(500);
console.log('after',await btn());console.log('errors',JSON.stringify(errs));await b.close()})();
