const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(600);
const D='__SHOTS__/';
await p.screenshot({path:D+'a1.png'});
// go to slide with Енергія і сон / Лягати спати
const n=await p.$$eval('.slide',x=>x.length);console.log('slides',n);
for(let i=0;i<n;i++){const t=await p.$eval('#car',c=>c.children[0]&&1);}
await p.click('[data-act=slide][data-d="1"]');await p.waitForTimeout(500);await p.screenshot({path:D+'a2.png'});
await p.click('[data-act=slide][data-d="1"]');await p.waitForTimeout(500);await p.screenshot({path:D+'a3.png'});
// complete a task on current slide
const cur=await p.evaluate(()=>{const car=document.querySelector('#car');return Math.round(car.scrollLeft/(car.clientWidth-24))});
const sl=(await p.$$('.slide'))[cur];const chk=await sl.$('.chk:not(.on)');if(chk){await chk.click();await p.waitForTimeout(400)}
await p.screenshot({path:D+'a4.png'});await p.evaluate(()=>document.querySelector('#view').scrollTop=500);await p.screenshot({path:D+'a5.png'});
const hs=await p.$('svg[data-hill]');if(hs){const bb=await hs.boundingBox();await p.mouse.click(bb.x+bb.width*0.7,bb.y+bb.height*0.4);await p.waitForTimeout(100);await p.screenshot({path:D+'a6.png'})}
await p.click('[data-t=goals]');await p.waitForTimeout(200);await p.screenshot({path:D+'b1.png'});
await p.click('text=Подовжити виплати до червня 2027');await p.waitForTimeout(200);await p.screenshot({path:D+'b2.png'});
await p.evaluate(()=>document.querySelector('#view').scrollTop=700);await p.screenshot({path:D+'b3.png'});
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.screenshot({path:D+'c1.png'});
await p.click('[data-act=editprog] >> nth=1');await p.waitForTimeout(200);await p.screenshot({path:D+'c2.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
