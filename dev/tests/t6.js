const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
const a=await p.$$('article .crit');console.log('charts',a.length);
for(let i=0;i<Math.min(4,a.length);i++){await a[i].screenshot({path:'__SHOTS__/f'+i+'.png'})}
console.log('errors',JSON.stringify(errs));await b.close()})();
