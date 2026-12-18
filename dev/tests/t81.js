const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [vw,vh,mob] of [[390,844,true],[1440,900,false]]){const p=await b.newPage({viewport:{width:vw,height:vh},deviceScaleFactor:mob?2:1,hasTouch:mob,isMobile:mob});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('.rslide [data-act=wstats]');await p.waitForTimeout(400);await p.screenshot({path:`__SHOTS__/ws_${vw}a.png`,fullPage:false});
await p.click('[data-act=wsp][data-p=all]');await p.waitForTimeout(200);await p.click('.wsp >> nth=3');await p.waitForTimeout(300);
await p.evaluate(()=>document.querySelector('#view').scrollTop=99999);await p.waitForTimeout(200);await p.screenshot({path:`__SHOTS__/ws_${vw}b.png`});
await p.click('[data-act=wsback]');await p.waitForTimeout(300);console.log(vw,'back to',await p.locator('h1').first().innerText());
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('section[aria-label="Колесо балансу"] [data-act=wstats]');await p.waitForTimeout(300);await p.click('[data-act=wsback]');await p.waitForTimeout(200);console.log(vw,'back to',await p.locator('h1').first().innerText());
await p.close()}
console.log('errors',JSON.stringify(errs));await b.close()})();
