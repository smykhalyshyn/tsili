const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.click('[data-act=editprog] >> nth=0');await p.waitForTimeout(300);
await p.fill('#p_end','');await p.click('#pane button[type=submit]');await p.waitForTimeout(200);
console.log('toast:',await p.locator('#toast').innerText(),'sheet open:',await p.locator('#sheet.on').count());
await p.fill('#p_start','');await p.click('#pane button[type=submit]');await p.waitForTimeout(200);console.log('saved, sheet open:',await p.locator('#sheet.on').count());
console.log('errors',JSON.stringify(errs));await b.close()})();
