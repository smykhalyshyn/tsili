const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(400);
await p.setViewportSize({width:844,height:390});await p.waitForTimeout(700);await p.screenshot({path:'__SHOTS__/z1.png'});
await p.setViewportSize({width:390,height:844});await p.waitForTimeout(700);
const r=await p.evaluate(()=>{const t=document.querySelector('#tabs').getBoundingClientRect();return {tabsBottom:Math.round(t.bottom),h:innerHeight,scroll:scrollY}});console.log(JSON.stringify(r));
await p.screenshot({path:'__SHOTS__/z2.png'});console.log('errors',JSON.stringify(errs));await b.close()})();
