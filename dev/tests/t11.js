const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://__APP__');await p.waitForTimeout(600);
await p.click('.rslide >> nth=0 >> [data-act=rch]');await p.waitForTimeout(200);await (await p.$('.rslide')).screenshot({path:'__SHOTS__/k0.png'});
await p.click('[data-t=goals]');await p.click('text=Подовжити виплати до червня 2027');await p.waitForTimeout(200);
const cc=await p.$$('.card');await cc[cc.length-1].screenshot({path:'__SHOTS__/k1.png'});
await p.click('[data-t=programs]');await p.waitForTimeout(200);const sec=await p.$$('section');await sec[1].screenshot({path:'__SHOTS__/k2.png'});
console.log('errors',JSON.stringify(errs));await b.close()})();
