const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
const k=await p.evaluate(()=>Object.keys(localStorage));console.log(k);const raw=await p.evaluate(k=>localStorage.getItem(k.find(x=>x.endsWith('demo-15'))),k);let D=JSON.parse(raw);if(D.data)D=D.data;if(D['demo-fin'])D=D['demo-fin'];console.log(Object.keys(D));
const live=a=>(a||[]).filter(x=>!x.del);
for(const pr of live(D.programs)){console.log('P',pr.name);for(const g of live(D.goals).filter(g=>g.programId===pr.id)){console.log('  G',g.name,'|',live(D.tasks).filter(t=>t.goalId===g.id&&!t.done).map(t=>t.name).slice(0,5).join('; '))}}
console.log('NOPROG');for(const g of live(D.goals).filter(g=>!g.programId))console.log('  G',g.name,'|',live(D.tasks).filter(t=>t.goalId===g.id&&!t.done).map(t=>t.name).slice(0,5).join('; '));
console.log('INBOX',live(D.tasks).filter(t=>!t.goalId&&!t.done).map(t=>t.name).join('; '));
await b.close()})();
