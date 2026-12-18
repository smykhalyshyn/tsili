const {webkit,chromium}=require('playwright');
(async()=>{let b;try{b=await webkit.launch()}catch(e){b=await chromium.launch();console.log('webkit unavailable, chromium')}
const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://__APP__');await p.waitForTimeout(500);
await p.click('text=Розібрати шафу в коридорі >> nth=0').catch(async()=>{await p.click('[data-act=ndtog]');await p.click('text=Розібрати шафу в коридорі')});await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const d=document.querySelector('#t_due').getBoundingClientRect(),l=document.querySelector('#t_list').getBoundingClientRect();return {d:[d.left,d.right],l:[l.left,l.right],w:innerWidth}});console.log(JSON.stringify(r));await b.close()})();
