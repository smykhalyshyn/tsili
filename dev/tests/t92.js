const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-t=programs]');await p.waitForTimeout(200);await p.tap('[data-act=pview][data-k=s]');await p.waitForTimeout(200);
await p.screenshot({path:'shots/st1.png'});
// expand Енергія і сон and a goal
await p.tap('section[aria-label="Енергія і сон"] [data-act=stog]');await p.waitForTimeout(150);
await p.tap('[data-act=stog][aria-label*="Лягати спати"]');await p.waitForTimeout(150);
await p.screenshot({path:'shots/st2.png'});
// chain: new program -> goal -> task
await p.fill('[data-form=sadd][data-k=prog] input','Дім і сімʼя');await p.press('[data-form=sadd][data-k=prog] input','Enter');await p.waitForTimeout(200);
console.log('focus after prog:',await p.evaluate(()=>{const a=document.activeElement;return a&&a.closest('form')?a.closest('form').dataset.k:'none'}));
await p.keyboard.type('Затишний дім');await p.keyboard.press('Enter');await p.waitForTimeout(200);
console.log('focus after goal:',await p.evaluate(()=>{const a=document.activeElement;return a&&a.closest('form')?a.closest('form').dataset.k:'none'}));
await p.keyboard.type('Повісити полиці');await p.keyboard.press('Enter');await p.waitForTimeout(200);
console.log('new prog card:',(await p.locator('section[aria-label="Дім і сімʼя"]').innerText()).replace(/\n/g,' | '));
// tap grip on a task -> move sheet
await p.tap('[data-sgrip][data-k=task][aria-label*="Почитати"]');await p.waitForTimeout(300);
console.log('sheet:',(await p.locator('#pane').innerText()).slice(0,200).replace(/\n/g,' | '));
await p.screenshot({path:"shots/st_sheet.png"});await p.tap(`#pane [data-act=sdo][data-to]:has-text("Затишний дім")`);await p.waitForTimeout(300);
console.log('utoast:',await p.locator('#utoast').innerText().catch(()=>'-'));
await p.screenshot({path:'shots/st3.png'});
await p.tap('#utoast button');await p.waitForTimeout(200);
console.log('after undo, Лягати has Почитати:',await p.locator('[data-row]:has-text("Почитати")').count());
// touch drag goal "Зимовий гардероб" (in _np) to program "Дім і сімʼя"
await p.tap('section[aria-label="Цілі без програми"] [data-act=stog]');await p.waitForTimeout(200);
const g=p.locator('[data-sgrip][data-k=goal][aria-label*="Зимовий гардероб"]');await g.scrollIntoViewIfNeeded();const bb=await g.boundingBox();
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x=bb.x+bb.width/2,y=bb.y+bb.height/2;await T('touchStart',x,y);await p.waitForTimeout(400);
console.log('overlay:',await p.locator('#sdov').count());await p.screenshot({path:'shots/st4.png'});
const tg=await p.locator('#sdov [data-sdrop]:has-text("Дім і сімʼя")').boundingBox();
for(let i=1;i<=12;i++){await T('touchMove',x+(tg.x+40-x)*i/12,y+(tg.y+tg.height/2-y)*i/12);await p.waitForTimeout(16)}
await p.screenshot({path:'shots/st5.png'});await T('touchEnd');await p.waitForTimeout(300);
console.log('moved:',(await p.locator('section[aria-label="Дім і сімʼя"]').innerText()).replace(/\n/g,' | '));
// tap name opens form
await p.tap('[data-act=sopen][data-k=goal]:has-text("Затишний дім")');await p.waitForTimeout(300);console.log('goal form name:',await p.inputValue('#g_name'));
await p.tap('#pane [data-act=close]');await p.waitForTimeout(200);
// ext full form for task
await p.fill('[data-form=sadd][data-k=task][data-p] input >> nth=0','Тест повна форма');await p.tap('[data-act=saddfull][data-k=task] >> nth=0');await p.waitForTimeout(300);console.log('task form:',await p.inputValue('#t_name'));
console.log('errors',JSON.stringify(errs));await b.close()})();
