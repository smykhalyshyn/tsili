const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const box=p.locator('article .tsort:has([data-drag] ~ [data-drag])').first();await box.scrollIntoViewIfNeeded();const nm=async()=>(await box.locator('.tx').allInnerTexts()).join(' / ');console.log('before:',await nm());
const rows=box.locator('[data-drag]');const n=await rows.count();const a=await rows.nth(n-1).boundingBox(),c=await rows.nth(0).boundingBox();
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x=a.x+a.width/2,y=a.y+a.height/2;await T('touchStart',x,y);await p.waitForTimeout(400);for(let i=1;i<=10;i++){await T('touchMove',x,y+(c.y+4-y)*i/10);await p.waitForTimeout(20)}await T('touchEnd');await p.waitForTimeout(300);
console.log('after:',await nm());
// quick swipe should scroll, not drag
console.log('errors',JSON.stringify(errs));await b.close()})();
