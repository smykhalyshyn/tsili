const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
const a=await p.$('article:has-text("Розуміти телефонні")');await a.scrollIntoViewIfNeeded();await a.screenshot({path:'__SHOTS__/o3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
