const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(600);
const idx=async()=>p.evaluate(()=>document.querySelector('#rsl')&&document.querySelector('#rsl').textContent);
for(let k=0;k<4;k++){const i=+(await idx())-1;await p.click(`.rslide >> nth=${i} >> [data-act=check] >> nth=4`);await p.waitForTimeout(600);console.log('after',k,await idx(),await p.$$eval('.rslide',x=>x.length))}
await p.screenshot({path:'__SHOTS__/i1.png'});
await p.click('[data-act=remopen]');await p.waitForTimeout(300);await p.screenshot({path:'__SHOTS__/i2.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
