const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='__SHOTS__/';const errs=[];
// desktop
let p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.waitForTimeout(300);await p.screenshot({path:D+'p1.png'});
// mouse drag first tray chip into "Час з донькою"
const chip=p.locator('.ptray [data-drag]').first();const name=await chip.locator('.pnm').innerText();
const cb=await chip.boundingBox();const slot=p.locator('.slot',{hasText:'Час з донькою'});await slot.scrollIntoViewIfNeeded();
const sb=await slot.boundingBox();const cb2=await chip.boundingBox();
await p.mouse.move(cb2.x+60,cb2.y+15);await p.mouse.down();await p.mouse.move(cb2.x+80,cb2.y+30,{steps:3});await p.mouse.move(sb.x+80,sb.y+60,{steps:12});await p.waitForTimeout(100);await p.screenshot({path:D+'p2.png'});await p.mouse.up();await p.waitForTimeout(300);
console.log('dragged',name.split('\n')[0],'->',await p.locator('.slot',{hasText:'Час з донькою'}).innerText());
await p.screenshot({path:D+'p3.png'});
// open new slot sheet via hour click
await p.click('.hb[data-t="15:00"]');await p.waitForTimeout(200);await p.fill('#sl_name','Тест');await p.selectOption('#sl_rep','weekly');await p.screenshot({path:D+'p4.png'});
await p.click('form[data-form=slot] button[type=submit]');await p.waitForTimeout(300);
console.log('slots',await p.locator('.slot .nm').allInnerTexts());
// task sheet slot select
await p.locator('.slot [data-act=ptask]').first().click();await p.waitForTimeout(200);console.log('slot select', await p.locator('#t_slot').inputValue().catch(()=>'none'));await p.keyboard.press('Escape');
await p.close();
// mobile with touch via CDP
p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-t=plan]');await p.waitForTimeout(400);await p.screenshot({path:D+'p5.png'});
const c=await p.locator('.ptray [data-drag]').first().boundingBox();const s2=await p.locator('.slot',{hasText:'Час з донькою'}).boundingBox();
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x0=c.x+80,y0=c.y+15;await T('touchStart',x0,y0);await p.waitForTimeout(450);
const tx=s2.x+60,ty=Math.min(s2.y+40,830);for(let i=1;i<=15;i++){await T('touchMove',x0+(tx-x0)*i/15,y0+(ty-y0)*i/15);await p.waitForTimeout(16)}
await p.screenshot({path:D+'p6.png'});await T('touchEnd');await p.waitForTimeout(400);
console.log('touch slot ->',(await p.locator('.slot',{hasText:'Час з донькою'}).innerText()).replace(/\n/g,' | '));
await p.screenshot({path:D+'p7.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
