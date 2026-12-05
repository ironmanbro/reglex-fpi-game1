const {chromium}=require('playwright');
const BASE=process.env.BASE||''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));const out=[],errs=[];
const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1;};
async function mk(b,l){const ctx=await b.newContext({viewport:{width:1100,height:900},reducedMotion:'reduce'});const p=await ctx.newPage();p.on('pageerror',e=>errs.push(l+': '+e.message));return p;}
async function waitFor(p,fn,t=15000,arg){const s=Date.now();while(Date.now()-s<t){if(await p.evaluate(fn,arg).catch(()=>false))return true;await sleep(250);}return false;}
(async()=>{const b=await chromium.launch();
// ---------- A. answer positions
const p=await mk(b,'solo');await p.route('**/rest/v1/rpc/save_round',r=>r.fulfill({status:200,body:'null'}));
await p.goto(BASE);await sleep(2000);
const res=await p.evaluate(()=>{
  applyBank();const bad=[],all=[];let perms=0,permBad=0,lenWin=0,files=0;
  const chk=s=>{for(let i=2;i<s.length;i++){if(s[i]===s[i-1]&&s[i]===s[i-2])return '3 same';if(s[i]!==s[i-1]&&s[i]-s[i-1]===s[i-1]-s[i-2])return 'staircase';if(i>=3&&s[i]===s[i-2]&&s[i-1]===s[i-3]&&s[i]!==s[i-1])return 'ABAB';}return '';};
  // solo rounds via the real begin()/draw()/pick()/next() path
  for(let r=0;r<120;r++){
    S.screen="intro";S.mode=["classic","blitz"][r%2];S.len=[10,15,20,25][r%4];render();
    $("name").value="Sim";$("go").click();
    const seq=[];
    for(let i=0;i<S.len;i++){const k=S.perm.indexOf(CASES[S.cur].ans);seq.push(k);
      if(S.perm.slice().sort().join("")!=="0123")permBad++;perms++;pick(0);next();}
    all.push(seq);const e=chk(seq);if(e)bad.push(r+":"+e+":"+seq.join(""));
  }
  // daily plan and room plans over many seeds, with and without chapter filters
  let planBad=0,plans=0;const filt=[null,c=>c.ch==="GS"||c.ch==="FEE"||c.ch==="SW"];
  for(const f of filt)for(const n of [5,10,15,20])for(let sd=0;sd<150;sd++){
    const pl=planFor("seed"+sd+"-"+n,roomRanks(n),f);const seq=pl.list.map((k,i)=>pl.perms[i].indexOf(CASES[k].ans));plans++;
    if(chk(seq)||pl.perms.some(q=>q.slice().sort().join("")!=="0123"))planBad++;
    if(f&&pl.list.some(k=>!f(CASES[k])))planBad++;
  }
  const d1=JSON.stringify(dailyPlan()),d2=JSON.stringify(dailyPlan());
  const cnt=[0,0,0,0];all.flat().forEach(x=>cnt[x]++);const tot=cnt.reduce((a,b)=>a+b);
  return {soloRounds:all.length,soloBad:bad.slice(0,5),permBad,plans,planBad,dailyStable:d1===d2,share:cnt.map(c=>(100*c/tot).toFixed(1)+"%").join(" ")};
});
out.push('solo rounds simulated: '+res.soloRounds+', plans (daily/room, all sizes, chapter filter) simulated: '+res.plans);
ok(res.soloBad.length===0,'solo: no 3-in-a-row, ABAB or staircase in any of 120 rounds '+JSON.stringify(res.soloBad));
ok(res.permBad===0,'solo: every option order is a valid permutation');
ok(res.planBad===0,'rooms/daily: patterns, permutations and chapter filter all clean');
ok(res.dailyStable,'daily plan repeatable for the same date');
out.push('displayed correct-position share across solo rounds (A B C D): '+res.share);
// ---------- B. chapter picker in a room
const host=await mk(b,'host'),pl=await mk(b,'pl');
await host.goto(BASE);await sleep(1800);await host.click('#hostRoom');await host.waitForSelector('#rcreate');
ok(await host.locator('.mode[data-ch]').count()===8,'8 chapter chips shown');
ok(/500 files in your selection/.test(await host.innerText('#rav')),'all chapters selected by default: 500 files');
await host.click('#rall');await host.waitForTimeout(200);ok(/0 files in your selection/.test(await host.innerText('#rav')),'clear all gives 0 files');
await host.fill('#rname','ZZ Host');await host.click('#rcreate');await sleep(500);
ok(/not enough|at least one/i.test(await host.innerText('#rmsg')),'empty selection blocked with a plain message');
await host.click('.mode[data-ch="GS"]');await host.click('.len[data-n="20"]');await sleep(200);
ok(/15 files in your selection\. Not enough for 20/.test(await host.innerText('#rav')),'GS only (15) cannot fill 20 files: warning shown');
await host.click('#rcreate');await sleep(500);ok(/Not enough files/i.test(await host.innerText('#rmsg')),'create blocked when selection too small');
await host.click('.mode[data-ch="FEE"]');await host.click('.mode[data-ch="SW"]');await host.click('.len[data-n="5"]');await sleep(200);
ok(/52 files in your selection\./.test(await host.innerText('#rav')),'GS + FEE + SW = 52 files');
await host.fill('#rname','ZZ Host');await host.click('.mode[data-v="host"]');
await host.click('#rcreate');await host.waitForSelector('#rcode',{timeout:10000});
const code=(await host.innerText('#rcode')).trim();
ok(/chapters .*GS/i.test(await host.innerText('.lobby .eyebrow')),'lobby shows chosen chapters');
await pl.goto(BASE+'?room='+code);await sleep(1500);await pl.fill('#jname','ZZ P');await pl.click('#jgo');await pl.waitForSelector('.lobby',{timeout:8000});
await waitFor(host,()=>document.querySelectorAll('#rpend button[data-a="1"]').length===1);await host.click('#rpend button[data-a="1"]');await sleep(1200);
await host.click('#rstart');
ok(await waitFor(host,()=>S.screen==='play'&&S.room.plan,10000),'host in play');ok(await waitFor(pl,()=>S.screen==='play'&&S.room.plan,10000),'player in play');
const chs=await host.evaluate(()=>S.room.plan.list.map(k=>CASES[k].ch));const chp=await pl.evaluate(()=>S.room.plan.list.map(k=>CASES[k].ch));
ok(chs.every(c=>["GS","FEE","SW"].includes(c)),'all 5 files from chosen chapters: '+chs.join(','));
ok(JSON.stringify(chs)===JSON.stringify(chp),'player gets the same chapter files');
const ph=await host.evaluate(()=>S.room.plan.perms.map((q,i)=>q.indexOf(CASES[S.room.plan.list[i]].ans)).join(''));
const pp=await pl.evaluate(()=>S.room.plan.perms.map((q,i)=>q.indexOf(CASES[S.room.plan.list[i]].ans)).join(''));
ok(ph===pp,'same answer positions for host and player: '+ph);
console.log(out.join('\n'));console.log('ERRORS',JSON.stringify(errs));await b.close();})();
