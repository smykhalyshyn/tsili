const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-t=plan]');await p.waitForTimeout(300);await p.tap('.wk .dy >> nth=4');await p.waitForTimeout(300);
const btn=p.locator('#view [data-act=pday]',{hasText:'Сьогодні'});console.log(await btn.evaluate(e=>{const cs=getComputedStyle(e);return [e.className,cs.position,cs.top,cs.left,cs.zIndex,JSON.stringify(e.getBoundingClientRect())].join(' ')}));

await btn.tap();await p.waitForTimeout(300);console.log('after tap:',await p.locator('#view .sub').first().innerText());await p.tap('.wk .dy >> nth=4');await p.waitForTimeout(300);await p.screenshot({path:'__SHOTS__/p9.png'});await b.close()})();
