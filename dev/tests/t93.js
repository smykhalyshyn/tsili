const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=programs]');await p.click('[data-act=pview][data-k=s]');await p.waitForTimeout(200);
await p.click('[data-act=ssel]:has-text("Енергія і сон")');await p.click('[data-act=sselg]:has-text("Лягати спати")');await p.waitForTimeout(200);
await p.screenshot({path:'shots/sd1.png'});
const drag=async(src,dst,hold)=>{const a=await p.locator(src).boundingBox();await p.mouse.move(a.x+a.width/2,a.y+a.height/2);await p.mouse.down();await p.mouse.move(a.x+30,a.y+20,{steps:4});
 const d=await p.locator(dst).boundingBox();await p.mouse.move(d.x+d.width/2,d.y+d.height/2,{steps:10});if(hold)await p.waitForTimeout(hold);return d};
// task -> goal Гуляти
await drag('[data-sgrip][data-k=task][aria-label*="Почитати"]','[data-sdrop=goal]:has-text("Гуляти 30")');await p.screenshot({path:'shots/sd2.png'});await p.mouse.up();await p.waitForTimeout(300);
console.log('col3:',(await p.locator('section[aria-label="Задачі"]').innerText()).replace(/\n/g,' | '));
// task -> hover program Фінансова then drop on goal Оплата садочка
await p.click('[data-act=sselg]:has-text("Лягати спати")');await p.waitForTimeout(200);
await drag('[data-sgrip][data-k=task][aria-label*="Купити щільні"]','[data-shover]:has-text("Фінансова")',900);
const d=await p.locator('[data-sdrop=goal]:has-text("Оплата садочка")').boundingBox();await p.mouse.move(d.x+d.width/2,d.y+d.height/2,{steps:6});await p.mouse.up();await p.waitForTimeout(300);
console.log('after hover move col3:',(await p.locator('section[aria-label="Задачі"]').innerText()).replace(/\n/g,' | '));
// goal -> program Німецька
await drag('[data-sgrip][data-k=goal][aria-label*="Оплата садочка"]','[data-sdrop=prog]:has-text("Німецька")');await p.mouse.up();await p.waitForTimeout(300);
console.log('col2:',(await p.locator('section[aria-label="Цілі"]').innerText()).replace(/\n/g,' | '));
console.log('utoast:',await p.locator('#utoast').innerText());
await p.screenshot({path:'shots/sd3.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
