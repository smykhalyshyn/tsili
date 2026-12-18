const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://__APP__');await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForTimeout(500);
await p.click('.rslide [data-act=wiz]');await p.waitForTimeout(400);await p.focus('#spw');for(let k=0;k<12;k++){await p.keyboard.press('ArrowUp');await p.waitForTimeout(90)}await p.waitForTimeout(300);
console.log(await p.getAttribute('#spw','aria-valuenow'));await b.close()})();
