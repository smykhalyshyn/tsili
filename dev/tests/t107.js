const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const vp of [{width:390,height:844,m:1},{width:1280,height:900}]){
const errs=[];const p=await b.newPage({viewport:{width:vp.width,height:vp.height},hasTouch:!!vp.m,isMobile:!!vp.m});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.click('[data-t=plan]');await p.waitForTimeout(300);
console.log(vp.width,'timed blocks:',await p.locator('.tblk').count(),(await p.locator('.tblk').allInnerTexts()).map(x=>x.replace(/\n/g,' ')));
await p.locator('.tblk').first().scrollIntoViewIfNeeded();await p.screenshot({path:`__SHOTS__/time_${vp.width}.png`});
// drag first tray chip to empty time 16:00 area — find hr for 16
const chip=p.locator('.ptray [data-drag]').first();const nm=await chip.locator('.pnm').innerText();
await chip.scrollIntoViewIfNeeded();const cb=await chip.boundingBox();
const hr=p.locator('.hr[data-m="960"]');
const sx=cb.x+cb.width*0.6,sy=cb.y+cb.height/2;
await p.mouse.move(sx,sy);await p.mouse.down();await p.mouse.move(sx+5,sy+5,{steps:3});
if(vp.m){await p.waitForTimeout(400)}
// move to 16:00 line (+ chip offset)
for(let i=0;i<30;i++){const hb=await hr.boundingBox();const tx=hb.x+hb.width*0.7, ty=hb.y+ (sy-cb.y)+ 2;await p.mouse.move(tx,ty,{steps:2});await p.waitForTimeout(20);const hb2=await hr.boundingBox();if(Math.abs(hb2.y-hb.y)<1)break}
console.log('marker:',await p.locator('.tmk').innerText().catch(()=>'none'));
await p.screenshot({path:`__SHOTS__/time_drag_${vp.width}.png`});
await p.mouse.up();await p.waitForTimeout(300);
console.log('dropped',nm.split('\n')[0],'->',(await p.locator('.tblk').allInnerTexts()).map(x=>x.replace(/\n/g,' ')));
console.log('toast:',await p.locator('#utoast').innerText().catch(()=>''));
// open form of timed
await p.locator('.tblk .pnm').first().click();await p.waitForTimeout(300);
console.log('form plan:',await p.locator('#t_slot').inputValue(),await p.locator('#t_at').inputValue(),await p.locator('#t_dur').inputValue());
await p.selectOption('#t_dur','90');await p.fill('#t_at','12:15');await p.locator('[data-form=task] button[type=submit], #pane .btn.pri').last().click();await p.waitForTimeout(300);
console.log('after form:',(await p.locator('.tblk').allInnerTexts()).map(x=>x.replace(/\n/g,' ')));
await p.screenshot({path:`__SHOTS__/time_after_${vp.width}.png`,fullPage:false});
console.log('errs',errs);await p.close()}
await b.close()})();
