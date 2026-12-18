const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.click('[data-act=pview][data-k=s]');await p.click('section[aria-label="Енергія і сон"] [data-act=stog]');await p.click('[data-act=stog][aria-label*="Лягати"]');await p.waitForTimeout(200);
await p.screenshot({path:'shots/st_dark.png'});console.log('errors',JSON.stringify(errs));await b.close()})();
