/* Spaced review, weak-chapter practice, day streak, stream merge, host export CSVs. No database writes. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1000,height:900}});await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
const ok=(n,v)=>console.log((v?'PASS ':'FAIL ')+n);const DAY=864e5;
await p.goto(BASE+'/');await p.waitForSelector('#go');
const refs=await p.evaluate(()=>CASES.slice(0,6).map(c=>c.ref));
const dayKey=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const y=new Date(Date.now()-DAY);
await p.evaluate(([r,yk])=>{const now=Date.now();localStorage.setItem('cdl-mem',JSON.stringify({miss:{},won:{},seen:{},
  cm:{[r[0]]:{w:1,r:0,d:now-1000},[r[1]]:{w:2,r:1,d:now-5},[r[2]]:{w:1,r:0,d:now+3*864e5},[r[3]]:{w:1,r:3}},
  cs:{II:{a:6,c:2},IV:{a:5,c:5}},st:{last:yk,n:4,best:9}}));localStorage.setItem('cdl-name','ZZ eng');},[refs,dayKey(y)]);
await p.reload();await p.waitForSelector('#go');
ok('due banner counts 2 due files',/2 files due for review today/.test(await p.textContent('.due')));
ok('mode button: 2 due, 3 waiting',/2 due today · 3 waiting in all/.test(await p.textContent('[data-m=review]')));
ok('cleared file (3 right in a row) is out of the pool',await p.evaluate(r=>!reviewPoolRefs().includes(r[3]),refs).catch(async()=>await p.evaluate(r=>!reviewPool().map(k=>CASES[k].ref).includes(r[3]),refs)));
ok('day streak shows 4 and asks to play today',/Day streak\s*4\b/.test(await p.textContent('.career'))&&/play today to keep it/.test(await p.textContent('.career'))&&/best 9/.test(await p.textContent('.career')));
// Review now deals due files first
await p.click('#dueGo');await p.waitForTimeout(400);
const first=await p.evaluate(()=>CASES[S.cur].ref);ok('review round starts on a due file',first===refs[0]||first===refs[1]);
// answer wrong on it -> due in ~1 day, answer right on another -> r increments
const res=await p.evaluate(()=>{const c=CASES[S.cur];const ref=c.ref,wrong=[0,1,2,3].find(k=>k!==c.ans);const j=S.perm.indexOf(wrong);pick(j);const x=memGet().cm[ref];return {ref,w:x.w,r:x.r,dd:x.d-Date.now()};});
ok('wrong answer: due about 1 day away',res.r===0&&Math.abs(res.dd-DAY)<5000);
const res2=await p.evaluate(([r])=>{const m0=memGet();m0.cm[r]={w:2,r:1,d:Date.now()-5};memSet(m0);S.cur=CASES.findIndex(c=>c.ref===r);S.picked=null;S.view=null;const c=CASES[S.cur];S.perm=[0,1,2,3];S.hist=S.hist||[];pick(c.ans);const x=memGet().cm[r];return {r:x.r,dd:x.d-Date.now()};},[refs[1]]);
ok('right answer after miss: r goes 1->2, due about 7 days',res2.r===2&&Math.abs(res2.dd-7*DAY)<5000);
const res3=await p.evaluate(([r])=>{S.cur=CASES.findIndex(c=>c.ref===r);S.picked=null;S.view=null;const c=CASES[S.cur];S.perm=[0,1,2,3];pick(c.ans);const x=memGet().cm[r];return {r:x.r,d:x.d,inPool:reviewPool().map(k=>CASES[k].ref).includes(r)};},[refs[1]]);
ok('third right in a row clears it',res3.r===3&&res3.d===undefined&&!res3.inPool);
// weak chapter
await p.goto(BASE+'/');await p.waitForSelector('#go');
ok('practise button names the lowest chapter',/Practise Ch II/.test(await p.textContent('[data-wk]')));
await p.click('[data-wk]');await p.waitForTimeout(400);
ok('weak-chapter round only draws Ch II',await p.evaluate(()=>{for(let i=0;i<5;i++){if(CASES[S.cur].ch!=="II")return false;S.picked=null;S.view=null;const k=drawNext();S.cur=k;S.used.push(k);}return true;}));
// day streak bump: yesterday -> today
const st=await p.evaluate(()=>{streakBump();return memGet().st;});
ok('finishing a round today makes the streak 5 and best 9',st.n===5&&st.best===9);
const gap=await p.evaluate(()=>{const m=memGet();m.st={last:'2020-01-01',n:30,best:30};memSet(m);return streakGet();});
ok('a gap resets the shown streak to 0 but keeps best',gap.n===0&&gap.best===30);
ok('merge keeps the later streak and larger best',await p.evaluate(()=>{const o=mergeMem({st:{last:'2026-12-05',n:3,best:3}},{st:{last:'2026-12-04',n:8,best:8}});return o.st.last==='2026-12-05'&&o.st.n===3&&o.st.best===8;}));
// host export CSVs
const csv=await p.evaluate(()=>{const list=[0,1,2];const plan={list};const c0=CASES[0];const wrong=[0,1,2,3].find(k=>k!==c0.ans);
  const j={n:3,players:[{name:'Zed, "Z"',answers:[{idx:0,pick:c0.ans,ok:true,pts:150,ms:4000},{idx:1,pick:-1,ok:false,pts:0,ms:9000}]},{name:'Amy',answers:[{idx:0,pick:wrong,ok:false,pts:0,ms:3000}]}]};
  const r=roomCSVs(j,plan);return {p:r.players,f:r.files,wrong:'ABCD'[wrong]};});
const pl=csv.p.replace(/^﻿/,'').split('\r\n'),fl=csv.f.replace(/^﻿/,'').split('\r\n');
ok('results CSV ranks by score and escapes quotes',/^"1","Zed, ""Z""","150"/.test(pl[1])&&/^"2","Amy"/.test(pl[2]));
ok('results CSV marks right, timeout and blank',pl[1].includes('"right","timeout",""')&&pl[2].includes('"wrong","",""'));
ok('file summary shows 50% wrong and most-picked wrong option on file 1',/^"1",.*"2","1","50"/.test(fl[1])&&fl[1].includes(csv.wrong+' (1)'));
console.log('errs',errs);await b.close();})();
