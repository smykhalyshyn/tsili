const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:1280,height:900}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.waitForTimeout(200);console.log('seg:',(await p.locator('[data-act=pmode]').allInnerTexts()).join('/'));
await p.click('[data-act=pmenu]');await p.waitForTimeout(200);console.log('menu:',(await p.locator('#pane').innerText()).replace(/\n/g,' | '));await p.screenshot({path:'shots/pmenu.png'});
await p.click('[data-act=phours]');await p.waitForTimeout(200);console.log('hours first:',await p.locator('.hr span').first().innerText());
await p.click('[data-act=pmenu]');await p.click('[data-act=pslots]');await p.waitForTimeout(200);console.log('slots:',(await p.locator('#pane').innerText()).slice(0,160).replace(/\n/g,' | '));
await p.click('[data-act=close]');await p.click('[data-act=pmenu]');await p.fill('#pm_date','2026-12-15');await p.click('[data-act=pgo]');await p.waitForTimeout(200);console.log('day:',await p.locator('#view .sub').first().innerText());
// goal view reorder
await p.click('[data-t=goals]');await p.waitForTimeout(200);await p.click('[data-act=opengoal]:has-text("Зимовий гардероб")');await p.waitForTimeout(300);
const names=async()=>(await p.locator('.tsort [data-drag] .tx').allInnerTexts()).join(' / ');console.log('before:',await names());
const rows=p.locator('.tsort [data-drag]');const a=await rows.nth(2).boundingBox(),c=await rows.nth(0).boundingBox();
await p.mouse.move(a.x+a.width/2,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x+a.width/2,a.y+a.height/2-10,{steps:3});await p.mouse.move(c.x+c.width/2,c.y+5,{steps:10});await p.screenshot({path:'shots/reorder.png'});await p.mouse.up();await p.waitForTimeout(300);
console.log('after:',await names());
// click name still opens sheet
await p.click('.tsort [data-drag] .tx >> nth=0');await p.waitForTimeout(300);console.log('sheet open:',await p.locator('#sheet.on').count());await p.click('[data-act=close]');
await p.reload();await p.waitForTimeout(500);await p.click('[data-t=goals]');await p.click('[data-act=opengoal]:has-text("Зимовий гардероб")');await p.waitForTimeout(300);console.log('persist:',await names());
// tasks grouped by goal: move between goals
await p.click('[data-t=tasks]');await p.click('[data-act=tg][data-k=goal]');await p.waitForTimeout(200);
const src=p.locator('.tsort [data-drag]:has-text("Купити зимові черевики")');const sb=await src.boundingBox();const dst=p.locator('.tsort[data-g]:has([data-drag]:has-text("Заклеїти щілину"))');const db=await dst.boundingBox();
await p.mouse.move(sb.x+sb.width/2,sb.y+sb.height/2);await p.mouse.down();await p.mouse.move(sb.x+sb.width/2,sb.y+5,{steps:3});await p.mouse.move(db.x+db.width/2,db.y+db.height-4,{steps:14});await p.mouse.up();await p.waitForTimeout(300);
console.log('moved to goal:',(await dst.innerText()).replace(/\n/g,' / '));console.log('utoast:',await p.locator('#utoast').innerText().catch(()=>'-'));
console.log('errors',JSON.stringify(errs));await b.close()})();
