const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(500);
console.log(await p.$$eval('article',x=>x.map(a=>a.dataset.fin+' '+a.querySelector('h2,div[style*="16px"]').textContent.trim())));
await p.screenshot({path:'__SHOTS__/u0.png',fullPage:false});
await p.evaluate(()=>{const v=document.querySelector('#view');v.style.height='auto';v.style.overflow='visible';document.body.style.overflow='visible';document.querySelector('#app').style.height='auto'});
await p.screenshot({path:'__SHOTS__/u1.png',fullPage:true});
console.log('errors',JSON.stringify(errs));await b.close()})();
