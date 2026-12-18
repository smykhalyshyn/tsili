const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const vp of [{width:390,height:844},{width:1280,height:800}]){
const p=await b.newPage({viewport:vp});p.on('pageerror',e=>errs.push(e.stack));
await p.goto('file://__APP__?egg=lotus');
for(const t of [1200,2200,3400,5200]){await p.waitForTimeout(t-(t>1200?[1200,2200,3400][[2200,3400,5200].indexOf(t)]:0));await p.screenshot({path:`__SHOTS__/lotus_${vp.width}_${t}.png`})}
await p.click('[data-lotus-close]');await p.waitForTimeout(800);console.log(vp.width,'closed:',await p.locator('#lotus').count());await p.close()}
console.log('errs',errs);await b.close()})();
