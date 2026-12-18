const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.screenshot({path:'__SHOTS__/x1.png'});
await p.click('[data-act=editprog] >> nth=0');await p.waitForTimeout(200);
await p.evaluate(()=>document.querySelector('#pane').scrollTop=99999);await p.screenshot({path:'__SHOTS__/x2.png'});
await p.fill('#sh_email','olena@example.com');await p.click('[data-act=spadd]');await p.waitForTimeout(200);
console.log('members',await p.$$eval('[data-act=spdel]',x=>x.map(e=>e.dataset.e)));
await p.click('[data-act=close]');
// share a standalone goal
await p.click('[data-t=goals]');await p.click('text=Зимовий гардероб');await p.click('[data-act=editgoal]');await p.waitForTimeout(200);
await p.fill('#sh_email','olena@example.com');await p.click('[data-act=spadd]');await p.waitForTimeout(200);
const sp=await p.evaluate(()=>{const S=JSON.parse(localStorage.getItem('tsili-v2-demo-9'));const g=S.goals.find(x=>x.name==='Зимовий гардероб');return {g:g.sp,tasks:S.tasks.filter(t=>t.goalId===g.id).map(t=>t.sp)}});console.log(JSON.stringify(sp));
await p.click('[data-act=spoff]');await p.click('[data-act=askok]');await p.waitForTimeout(200);
const sp2=await p.evaluate(()=>{const S=JSON.parse(localStorage.getItem('tsili-v2-demo-9'));const g=S.goals.find(x=>x.name==='Зимовий гардероб');return g.sp});console.log('after private',JSON.stringify(sp2));
await p.click('[data-t=goals]');await p.screenshot({path:'__SHOTS__/x3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
