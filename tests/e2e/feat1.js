const {chromium}=require('playwright');const BASE=process.env.BASE||''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const out=[],ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:900,height:1000}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/400|favicon/.test(m.text()))errs.push(m.text())});
await p.goto(BASE);await p.waitForTimeout(2200);
ok(await p.locator('.prog').count()===0,'no progress panel on first visit');
ok(await p.locator('[data-m=review]').isDisabled(),'review mode disabled with nothing missed');
await p.fill('#name','ZZ Feat');await p.click('#go');await p.waitForTimeout(500);
// play 4 files: wrong, right, wrong, right
const plan=[0,1,0,1];const missed=[];
for(const w of plan){const x=await p.evaluate(()=>({ref:CASES[S.cur].ref,right:S.perm.indexOf(CASES[S.cur].ans),wrong:[0,1,2,3].find(j=>j!==S.perm.indexOf(CASES[S.cur].ans))}));
  if(w===0)missed.push(x.ref);await p.click('#opt'+(w?x.right:x.wrong));await p.waitForTimeout(200);
  if(missed.length===1&&w===0&&missed[0]===x.ref){ // test report form on first debrief
    await p.click('[data-rep]');ok(await p.locator('#repbox:not([hidden])').count()===1,'report form opens');
    await p.selectOption('#repreason','unclear');await p.fill('#repnote','ZZ test note');await p.click('#repsend');await p.waitForSelector('#repbox[hidden]',{state:'attached',timeout:6000}).catch(()=>{});
    ok(await p.locator('#repbox[hidden]').count()===1,'report form closes after sending');}
  await p.click('#next');await p.waitForTimeout(200);if(await p.evaluate(()=>S.screen!=='play'))break;}
await p.evaluate(()=>finish());await p.waitForTimeout(300);
const mem=await p.evaluate(()=>JSON.parse(localStorage.getItem('cdl-mem')));
ok(Object.keys(mem.cm||{}).length>=2,'per-file memory saved: '+Object.keys(mem.cm||{}).length+' files');ok(Object.keys(mem.cs||{}).length>=1,'chapter stats saved');
await p.goto(BASE);await p.waitForTimeout(2000);
ok(await p.locator('.prog').count()===1,'progress panel shows after a round');out.push('progress: '+(await p.innerText('.prog')).replace(/\n+/g,' | ').slice(0,200));
const pool=await p.evaluate(()=>reviewPool().length);ok(pool>=1,'review pool has '+pool+' file(s)');
ok(!(await p.locator('[data-m=review]').isDisabled()),'review mode enabled');out.push('review label: '+(await p.innerText('[data-m=review]')).replace(/\n/g,' '));
await p.click('[data-m=review]');await p.fill('#name','ZZ Feat');await p.click('#go');await p.waitForTimeout(500);
const first=await p.evaluate(()=>CASES[S.cur].ref);ok(missed.includes(first),'review round serves a missed file ('+first+')');ok(await p.evaluate(()=>S.len)===Math.min(10,pool),'round length capped at pool size: '+await p.evaluate(()=>S.len));
// answer it right three times via direct memory to test graduation
await p.evaluate(()=>{const m=memGet();for(const k of Object.keys(m.cm))m.cm[k].r=3;memSet(m);});
ok(await p.evaluate(()=>reviewPool().length)===0,'three right in a row removes a file from the pool');
console.log(out.join('\n'),'\nerrs',JSON.stringify(errs));await b.close()})()
