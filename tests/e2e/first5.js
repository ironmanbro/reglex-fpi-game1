/* One-tap daily five, roles, phone layout, end screen, glossary and measurement. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x!==undefined&&x!==''?'  ['+x+']':''));
const open=async(o)=>{o=o||{};const c=await b.newContext(Object.assign({viewport:o.vp||{width:1280,height:800}},o.ctx||{}));
  await c.route('**/rest/v1/**',o.rest||(r=>r.fulfill({status:200,contentType:'application/json',body:'[]'})));
  if(o.pre)await c.route(o.pre[0],o.pre[1]);
  if(o.seed)await c.addInitScript(o.seed);
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
  await p.goto(BASE+(o.url||'/'));await p.waitForSelector('#game section');if(!o.nowait)await p.evaluate(()=>BANK.ready);return p;};
const ways=p=>p.evaluate(()=>{const d=document.getElementById('ways');if(d)d.open=true;});
const start=async p=>{await ways(p);await p.fill('#name','Test');await p.click('#go');await p.waitForSelector('.folder:not(.startfile)');await p.waitForTimeout(200);};
const answer=async(p,right)=>{const j=await p.evaluate(r=>{const a=S.perm.indexOf(CASES[S.cur].ans);return r?a:(a+1)%4;},right);await p.click('#opt'+j);await p.waitForTimeout(250);};

/* ---- task 1: device id, role, old database ---- */
{const bodies=[];const rest=r=>{if(/save_round/.test(r.request().url()))bodies.push(r.request().postDataJSON());r.fulfill({status:200,contentType:'application/json',body:'null'});};
 const p=await open({rest,seed:()=>localStorage.setItem('cdl-role','custody')});await start(p);await answer(p,true);await p.waitForTimeout(300);
 const x=bodies[0]||{};ok('save sends player and role',/^[0-9a-f-]{36}$/i.test(x.p_player||'')&&x.p_role==='custody',JSON.stringify([x.p_player,x.p_role]));await p.context().close();}
{const bodies=[];const rest=r=>{if(!/save_round/.test(r.request().url()))return r.fulfill({status:200,contentType:'application/json',body:'[]'});const d=r.request().postDataJSON();bodies.push(d);r.fulfill({status:'p_player' in d?404:204,body:''});};
 const p=await open({rest});await start(p);await answer(p,true);await p.waitForTimeout(600);
 ok('old database falls back',bodies.length===2&&!('p_player' in bodies[1])&&!('p_role' in bodies[1])&&bodies[1].p_answered===1,bodies.length);await p.context().close();}

/* ---- task 2: one tap, simpler home ---- */
{const p=await open();await p.waitForTimeout(1500);ok('new visitor is not interrupted',!(await p.isVisible('#guide')));
 ok('ways closed by default, controls inside it',await p.evaluate(()=>{const d=document.getElementById('ways');return !!d&&!d.open&&['#name','.mode','.len','.tog','#go'].every(s=>!!d.querySelector(s));}));
 await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)');
 const x=await p.evaluate(()=>({n:S.daily&&S.daily.list.length,d:S.daily&&S.daily.list.map(k=>CASES[k].d).join(),name:S.name,ls:localStorage.getItem('cdl-name'),mode:localStorage.getItem('cdl-mode')}));
 ok('one tap starts five files',x.n===5&&x.d==='1,1,2,2,3',JSON.stringify(x));
 ok('anonymous name, not remembered as typed name',/^Player-[0-9A-F]{4}$/.test(x.name)&&x.ls===null&&x.mode===null,JSON.stringify(x));
 for(let i=0;i<5;i++){await answer(p,true);await p.click('#next');await p.waitForTimeout(250);await p.keyboard.press('Escape');}
 await p.click('#again');await p.waitForSelector('.folder:not(.startfile)');ok('play again after the daily is a normal round',await p.evaluate(()=>S.mode==='classic'&&S.len===10),await p.evaluate(()=>S.mode+' '+S.len));
 ok('no page errors (quick)',p.errs.length===0,p.errs.join('|'));await p.context().close();}
{const p=await open({nowait:true,pre:['**/questions.csv',async r=>{await new Promise(z=>setTimeout(z,2000));r.continue();}]});
 await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)',{timeout:8000});
 const w=await p.evaluate(()=>({src:BANK.source,n:S.daily&&S.daily.list.length,err:BANK.error,c:CASES.length}));ok('quick start waits for the question bank',w.src==='questions.csv'&&w.n===5,JSON.stringify(w));await p.context().close();}
{const p=await open({seed:()=>{Storage.prototype.getItem=Storage.prototype.setItem=()=>{throw new Error('blocked');};}});
 await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)',{timeout:4000}).catch(()=>{});ok('storage blocked: one tap still starts',await p.isVisible('.folder:not(.startfile)'),p.errs.join('|'));await p.context().close();}
{const p=await open();await start(p);await answer(p,true);await p.evaluate(()=>{pauseRound();});await p.reload();await p.waitForSelector('#quick');
 await p.click('#quick');await p.waitForTimeout(400);ok('saved round: quick button asks first',/Replace your saved round/.test(await p.textContent('body')));await p.context().close();}
{const p=await open({vp:{width:390,height:664},ctx:{isMobile:true,hasTouch:true}});
 const y=await p.evaluate(()=>document.getElementById('quick').getBoundingClientRect().bottom);ok('quick button on the first phone screen',y>0&&y<=664,Math.round(y));
 await p.click('#roles [data-role="fund"]');ok('role chosen and remembered',await p.evaluate(()=>localStorage.getItem('cdl-role')==='fund'&&document.querySelector('#roles [data-role="fund"]').getAttribute('aria-pressed')==='true'));
 await p.click('#roles [data-role="fund"]');ok('tapping it again clears it',await p.evaluate(()=>roleGet()===''));
 ok('targets at least 44px, no sideways scroll',await p.evaluate(()=>[...document.querySelectorAll('#quick,#roles button,#ways>summary')].every(e=>e.getBoundingClientRect().height>=44)&&document.documentElement.scrollWidth<=390));await p.context().close();}
await b.close();})();
