const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
const D='__SHOTS__/';
await p.screenshot({path:D+'d1.png'});
const el=await p.$('text=Гуляти 30 хвилин щодня');await el.scrollIntoViewIfNeeded();await p.evaluate(()=>document.querySelector('#view').scrollTop+=0);
const box=await p.$$('article');console.log('cards',box.length);
for(const [i,n] of [[1,'d2'],[3,'d3']]){await box[i].scrollIntoViewIfNeeded();await p.screenshot({path:D+n+'.png'})}
console.log('errors',JSON.stringify(errs));await b.close()})();
