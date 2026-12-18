const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const cs of ['light','dark']){const p=await b.newPage({viewport:{width:390,height:2600},deviceScaleFactor:1,colorScheme:cs});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.click('[data-act=pmode][data-m=week]');await p.click('[data-act=ptray]');await p.waitForTimeout(300);
for(let i=0;i<5;i++){await p.evaluate(()=>document.querySelector('#view').scrollTop=99999);await p.waitForTimeout(400)}
await p.evaluate(()=>{const v=document.querySelector('#view');v.scrollTop=0});await p.waitForTimeout(200);
const cols=await p.evaluate(()=>[...document.querySelectorAll('.calm')].map(e=>e.textContent+':'+getComputedStyle(e).color).join(' | '));console.log(cs,cols);await p.close()}await b.close()})();
