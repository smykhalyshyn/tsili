const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(700);
await p.evaluate(()=>{const b=document.createElement('button');b.dataset.act='admin';b.id='xa';document.body.appendChild(b)});await p.evaluate(()=>document.getElementById('xa').click());await p.waitForTimeout(300);
const secs=await p.locator('#pane .sec').allInnerTexts();console.log('secs',secs);
// add to lotus by email
await p.fill('#egg_new_lotus','juliana.k55555@gmail.com');await p.click('[data-act=eggadd][data-k=lotus]');await p.waitForTimeout(400);
await p.fill('#egg_new_lotus','test@gmail.com');await p.click('[data-act=eggadd][data-k=lotus]');await p.waitForTimeout(400);
const card=p.locator('.card:below(.sec:has-text("Пасхалка з лотосом"))').first();
console.log('lotus rows:',await p.evaluate(()=>{const k=Object.keys(localStorage).find(k=>/^tsili-v2-demo/.test(k));const R=JSON.parse(localStorage[k]);const D=R['demo-fin']||R;return JSON.stringify(Object.values(R).flatMap(x=>x&&x.eggs?x.eggs:[]).map(e=>[e.kind||'heart',e.to,e.shownAt,!!e.sp]))}));
// heart section unaffected
await p.fill('#egg_new_h','heart@gmail.com');await p.click('[data-act=eggadd][data-k=""]');await p.waitForTimeout(400);
console.log('rows text:',(await p.locator('#pane').innerText()).split('\n').filter(l=>/@|Чекає|Показано|Пасхалка/.test(l)).join(' | '));
await p.screenshot({path:'__SHOTS__/admin_lotus.png',fullPage:true});
// preview lotus
await p.locator('[data-act=lotusprev]').click();await p.waitForTimeout(1200);console.log('preview:',await p.locator('#lotus').count());
console.log('errs',errs);await b.close()})();
