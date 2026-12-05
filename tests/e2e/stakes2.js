const {chromium}=require('playwright');
const out=[],ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
(async()=>{const b=await chromium.launch();
async function fresh(init){const ctx=await b.newContext({viewport:{width:900,height:1000}});const p=await ctx.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
 await p.addInitScript(init||(()=>{}));await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(2200);return p;}
const info=p=>p.evaluate(()=>({d:CASES[S.cur].d,right:S.perm.indexOf(CASES[S.cur].ans),wrong:[0,1,2,3].find(j=>j!==S.perm.indexOf(CASES[S.cur].ans)),score:S.score}));
const go=async(p,mode)=>{await p.fill('#name','ZZ Stk');if(mode)await p.click(`[data-m=${mode}]`);await p.click('.len[data-n="10"]').catch(()=>{});await p.fill('#name','ZZ Stk');await p.click('#go');await p.waitForTimeout(500);};
let p=await fresh(()=>localStorage.setItem('cdl-strikes','1'));
await go(p);ok(await p.locator('.strikes').count()===1,'strike pips shown');
for(let i=0;i<3;i++){const x=await info(p);await p.click('#opt'+x.wrong);await p.waitForTimeout(250);
  const n=await p.locator('.notice').innerText();if(i===0)ok(/strike 1 of 3/i.test(n),'notice after 1st: '+n.replace(/\n/g,' '));
  if(i===2)ok(/suspended/i.test(n),'3rd strike: '+n.replace(/\n/g,' '));
  const label=await p.innerText('#next');if(i<2){ok(/next file/i.test(label),'next file after strike '+(i+1));await p.click('#next');await p.waitForTimeout(250);}else ok(/report/i.test(label),'3rd strike offers report');}
await p.click('#next');await p.waitForTimeout(400);
ok(/licence suspended/i.test(await p.innerText('.report')),'end screen says licence suspended');ok(await p.evaluate(()=>S.hist.length===3),'round ended after 3 files');out.push('strike errs '+JSON.stringify(p.errs));
p=await fresh();await go(p);let seen=0,lossTested=false;
for(let i=0;i<10&&!lossTested;i++){const x=await info(p);
  if(x.d===3){ok(await p.locator('#oath').count()===1,'oath button on Inspector file');
    await p.click('#oath');
    if(seen===0){await p.click('#opt'+x.right);await p.waitForTimeout(250);const h=await p.evaluate(()=>S.hist.at(-1));ok(h.oath&&h.pts>=600,'oath right doubles: +'+h.pts);ok(await p.evaluate(()=>S.score>=600),'score includes doubled points');seen=1;}
    else{const before=x.score;await p.click('#opt'+x.wrong);await p.waitForTimeout(250);const h=await p.evaluate(()=>({l:S.hist.at(-1).oathLoss,s:S.score}));ok(h.l===Math.min(before,300)&&h.s===before-h.l&&h.s>=0,'oath wrong: lost '+h.l+', score '+before+'→'+h.s);lossTested=true;}
  }else{ok(await p.locator('#oath').count()===0,'no oath on non-Inspector (d='+x.d+')');await p.click('#opt'+x.right);await p.waitForTimeout(200);}
  if(!lossTested){await p.click('#next');await p.waitForTimeout(250);}
  if(await p.evaluate(()=>S.screen!=='play'))break;}
out.push('oath tested: right='+seen+' loss='+lossTested+' errs '+JSON.stringify(p.errs));
console.log(out.join('\n'));await b.close()})()
