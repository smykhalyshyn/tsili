const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.click('[data-act=pview][data-k=s]');await p.click('[data-act=ssel][data-p=_ib]');await p.waitForTimeout(200);
await p.screenshot({path:'shots/sd_ib.png'});
const a=await p.locator('[data-sgrip][data-k=task][aria-label*="Купити подарунок"]').boundingBox();await p.mouse.move(a.x+a.width/2,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x-20,a.y+10,{steps:3});
const d=await p.locator('[data-sdrop=goal]:has-text("Подарунки на Миколая")').boundingBox();await p.mouse.move(d.x+d.width/2,d.y+d.height/2,{steps:10});await p.mouse.up();await p.waitForTimeout(300);
console.log('col3:',(await p.locator('section[aria-label="Задачі"]').innerText()).replace(/\n/g,' | '));
console.log('errors',JSON.stringify(errs));await b.close()})();
