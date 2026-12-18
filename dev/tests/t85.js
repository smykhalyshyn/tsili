const {chromium,webkit}=require('playwright');
(async()=>{for(const [name,bt] of [['chromium',chromium],['webkit',webkit]]){let b;try{b=await bt.launch()}catch(e){console.log(name,'n/a');continue}
const errs=[];const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('[data-act=editwheel]');await p.waitForTimeout(400);
await p.locator('#sheet').screenshot({path:`__SHOTS__/sel_${name}.png`});
await p.evaluate(()=>{const s=document.querySelector('#sheet .sh, #sheet [class*=body], #sheet');s.scrollTop=9999;document.querySelectorAll('#sheet *').forEach(e=>{if(e.scrollHeight>e.clientHeight+10)e.scrollTop=9999})});await p.waitForTimeout(200);
await p.locator('#sheet').screenshot({path:`__SHOTS__/sel2_${name}.png`});
console.log(name,'errors',JSON.stringify(errs));await b.close()}})();
