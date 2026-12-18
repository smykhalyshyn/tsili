const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
console.log((await p.locator('#view article[aria-label="Вхідні"]').innerText()).replace(/\n/g,' | '));
const arts=p.locator('#view article');console.log('articles',await arts.count());for(let i=0;i<3;i++)console.log(i,(await arts.nth(i).getAttribute('aria-label')));
await b.close()})();
