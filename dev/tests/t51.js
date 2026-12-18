const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='__SHOTS__/';const errs=[];
const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.screenshot({path:D+'w10.png'});
await p.click('[data-act=wiz]');await p.waitForTimeout(500);await p.keyboard.press('ArrowRight');await p.waitForTimeout(300);await p.keyboard.press('7');await p.waitForTimeout(900);await p.keyboard.press('0');await p.waitForTimeout(400);await p.screenshot({path:D+'w11.png'});
console.log('step',await p.locator('#wzn').innerText());await p.keyboard.press('Escape');await p.waitForTimeout(300);
console.log('wiz closed',!(await p.locator('#wiz.on').count()));
// create new wheel
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('[data-act=newwheel]');await p.waitForTimeout(200);
await p.fill('#w_name','Робоче колесо');await p.click('[data-act=secdel] >> nth=7');await p.click('[data-act=secdel] >> nth=6');await p.click('[data-act=secadd]');await p.keyboard.type('Відпочинок');
await p.click('[data-wday="2"] >> xpath=..');await p.click('form[data-form=wheel] button[type=submit]');await p.waitForTimeout(400);
console.log('wheels',await p.locator('.wheel').count(), (await p.locator('section[aria-label="Робоче колесо"] .wzl').innerText()).replace(/\n/g,' '));
await p.locator('section[aria-label="Робоче колесо"]').scrollIntoViewIfNeeded();await p.screenshot({path:D+'w12.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
