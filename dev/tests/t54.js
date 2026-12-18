const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-act=wiz]');await p.waitForTimeout(600);
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const seen=new Set();const r=await p.locator('#spw').boundingBox();const x=r.x+r.width/2,y=r.y+r.height*.85;await T('touchStart',x,y);
for(let i=1;i<=60;i++){await T('touchMove',x,y-i*3);await p.waitForTimeout(8);seen.add(await p.locator('#spn').innerText())}
await T('touchEnd');await p.waitForTimeout(400);console.log('seen',[...seen].join(' '),'final',await p.locator('#spn').innerText());
await p.screenshot({path:'__SHOTS__/h1.png'});
await p.locator('#spw').focus();await p.keyboard.press('ArrowUp');await p.waitForTimeout(500);console.log('arrow up',await p.locator('#spn').innerText());
for(let k=0;k<8;k++){await p.tap('#wznext');await p.waitForTimeout(300);if(k<7){await p.locator('#spw').focus();await p.keyboard.press('5');await p.waitForTimeout(450)}}
console.log('summary',(await p.locator('.wzl').innerText()).replace(/\n/g,' '));await p.tap('[data-act=wzsave]');await p.waitForTimeout(400);
console.log('slide',(await p.locator('.rslide').first().innerText()).replace(/\n/g,' '));
console.log('errors',JSON.stringify(errs));await b.close()})();
