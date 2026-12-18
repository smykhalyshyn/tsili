const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>errs.push(e.stack));p.on('console',m=>{if(m.type()==='error'&&!/jsdelivr|supabase|Failed to load/.test(m.text()))errs.push(m.text())});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(700);
await p.click('[data-t=road]');await p.waitForTimeout(300);
await p.screenshot({path:'__SHOTS__/road_m.png'});
const tip=async()=>await p.locator('#rtip').innerText().catch(()=>'-');
const drag=async(sel,dx,fromRight)=>{const bx=await p.locator(sel).first().boundingBox();const x=fromRight===1?bx.x+bx.width-3:fromRight===-1?bx.x+3:bx.x+bx.width/2,y=bx.y+bx.height/2;await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+10,y,{steps:2});await p.mouse.move(x+dx,y,{steps:6});const t=await tip();await p.mouse.up();await p.waitForTimeout(250);return t};
console.log('move prog:',await drag('[data-rb^="p:"]',120));
console.log('toast:',await p.locator('#utoast').innerText().catch(()=>''));
console.log('resize goal r:',await drag('[data-rb^="g:"]',90,1));
console.log('diamond:',await drag('[data-rd^="g:"]',-60));
// expand goal
await p.locator('[data-act=rexp]').first().click();await p.waitForTimeout(200);
console.log('task rows:',await p.locator('.rrow.t').count());
// tray drop
const chips=await p.locator('[data-rt]').count();console.log('tray chips',chips,await p.locator('.rtray').innerText());
if(chips){const c=await p.locator('[data-rt]').first().boundingBox();const tr=await p.locator('.rrow.add .rt').first().boundingBox();await p.mouse.move(c.x+20,c.y+10);await p.mouse.down();await p.mouse.move(c.x+40,c.y-20,{steps:3});await p.mouse.move(tr.x+tr.width*0.45,tr.y+tr.height/2,{steps:8});console.log('tray tip:',await tip());await p.mouse.up();await p.waitForTimeout(250);console.log('after tray',await p.locator('.rtray b').first().innerText())}
// add from map
const ar=await p.locator('.rhov').first().boundingBox();await p.mouse.move(ar.x+ar.width*0.6,ar.y+ar.height/2);await p.mouse.click(ar.x+ar.width*0.6,ar.y+ar.height/2);await p.waitForTimeout(200);
await p.keyboard.type('Тестова ціль');await p.keyboard.press('Enter');await p.waitForTimeout(250);
console.log('added:',await p.locator('.rnm:has-text("Тестова ціль")').count(), await p.locator('.rlb.hint').innerText().catch(()=>''));
await p.keyboard.press('Escape');await p.waitForTimeout(150);
await p.click('[data-act=rmode][data-m=w]');await p.waitForTimeout(250);
await p.screenshot({path:'__SHOTS__/road_w.png'});
// form
await p.locator('.rrow.g [data-act=editgoal]').first().click();await p.waitForTimeout(250);
await p.click('[data-act=gper][data-k=m1]');console.log('per chips:',await p.inputValue('#g_pf'),await p.inputValue('#g_pt'));
await p.screenshot({path:'__SHOTS__/road_form.png'});
await p.locator('[data-form=goal] button[type=submit]').first().click();await p.waitForTimeout(250);
console.log('errs',errs);
const m=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});await m.goto('file://__APP__');await m.waitForTimeout(600);console.log('mobile road tab:',await m.locator('[data-t=road]').count());
await b.close()})();
