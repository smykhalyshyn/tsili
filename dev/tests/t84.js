const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('.rslide [data-act=wstats]');await p.waitForTimeout(300);
for(const k of ['m','q','y','all']){await p.click(`[data-act=wsp][data-p=${k}]`);await p.waitForTimeout(150);console.log(k,await p.locator('.wshm .sec').innerText())}
await p.click('[data-act=wsp][data-p=y]');await p.waitForTimeout(150);const h=p.locator('.wshm');await h.scrollIntoViewIfNeeded();await h.screenshot({path:'__SHOTS__/hm_y.png'});
await p.click('.wsp >> nth=4');await p.waitForTimeout(200);await p.evaluate(()=>document.querySelector('#view').scrollTop=99999);await p.screenshot({path:'__SHOTS__/big_y.png'});
await p.click('[data-act=wsback]');await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('[data-act=editwheel]');await p.waitForTimeout(300);
await p.screenshot({path:'__SHOTS__/wform.png'});await p.click('#sheet button[type=submit]');await p.waitForTimeout(300);
console.log('h2',await p.locator('section h2').filter({hasText:'Колесо'}).first().innerText());
console.log('errors',JSON.stringify(errs));await b.close()})();
