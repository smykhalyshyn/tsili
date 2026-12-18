const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(600);
await p.click('[data-t=plan]');await p.waitForTimeout(300);
await p.locator('.ptray .pnm').first().click();await p.waitForTimeout(300);await p.selectOption('#t_slot','@');await p.waitForTimeout(300);
const nm=await p.locator('#t_name').inputValue();
console.log(nm,'due:',await p.locator('#t_due').inputValue(),'slot:',await p.locator('#t_slot').inputValue(),'default:',JSON.stringify(await p.locator('#t_due').evaluate(e=>e.defaultValue)));
// emulate iOS reset: value=defaultValue + change
await p.locator('#t_due').evaluate(e=>{e.value=e.defaultValue;e.dispatchEvent(new Event('change',{bubbles:true}))});
console.log('after reset due:',JSON.stringify(await p.locator('#t_due').inputValue()),'slot:',JSON.stringify(await p.locator('#t_slot').inputValue()));
await p.screenshot({path:'__SHOTS__/dclr.png'});
await p.locator('[data-form=task] button[type=submit]').first().click();await p.waitForTimeout(300);
const t=await p.evaluate(n=>{const k=Object.keys(localStorage).find(k=>/^tsili-v2-demo/.test(k));const R=JSON.parse(localStorage[k]);const D=R['demo-fin']||R;return (D.tasks||[]).find(x=>x.name===n)},nm);
console.log('saved due:',JSON.stringify(t.due),'plan:',JSON.stringify(t.plan));
// × button on another
await p.click('[data-t=tasks]');await p.waitForTimeout(300);
console.log('errs',errs);await b.close()})();
