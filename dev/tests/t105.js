const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-t=programs]');await p.tap('[data-act=pview][data-k=s]');await p.tap('section[aria-label="Енергія і сон"] [data-act=stog]');await p.waitForTimeout(150);await p.tap('[data-act=stog][aria-label*="Лягати"]');await p.waitForTimeout(200);
const box=p.locator('.st-card .tsort').first();const ids=()=>box.locator('[data-drag]').evaluateAll(a=>a.map(x=>x.dataset.drag));const before=await ids();
const r=box.locator('[data-drag]');const a=await r.nth(before.length-1).boundingBox(),c=await r.nth(0).boundingBox();
const cdp=await p.context().newCDPSession(p);const T=(type,x,y)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y}]});
const x=a.x+a.width*.5,y=a.y+a.height/2;await T('touchStart',x,y);await p.waitForTimeout(400);for(let i=1;i<=10;i++){await T('touchMove',x,y+(c.y+3-y)*i/10);await p.waitForTimeout(20)}await T('touchEnd');await p.waitForTimeout(300);
const after=await ids();console.log('tree reorder:',after[0]===before[before.length-1]?'OK':'FAIL');
// tap on name still opens sheet
await p.tap('.st-card .tsort [data-act=sopen] >> nth=0');await p.waitForTimeout(300);console.log('sheet:',await p.locator('#sheet.on').count());
console.log('errors',JSON.stringify(errs));await b.close()})();
