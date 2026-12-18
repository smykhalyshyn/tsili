const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
const a=await p.$$('article');await a[0].scrollIntoViewIfNeeded();await p.evaluate(()=>document.querySelector('#view').scrollTop=280);
await p.screenshot({path:'__SHOTS__/e1.png'});
const t=await p.$$('article');const tel=t[4];await tel.scrollIntoViewIfNeeded();await p.screenshot({path:'__SHOTS__/e2.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
