const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://__APP__');await p.waitForTimeout(500);
await p.click('[data-t=goals]');await p.click('text=Подовжити виплати до червня 2027');await p.waitForTimeout(200);
const r=await p.evaluate(()=>{const svgs=[...document.querySelectorAll('svg.chart')];const s=svgs[svgs.length-1];return {vb:s.getAttribute('viewBox'),rects:[...s.querySelectorAll('rect')].map(x=>x.getAttribute('x')+'/'+x.getAttribute('fill')),texts:[...s.querySelectorAll('text')].map(t=>t.getAttribute('x')+':'+t.textContent)}});
console.log(JSON.stringify(r,null,0));await b.close()})();
