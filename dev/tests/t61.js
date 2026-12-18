const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('.btn[data-act=notes]');await p.waitForTimeout(300);await p.screenshot({path:'__SHOTS__/n5.png'});await b.close()})();
