const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [vw,vh,mob] of [[390,844,true],[1440,900,false]]){
const p=await b.newPage({viewport:{width:vw,height:vh},deviceScaleFactor:mob?2:1,hasTouch:mob,isMobile:mob});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const click=s=>mob?p.tap(s):p.click(s);
await click('[data-t=plan]');await p.waitForTimeout(200);await click('[data-act=pmode][data-m=month]');await p.waitForTimeout(300);
const txt=async s=>(await p.locator(s).innerText()).replace(/\n/g,' | ');
console.log(vw,'tray:',await txt('[data-drop=mtray]'));
console.log(vw,'dec:',await txt('[data-drop=month][data-m="2026-12"]'));
console.log(vw,'jan:',await txt('[data-drop=month][data-m="2027-01"]'));
await p.screenshot({path:`shots/pm_${vw}.png`});
// drag goal from tray to Feb 2027
const src=p.locator('[data-drop=mtray] [data-drag^="g:"]').first();await src.scrollIntoViewIfNeeded();const a=await src.boundingBox();
const dst=p.locator('[data-drop=month][data-m="2027-02"]');
if(mob){const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
 const x=a.x+a.width/2,y=a.y+a.height/2;await T('touchStart',x,y);await p.waitForTimeout(400);
 const d=await dst.boundingBox();for(let i=1;i<=15;i++){await T('touchMove',x+(d.x+d.width/2-x)*i/15,y+(d.y+30-y)*i/15);await p.waitForTimeout(20)}
 const d2=await dst.boundingBox();await T('touchMove',d2.x+d2.width/2,d2.y+20);await p.waitForTimeout(50);await T('touchEnd')}
else{await p.mouse.move(a.x+a.width/2,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x+20,a.y+20,{steps:3});const d=await dst.boundingBox();await p.mouse.move(d.x+d.width/2,d.y+20,{steps:10});await p.mouse.up()}
await p.waitForTimeout(300);
console.log(vw,'feb after drop:',await txt('[data-drop=month][data-m="2027-02"]'));
console.log(vw,'utoast:',await p.locator('#utoast').innerText().catch(()=>'-'));
// years
await click('[data-act=pmode][data-m=year]');await p.waitForTimeout(300);
console.log(vw,'y tray:',await txt('[data-drop=mtray]'));
console.log(vw,'2026:',await txt('[data-drop=year][data-y="2026"]'));
console.log(vw,'2027:',await txt('[data-drop=year][data-y="2027"]'));
await p.screenshot({path:`shots/py_${vw}.png`});
// drag program from tray (Енергія) to 2027
const ps=p.locator('[data-drop=mtray] [data-drag^="p:"]').first();await ps.scrollIntoViewIfNeeded();const pa=await ps.boundingBox();const yd=p.locator('[data-drop=year][data-y="2027"]');
if(!mob){await p.mouse.move(pa.x+pa.width/2,pa.y+pa.height/2);await p.mouse.down();await p.mouse.move(pa.x+20,pa.y+20,{steps:3});const d=await yd.boundingBox();await p.mouse.move(d.x+d.width/2,d.y+30,{steps:10});await p.mouse.up();await p.waitForTimeout(300);
 console.log(vw,'2027 after:',await txt('[data-drop=year][data-y="2027"]'))}
await p.close()}
console.log('errors',JSON.stringify(errs));await b.close()})();
