/* No repeats: a file met in one mode is not dealt in another while new ones are left. Also the Trade Desk. */
const {chromium}=require('playwright');const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(v||x===undefined?'':' -> '+JSON.stringify(x)));
(async()=>{const b=await chromium.launch(),errs=[];let c,p;
const open=async(q='',o={})=>{if(c)await c.close();c=await b.newContext(Object.assign({viewport:{width:375,height:812},reducedMotion:'reduce'},o));await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
 await c.addInitScript(()=>localStorage.setItem('cdl-guide','1'));p=await c.newPage();p.setDefaultTimeout(6000);p.on('pageerror',e=>errs.push(e.message));await p.goto(BASE+'/'+q);await p.evaluate(()=>BANK.ready);await p.waitForTimeout(250);};
await open();
/* a week of mixed play on one device, using the game's own dealing */
const r=await p.evaluate(()=>{
  applyBank();const met=[],T=MODES._test,log=(m,r)=>met.push([m,r]);
  const round=(mode,ch,n)=>{S.mode=mode;S.quick=true;S.len=n;pausedClear();begin(ch);log(mode,CASES[S.cur].ref);while(S.used.length<S.len){draw();log(mode,CASES[S.cur].ref);}S.screen='intro';};
  const area=Object.keys(CH)[0];
  for(let day=0;day<7;day++){round('classic',null,20);round('blitz',null,10);round(day%2?'classic':'blitz',area,10);
    S.mode='daily';const k=new Date(Date.UTC(2027,0,1+day)).toISOString().slice(0,10),d=dailyPlan(k);d.list.forEach(x=>{log('daily',CASES[x].ref);meet(CASES[x].ref);});
    S.mode='classic';pausedClear();MODES.refsOf('L:path:custody:'+day);const b4=met.length;document.dispatchEvent(new Event('x'));
    const btn=document.createElement('button');btn.dataset.play='path:custody:'+day;document.body.append(btn);btn.click();btn.remove();log('path',CASES[S.cur].ref);while(S.used.length<S.len){draw();log('path',CASES[S.cur].ref);}S.screen='intro';}
  const n={};met.forEach(([m,r])=>(n[r]=n[r]||[]).push(m));return {total:met.length,rep:Object.entries(n).filter(x=>x[1].length>1),lens:met.filter(x=>x[0]==='path').length};});
ok('a week of classic, blitz, area, daily and path rounds: '+r.total+' files, none twice',r.total>=300&&!r.rep.length,r);ok('each path day still has five files',r.lens===35,r.lens);
/* then the quick games on the same device */
const q=await p.evaluate(async()=>{const before=new Set(Object.keys(memGet().seen)),T=MODES._test,out=[];S.screen='intro';render();const wait=ms=>new Promise(r=>setTimeout(r,ms));
  document.querySelector('[data-mode=stamp]').click();await wait(200);document.getElementById('sgo').click();for(let i=0;i<30;i++){const c=T.run().c;out.push(['stamp',c.ref]);document.getElementById(T.verdict(c)==='Yes'?'syes':'sno').click();await wait(520);}T.end('stamp');
  for(let k=0;k<4;k++){S.screen='intro';render();document.querySelector('[data-mode=redact]').click();await wait(200);document.getElementById('rgo').click();for(let i=T.red().list.length;i--;){out.push(['redact',T.red().list[T.red().i][0]]);document.querySelector('[data-o]').click();document.getElementById('rnextq').click();}}
  const all=out.map(x=>x[1]);return {n:out.length,old:out.filter(x=>before.has(x[1])),dup:all.length-new Set(all).size};});
ok('then Stamp It and four rounds of Redacted: '+q.n+' files, none met before',q.n>=65&&!q.old.length&&!q.dup,q);
/* reserves */
const h=await p.evaluate(()=>{const c={};MODES._test.holds().forEach(v=>c[v]=(c[v]||0)+1);return {c,free:CASES.filter(x=>!MODES.holder(x.ref)).length};});
ok('files kept per mode: '+JSON.stringify(h),h.c.daily===150&&h.c.redact>=50&&h.c.desk===24&&h.c.stamp>=70&&h.free>=350);
const d=await p.evaluate(()=>{const k=i=>new Date(Date.UTC(2027,2,1+i)).toISOString().slice(0,10),a=[];let topics=0,diff=true;for(let i=0;i<30;i++){const x=dailyPlan(k(i));a.push(...x.list);if(x.list.map(j=>CASES[j].d).join()!=='1,1,2,2,3')diff=false;if(new Set(x.list.map(j=>topicOf(CASES[j]))).size<5)topics++;}
  const s=JSON.stringify(dailyPlan(k(3)));localStorage.setItem('cdl-mem','{}');return {n:new Set(a).size,diff,topics,same:s===JSON.stringify(dailyPlan(k(3)))};});
ok('the daily: 30 days without a repeat, same for everyone, difficulty 1,1,2,2,3',d.n===150&&d.diff&&d.same&&d.topics<=3,d);
/* when everything has been met, the game still deals, oldest first */
const e=await p.evaluate(()=>{const m={seen:{},at:{},n:0};CASES.forEach(c=>{m.seen[c.ref]=1;m.at[c.ref]=++m.n;});memSet(m);S.mode='classic';S.quick=true;S.len=10;pausedClear();begin();while(S.used.length<S.len)draw();return {n:new Set(S.used).size,old:S.used.every(k=>k<CASES.length/2+20)};});
ok('with every file met, the longest-ago ones come first',e.n===10&&e.old,e);
/* an old challenge link still gives the same ten files */
const ch=await p.evaluate(()=>{const a=planFor('ch-abc123',[1,1,2,2,2,2,3,3,3,3]).list.join();memSet({});return a===planFor('ch-abc123',CH_PLAN).list.join();});ok('challenge links keep their files',ch);
/* Trade Desk */
await open('?mode=trade');await p.waitForSelector('[data-desk]');ok('?mode=trade opens the desk',await p.evaluate(()=>S.screen==='tickets'));
ok('no sideways scroll, buttons big enough',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#game button')].every(x=>x.getBoundingClientRect().height>=43.5)));
const sh=()=>p.evaluate(()=>{const s=MODES._test.shift();return {q:s.q.map(x=>x.id),i:s.i,back:s.back,again:s.q.map(x=>!!x.again),facts:s.k&&JSON.stringify(s.k.facts),id:s.k&&s.k.id};});
const play=async right=>{await p.locator(right?'[data-t="0"]':'[data-t="2"]').click();await p.waitForSelector('#tnext');};
await p.click('[data-desk=tax]');await p.waitForSelector('.slip');let s0=await sh();ok('eight different rules, all tax',s0.q.length===8&&new Set(s0.q).size===8&&await p.evaluate(q=>q.every(x=>TICKETS.ids('tax').includes(x)),s0.q));
const mem0=await p.evaluate(()=>localStorage.getItem('cdl-mem')),f0=s0.facts;await play(false);
ok('a wrong pick shows the mistake, the working and the law',await p.evaluate(()=>{const t=document.querySelector('.debrief').innerText;return /The answer:/i.test(t)&&/How it works out/i.test(t)&&/What the law says/i.test(t)&&document.querySelectorAll('.work li').length>0&&document.querySelectorAll('.law blockquote').length>0;}));
s0=await sh();ok('the missed rule joins the queue again',s0.q.length===9&&s0.q[3]===s0.q[0]&&s0.again[3]);
await p.click('#tnext');await p.keyboard.press('2');ok('number keys answer',await p.evaluate(()=>MODES._test.shift().sent!==null));
await p.click('#tnext');await play(true);await p.click('#tnext');s0=await sh();ok('and comes back with new numbers',s0.facts!==f0&&s0.id===s0.q[0]&&/Same rule, new numbers/i.test(await p.innerText('.slip')));
ok('tickets stay out of the file record',await p.evaluate(m=>localStorage.getItem('cdl-mem')===m,mem0));
for(;;){await play(true);const last=await p.evaluate(()=>MODES._test.shift().i+1>=MODES._test.shift().q.length);await p.click('#tnext');if(last)break;}
ok('the shift ends with a result',await p.evaluate(()=>S.screen==='tradeend'&&/of 8 right first time/i.test(document.querySelector('.report').innerText)));
ok('and keeps a best score',await p.evaluate(()=>JSON.parse(localStorage.getItem('cdl-trade')).best.tax>=6));
/* every kind of ticket fits a phone */
const fit=await p.evaluate(()=>{const bad=[];MODES._test.shift().over=false;const sh=MODES._test.shift();for(const id of TICKETS.ids('all'))for(let i=0;i<4;i++){Object.assign(sh,{q:[{id}],i:0,log:[],k:TICKETS.build(id),order:[0,1,2,3],sent:i%2?1:null});S.screen='trade';render();const sl=document.querySelector('.slip').getBoundingClientRect();if(document.documentElement.scrollWidth>innerWidth||[...document.querySelectorAll('.slip dd,.slip dt,.slip h2,.slip .sq')].some(x=>x.getBoundingClientRect().right>sl.right-8||x.scrollWidth>x.clientWidth+1))bad.push(id);if(i%2&&/undefined|NaN/.test(document.getElementById('game').innerText))bad.push(id+'!');}return bad;});
ok('all kinds of ticket fit a 375px phone',!fit.length,fit);
/* two shifts on a desk use every rule before one returns */
await open();const bag=await p.evaluate(async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));document.querySelector('[data-mode=tickets]').click();await w(200);const ids=[];for(let i=0;i<3;i++){document.querySelector('[data-desk=all]').click();ids.push(...MODES._test.shift().q.map(x=>x.id));MODES.go('tickets');}return ids;});
ok('three mixed shifts: 24 different rules',new Set(bag).size===24,bag);
ok('no page errors',!errs.length,errs);await b.close();})().catch(e=>{console.log('FAIL crashed '+e.message);process.exit(1);});
