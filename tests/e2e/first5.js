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
const start=async p=>{await ways(p);await p.fill('#name','Test');await p.click('#go');await p.waitForSelector('.folder');await p.waitForTimeout(200);};
const answer=async(p,right)=>{const j=await p.evaluate(r=>{const a=S.perm.indexOf(CASES[S.cur].ans);return r?a:(a+1)%4;},right);await p.click('#opt'+j);await p.waitForTimeout(250);};

/* ---- task 1: device id, role, old database ---- */
{const bodies=[];const rest=r=>{if(/save_round/.test(r.request().url()))bodies.push(r.request().postDataJSON());r.fulfill({status:200,contentType:'application/json',body:'null'});};
 const p=await open({rest,seed:()=>localStorage.setItem('cdl-role','custody')});await start(p);await answer(p,true);await p.waitForTimeout(300);
 const x=bodies[0]||{};ok('save sends player and role',/^[0-9a-f-]{36}$/i.test(x.p_player||'')&&x.p_role==='custody',JSON.stringify([x.p_player,x.p_role]));await p.context().close();}
{const bodies=[];const rest=r=>{if(!/save_round/.test(r.request().url()))return r.fulfill({status:200,contentType:'application/json',body:'[]'});const d=r.request().postDataJSON();bodies.push(d);r.fulfill({status:'p_player' in d?404:204,body:''});};
 const p=await open({rest});await start(p);await answer(p,true);await p.waitForTimeout(600);
 ok('old database falls back',bodies.length===2&&!('p_player' in bodies[1])&&!('p_role' in bodies[1])&&bodies[1].p_answered===1,bodies.length);await p.context().close();}
await b.close();})();
