const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const src=fs.readFileSync('__APP__','utf8');let cur='A';const urls=[];
await p.route('https://smykhalyshyn.github.io/**',r=>{urls.push(r.request().url());r.fulfill({contentType:'text/html',body:src.replace("const BUILD='__BUILD__'","const BUILD='"+cur+"'")})});
await p.route('https://cdn.jsdelivr.net/**',r=>r.abort());
await p.goto('https://smykhalyshyn.github.io/tsili/');await p.waitForTimeout(5000);console.log('loaded A, url',p.url());
cur='B';await p.evaluate(()=>window.dispatchEvent(new Event('pageshow')));await p.waitForTimeout(2500);
console.log('after B url',p.url(),'build now',await p.evaluate(()=>document.documentElement.outerHTML.match(/const BUILD='([^']+)'/)[1]));
console.log(urls.map(u=>u.replace('https://smykhalyshyn.github.io','')).join(' '));await b.close()})();
