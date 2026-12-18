const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=tasks]');await p.waitForTimeout(200);await p.screenshot({path:'__SHOTS__/aa1.png'});
await p.fill('#ib','Перевірити пошту');await p.press('#ib','Enter');await p.waitForTimeout(200);
// complete recurring inbox task
const row=await p.$('.task:has-text("Оплатити інтернет") .chk');await row.click();await p.waitForTimeout(300);
const next=await p.evaluate(()=>{const S=JSON.parse(localStorage.getItem('tsili-v2-demo-10'));return S.tasks.filter(t=>t.name==='Оплатити інтернет').map(t=>t.due+':'+t.done)});console.log('recurring',JSON.stringify(next));
// open task sheet and move inbox task to goal
await p.click('text=Записати доньку на плавання');await p.waitForTimeout(200);await p.selectOption('#t_goal',{label:'Підготувати кімнату доньки до зими'});await p.selectOption('#t_rep','weekly');await p.click('#t_days label:nth-child(2)');await p.click('form[data-form=task] button[type=submit]');await p.waitForTimeout(200);
const mv=await p.evaluate(()=>{const S=JSON.parse(localStorage.getItem('tsili-v2-demo-10'));const t=S.tasks.find(t=>t.name==='Записати доньку на плавання');return {goal:!!t.goalId,rep:t.rep,due:t.due}});console.log(JSON.stringify(mv));
await p.click('[data-act=tg][data-k=goal]');await p.waitForTimeout(200);await p.screenshot({path:'__SHOTS__/aa2.png'});
await p.click('[data-t=today]');await p.waitForTimeout(200);await p.screenshot({path:'__SHOTS__/aa3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
