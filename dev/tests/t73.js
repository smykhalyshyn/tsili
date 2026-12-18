const {chromium,webkit}=require('playwright');
(async()=>{for(const eng of [chromium]){const b=await eng.launch();
for(const mode of ['preview','toggle']){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:eng===chromium});
await p.goto('file://__APP__'+(mode==='toggle'?'?egg=1':''));await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
if(mode==='preview'){await p.click('[data-t=programs]');await p.waitForTimeout(200);await p.click('[data-act=settings]');await p.waitForTimeout(300);await p.click('[data-act=admin]');await p.waitForTimeout(300);await p.click('[data-act=eggprev]')}
else await p.locator('.task:not(.done) [data-act=toggle]').first().click();
const t0=Date.now();const log=[];for(let i=0;i<14;i++){await p.waitForTimeout(200);log.push(await p.evaluate(()=>{const l=document.querySelector('#egg .ehl');if(!l)return 'none';const cs=getComputedStyle(l);return Math.round(parseFloat(cs.strokeDashoffset))+'/'+Math.round(parseFloat(cs.strokeDasharray))+' f'+getComputedStyle(document.querySelector('#egg .ehf')).opacity+' o'+getComputedStyle(document.getElementById('egg')).opacity}))}
console.log(eng.name(),mode,log.join(' | '));await p.close()}await b.close()}})();
