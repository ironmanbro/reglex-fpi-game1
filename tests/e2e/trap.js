const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(2500);
console.log('bank keys:',await p.evaluate(()=>BANK.pending?BANK.pending.filter(c=>c.key!=null).length:CASES.filter(c=>c.key!=null).length),'of',await p.evaluate(()=>BANK.pending?BANK.pending.length:CASES.length));
await p.evaluate(()=>{S.len=25;});
await p.fill('#name','ZZ Reg');await p.click('.len[data-n="25"]');await p.fill('#name','ZZ Reg');await p.click('#go');await p.waitForTimeout(500);
const variants=['key','all','none','keyplusone','keyplustwo','wrongonly'];let vi=0;const res={};
for(let i=0;i<25&&vi<variants.length;i++){
  const info=await p.evaluate(()=>({key:CASES[S.cur].key,n:CASES[S.cur].facts.length,right:S.perm.indexOf(CASES[S.cur].ans)}));
  const v=variants[vi];
  if(info.key!=null){
    const others=[...Array(info.n).keys()].filter(x=>x!==info.key);
    let fl=[];if(v==='key')fl=[info.key];if(v==='all')fl=[...Array(info.n).keys()];if(v==='keyplusone')fl=[info.key,others[0]];if(v==='keyplustwo')fl=[info.key,others[0],others[1]].filter(x=>x!=null);if(v==='wrongonly')fl=[others[0]];
    for(const f of fl){await p.click(`.evidence dd[data-fi="${f}"]`);}
    await p.click('#opt'+info.right);await p.waitForTimeout(250);
    res[v]=await p.evaluate(()=>S.hist[S.hist.length-1].trap);vi++;
    if(v==='key'){console.log('debrief:',(await p.innerText('.debrief h3')).slice(0,120));}
  }else{await p.click('#opt'+info.right);await p.waitForTimeout(150);}
  await p.click('#next');await p.waitForTimeout(150);
}
console.log(JSON.stringify(res),'errs',JSON.stringify(errs));await b.close()})()
