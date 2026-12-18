const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-act=wiz]');await p.waitForTimeout(600);console.log('opened at',await p.locator('#wzn').innerText(),await p.locator('.wzt').innerText(),'back?',await p.locator('#wzbody [data-d="-1"]').count());
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
for(let k=0;k<8;k++){const r=await p.locator('#spw').boundingBox();const x=r.x+r.width/2,y=r.y+r.height*.85;await T('touchStart',x,y);for(let i=1;i<=10;i++){await T('touchMove',x,y-i*(12+k*2));await p.waitForTimeout(12)}await T('touchEnd');await p.waitForTimeout(2000);
 if(k===0)console.log('after 2s still',await p.locator('#wzn').innerText(),'button',await p.locator('#wznl').innerText());await p.tap('#wznext');await p.waitForTimeout(500)}
console.log('final:',await p.locator('.wzt').innerText());await p.tap('[data-act=wzsave]');await p.waitForTimeout(400);
await p.tap('[data-act=wiz]');await p.waitForTimeout(600);console.log('reopen ->',await p.locator('.wzt').innerText());
console.log('errors',JSON.stringify(errs));await b.close()})();
