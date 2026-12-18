const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const D=await p.evaluate(()=>{const k=Object.keys(localStorage).find(k=>/^tsili-v2-demo-\d+$/.test(k));const R=JSON.parse(localStorage.getItem(k));return R['demo-fin']||R});
const live=a=>(a||[]).filter(x=>!x.del);for(const pr of live(D.programs))console.log('P',pr.name,pr.start,pr.end);for(const g of live(D.goals))console.log('G',g.name,g.due||'-',(live(D.programs).find(x=>x.id===g.programId)||{}).name||'');
await b.close()})();
