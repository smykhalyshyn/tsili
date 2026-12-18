const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const labs=await p.locator('#view article').evaluateAll(a=>a.map(x=>x.getAttribute('aria-label')));console.log(labs.join(' / '));
const h=await p.locator('#view').evaluate(v=>[...v.children].map(c=>c.tagName+(c.getAttribute('aria-label')?':'+c.getAttribute('aria-label'):'')+(c.dataset.act?':'+c.dataset.act:'')).join(' > '));console.log(h);
console.log('errors',JSON.stringify(errs));await b.close()})();
