const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const cs of ['light','dark']){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:cs});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.click('[data-act=pmode][data-m=week]');await p.click('[data-act=ptray]');await p.waitForTimeout(300);await p.evaluate(()=>document.querySelector('#view').scrollTop=150);await p.waitForTimeout(300);
await p.screenshot({path:'__SHOTS__/m_'+cs+'.png'});console.log(cs,JSON.stringify(errs));await p.close()}await b.close()})();
