const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=tasks]');await p.waitForTimeout(300);const a=p.locator('#view article');const n=await a.count();for(let i=0;i<Math.min(n,8);i++)console.log(i,(await a.nth(i).innerText()).replace(/\n/g,' | '));
await b.close()})();
