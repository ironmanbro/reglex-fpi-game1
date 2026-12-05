const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({...devices['iPhone 13']});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(2000);
await p.fill('#name','ZZ Reg');await p.click('#go');await p.waitForTimeout(500);
await p.evaluate(()=>openBook());await p.waitForTimeout(300);
console.log('chips',await p.evaluate(()=>[...document.querySelectorAll('#dsrc button')].map(b=>b.textContent)));
await p.click('#dsrc button[data-s="swagat"]');console.log('swagat only, no query:',await p.evaluate(()=>document.querySelectorAll('#dres article').length));
await p.fill('#dq','fee');await p.click('#dsrc button[data-s="all"]');
const all=await p.evaluate(()=>document.querySelectorAll('#dres article').length);
await p.click('#dsrc button[data-s="regs"]');
console.log('fee all/regs:',all,await p.evaluate(()=>[...document.querySelectorAll('#dres article small')].every(s=>/^fpi regs/i.test(s.textContent))));
await p.screenshot({path:'/tmp/rx_drawer.png'});
console.log('overflow',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),'errs',JSON.stringify(errs));await b.close()})()
