const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(1800);
await p.click('[data-m=blitz]');console.log('60 default:',await p.innerText('[data-m=blitz]'));
await p.click('.len[data-bt="45000"]');console.log('after 45:',(await p.innerText('[data-m=blitz]')).replace(/\n/g,' '),'len still',await p.evaluate(()=>S.len));
await p.fill('#name','ZZ Reg');await p.click('#go');await p.waitForTimeout(1500);
console.log('timer shows',await p.innerText('#tsec'),'deadline-left',await p.evaluate(()=>Math.round((S.deadline-Date.now())/1000)));
await p.evaluate(()=>{});await p.click('#opt0');await p.waitForTimeout(300);
console.log('score',await p.innerText('#score'));
await p.click('#next');await p.click('#snd').catch(()=>{});
console.log('errs',JSON.stringify(errs));await b.close()})()
