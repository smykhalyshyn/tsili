const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('[data-t=plan]');await p.waitForTimeout(200);
await p.click('.hb[data-t="08:00"]');await p.waitForTimeout(200);await p.fill('#sl_name','Практика англійської');await p.fill('#sl_start','06:30');await p.fill('#sl_end','08:00');await p.selectOption('#sl_rep','daily');await p.click('form[data-form=slot] button[type=submit]');await p.waitForTimeout(400);
await p.locator('.slot',{hasText:'Практика'}).scrollIntoViewIfNeeded();console.log(await p.evaluate(()=>[...document.querySelectorAll('.slot')].slice(0,2).map(s=>s.getAttribute('aria-label')+' h='+s.clientHeight+' content='+s.scrollHeight+' body '+(s.querySelector('.slb')?s.querySelector('.slb').clientHeight+'/'+s.querySelector('.slb').scrollHeight:'')).join(' ; ')));console.log('errors',JSON.stringify(errs));await b.close()})();
