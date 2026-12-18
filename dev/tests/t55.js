const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true,colorScheme:'dark'});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.tap('[data-act=wiz]');await p.waitForTimeout(600);await p.screenshot({path:'__SHOTS__/x1.png'});
for(let k=0;k<8;k++){await p.locator('#spw').focus();await p.keyboard.press(String(4+k%5));await p.waitForTimeout(450);await p.tap('#wznext');await p.waitForTimeout(350)}
await p.waitForTimeout(1200);await p.screenshot({path:'__SHOTS__/x2.png'});await b.close()})();
