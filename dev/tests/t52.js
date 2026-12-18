const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const D='__SHOTS__/';const errs=[];
for(const scheme of ['dark','light']){
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true,colorScheme:scheme});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-act=wiz]');await p.waitForTimeout(500);await p.tap('[data-act=wzgo][data-d="1"]');await p.waitForTimeout(900);
await p.screenshot({path:D+'s1'+scheme+'.png'});
const r=await p.locator('#spw').boundingBox();const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x=r.x+r.width/2,y=r.y+r.height*.85;await T('touchStart',x,y);for(let i=1;i<=20;i++){await T('touchMove',x,y-i*11);await p.waitForTimeout(16)}
await p.screenshot({path:D+'s2'+scheme+'.png'});await T('touchEnd');await p.waitForTimeout(350);
console.log(scheme,'value',await p.locator('#spn').innerText(),await p.locator('#spl').innerText(),'step',await p.locator('#wzn').innerText());
console.log('right after',await p.locator('#wzn').innerText());await p.screenshot({path:D+'s3'+scheme+'.png'});await p.waitForTimeout(1500);console.log('after auto',await p.locator('#wzn').innerText());
// tap a level dot
await p.waitForTimeout(500);const dot=p.locator('#spw .spd[data-lv="9"] .hit');const db=await dot.boundingBox();await p.touchscreen.tap(db.x+db.width/2,db.y+db.height/2);await p.waitForTimeout(500);console.log('tap 9 ->',await p.locator('#spn').innerText());
await p.close()}
console.log('errors',JSON.stringify(errs));await b.close()})();
