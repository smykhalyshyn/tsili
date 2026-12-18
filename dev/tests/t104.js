const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:1280,height:900}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.click('[data-act=pmode][data-m=week]');await p.waitForTimeout(300);
const box=p.locator('[data-drop=wtray]');const ids=()=>box.locator('[data-drag]').evaluateAll(a=>a.map(x=>x.dataset.drag));const before=await ids();
const r=box.locator('[data-drag]');const a=await r.nth(4).boundingBox(),c=await r.nth(1).boundingBox();
await p.mouse.move(a.x+a.width*.6,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x+a.width*.6,a.y+a.height/2-8,{steps:3});await p.mouse.move(c.x+c.width*.6,c.y+3,{steps:10});await p.mouse.up();await p.waitForTimeout(300);
const after=await ids();console.log('moved idx:',after.indexOf(before[4]),'expected 1');
// week cell: drag a tray item into current week, then another, then reorder
const wk=p.locator('[data-drop=week].cur');for(const n of [0,0]){const s=await box.locator('[data-drag]').nth(n).boundingBox();const d=await wk.boundingBox();await p.mouse.move(s.x+s.width*.6,s.y+s.height/2);await p.mouse.down();await p.mouse.move(s.x+s.width*.6,s.y+4,{steps:3});await p.mouse.move(d.x+d.width/2,d.y+d.height-6,{steps:10});await p.mouse.up();await p.waitForTimeout(300)}
const wids=()=>p.locator('[data-drop=week].cur [data-drag]').evaluateAll(a=>a.map(x=>x.dataset.drag));const wb=await wids();console.log('week items:',wb.length);
const wr=p.locator('[data-drop=week].cur [data-drag]');const wa=await wr.nth(wb.length-1).boundingBox(),wc=await wr.nth(0).boundingBox();
await p.mouse.move(wa.x+wa.width*.6,wa.y+wa.height/2);await p.mouse.down();await p.mouse.move(wa.x+wa.width*.6,wa.y+2,{steps:3});await p.mouse.move(wc.x+wc.width*.6,wc.y+3,{steps:10});await p.mouse.up();await p.waitForTimeout(300);
const wa2=await wids();console.log('week reorder:',wa2[0]===wb[wb.length-1]?'OK':'FAIL');
console.log('errors',JSON.stringify(errs));await b.close()})();
