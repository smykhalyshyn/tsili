const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:1280,height:900}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
async function test(label,boxSel){const box=p.locator(boxSel).first();if(!await box.count()){console.log(label,': NO CONTAINER');return}await box.scrollIntoViewIfNeeded();
 const ids=async()=>box.locator('[data-drag]').evaluateAll(a=>a.map(x=>x.dataset.drag));const before=await ids();if(before.length<2){console.log(label,': <2 items');return}
 const rows=box.locator('[data-drag]');const a=await rows.nth(before.length-1).boundingBox(),c=await rows.nth(0).boundingBox();
 await p.mouse.move(a.x+a.width*0.6,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x+a.width*0.6,a.y+a.height/2-8,{steps:3});await p.mouse.move(c.x+c.width*0.6,c.y+3,{steps:10});await p.mouse.up();await p.waitForTimeout(300);
 const box2=p.locator(boxSel).first();const after=await box2.locator('[data-drag]').evaluateAll(a=>a.map(x=>x.dataset.drag));
 console.log(label,':',after[0]===before[before.length-1]?'OK':'moved to index '+after.indexOf(before[before.length-1]),before.length,'→',after.length)}
const go=async t=>{await p.click(`[data-t=${t}]`);await p.waitForTimeout(250)};
await test('today inbox','article[aria-label="Вхідні"] .tsort');
await go('tasks');await test('tasks date section','.tsort[data-keep]');
await p.click('[data-act=tg][data-k=prog]');await p.waitForTimeout(200);await test('tasks by program','.tsort[data-keep]:has([data-drag] ~ [data-drag])');
await p.click('[data-act=tg][data-k=goal]');await p.waitForTimeout(200);await test('tasks by goal','.tsort[data-g]:has([data-drag] ~ [data-drag])');
await go('plan');await test('plan day tray','[data-drop=tray]');
await p.click('[data-act=pmode][data-m=week]');await p.waitForTimeout(200);await test('plan week tray','[data-drop=wtray]');await test('plan week cell','[data-drop=week]:has(.calt [data-drag] ~ [data-drag])');
await go('programs');await p.click('[data-act=pview][data-k=s]');await p.waitForTimeout(200);await p.click('[data-act=ssel]:has-text("Енергія")');await p.click('[data-act=sselg]:has-text("Лягати")');await p.waitForTimeout(200);await test('structure desktop col3','section[aria-label="Задачі"] .tsort');
const lists=await p.locator('section[aria-label="Задачі"] [data-drag] .st-name b').allInnerTexts();console.log('col3 now:',lists.join(' / '));
console.log('errors',JSON.stringify(errs));await b.close()})();
