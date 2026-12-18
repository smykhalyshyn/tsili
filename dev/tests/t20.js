const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
const n0=await p.$$eval('article',x=>x.length);await (await p.$('[data-act=ndtog]')).scrollIntoViewIfNeeded();await p.screenshot({path:'__SHOTS__/q1.png'});
await p.click('[data-act=ndtog]');await p.waitForTimeout(200);const n1=await p.$$eval('article',x=>x.length);console.log(n0,n1);
console.log('errors',JSON.stringify(errs));await b.close()})();
