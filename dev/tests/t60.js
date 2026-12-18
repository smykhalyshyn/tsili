const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='__SHOTS__/';const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
console.log('slides',await p.locator('.rslide').count());await p.tap('[data-act=rs][data-d="1"]');await p.waitForTimeout(500);await p.screenshot({path:D+'n1.png'});
const ta=p.locator('[data-qa]').first();await ta.tap();await ta.type('За тепле сонце і за те, що встигла все спокійно.');
await p.evaluate(()=>window.dispatchEvent(new Event('resize')));await p.waitForTimeout(400); // triggers re-render
console.log('kept focus',await p.evaluate(()=>document.activeElement&&document.activeElement.dataset.qa?document.activeElement.value:'lost'));
await p.locator('[data-act=qsave]').first().tap();await p.waitForTimeout(600);await p.screenshot({path:D+'n2.png'});
console.log('toast',await p.locator('#toast').innerText());
await p.tap('.btn[data-act=notes]');await p.waitForTimeout(400);await p.screenshot({path:D+'n3.png',fullPage:false});
console.log('notes count',await p.locator('.ncard').count());await p.fill('#nsearch','Jobcenter');await p.waitForTimeout(200);console.log('search',await p.locator('.ncard').count());
await p.fill('#nsearch','');await p.tap('[data-act=nqtog]');await p.waitForTimeout(200);await p.tap('[data-act=newq]');await p.waitForTimeout(300);await p.fill('#q_text','Який момент дня був найкращим?');await p.tap('form[data-form=question] button[type=submit]');await p.waitForTimeout(300);
console.log('questions',await p.locator('[data-act=editq]').count());
await p.tap('[data-act=newnote]');await p.waitForTimeout(300);await p.fill('#n_text','Проста нотатка');await p.tap('form[data-form=note] button[type=submit]');await p.waitForTimeout(300);console.log('notes after',await p.locator('.ncard').count());
await p.tap('[data-t=today]');await p.waitForTimeout(300);console.log('slides now',await p.locator('.rslide').count());
console.log('errors',JSON.stringify(errs));await b.close()})();
