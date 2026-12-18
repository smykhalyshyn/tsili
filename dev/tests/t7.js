const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.screenshot({path:'__SHOTS__/g1.png'});
await p.click('[data-act=rs][data-d="1"]');await p.waitForTimeout(500);await p.click('.rslide >> nth=1 >> [data-act=rch]');await p.waitForTimeout(300);
await p.screenshot({path:'__SHOTS__/g2.png'});
await p.click('.rslide >> nth=1 >> [data-act=check][data-v="7"]');await p.waitForTimeout(300);await p.screenshot({path:'__SHOTS__/g3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
