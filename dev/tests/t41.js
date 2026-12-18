const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-t=plan]');await p.waitForTimeout(400);
const c=await p.locator('.ptray [data-drag]').nth(1).boundingBox();const s2=await p.locator('.slot',{hasText:'Ранковий ритуал'}).boundingBox();
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x0=c.x+80,y0=c.y+15;await T('touchStart',x0,y0);await p.waitForTimeout(450);
const tx=s2.x+60,ty=s2.y+s2.height-10;for(let i=1;i<=10;i++){await T('touchMove',x0+(tx-x0)*i/10,y0+(ty-y0)*i/10);await p.waitForTimeout(16)}
await T('touchEnd');await p.waitForTimeout(400);
console.log('touch ->',(await p.locator('.slot',{hasText:'Ранковий ритуал'}).innerText()).replace(/\n/g,' | '));
// quick swipe should scroll, not drag
await T('touchStart',x0,y0+200);for(let i=1;i<=6;i++){await T('touchMove',x0,y0+200-i*30);await p.waitForTimeout(16)}await T('touchEnd');await p.waitForTimeout(300);
console.log('scrollTop after swipe',await p.evaluate(()=>document.querySelector('#view').scrollTop),'dragging?',await p.evaluate(()=>document.body.classList.contains('dnd')));
// short tap opens task sheet
await p.evaluate(()=>document.querySelector('#view').scrollTop=0);await p.waitForTimeout(100);const c3=await p.locator('.ptray [data-drag] .pnm').first().boundingBox();console.log('c3',c3.y);await p.touchscreen.tap(c3.x+40,c3.y+10);await p.waitForTimeout(300);console.log('sheet',await p.locator('#sheet.on h2').innerText().catch(()=>'none'));
await p.screenshot({path:'__SHOTS__/p8.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
