/* Calmer play screen: one status row, answers on the first screen, reaction-only motion. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const open=async(vp,opt)=>{const c=await b.newContext(Object.assign({viewport:vp},opt||{}));
  await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
  await p.goto(BASE+'/');await p.waitForSelector('#go');return p;};
const start=async p=>{await p.fill('#name','Test');await p.click('#go');await p.waitForSelector('.folder');await p.waitForTimeout(400);};
const answer=async(p,right)=>{const j=await p.evaluate(r=>{const a=S.perm.indexOf(CASES[S.cur].ans);return r?a:(a+1)%4;},right);await p.click('#opt'+j);await p.waitForTimeout(500);};

let p=await open({width:1280,height:800});await start(p);
const dist=await p.evaluate(()=>{localStorage.setItem('cdl-flaghint-seen','1');const out=[];for(let i=0;i<CASES.length;i++){S.cur=i;S.picked=null;S.view=null;S.hide=[];S.perm=[0,1,2,3];renderCase();out.push(Math.max(...[...document.querySelectorAll('.opts .opt')].map(e=>e.getBoundingClientRect().bottom)));}S.cur=0;renderCase();return out;});
const fit=dist.filter(x=>x<=800).length;
ok('four answers fit on the first screen for 90%+ of files (laptop)',fit/dist.length>=.9,fit+'/'+dist.length+', worst '+Math.round(Math.max(...dist)));
const hud=await p.evaluate(()=>{const h=document.querySelector('.hud');const f=document.querySelector('.folder').getBoundingClientRect().top;
  const old=[...document.querySelectorAll('.rankbar,.combo,.strikes,.flaghint')].filter(e=>!e.closest('.hud')&&e.getBoundingClientRect().top<f&&e.offsetParent);
  return {has:!!h,h:h?h.getBoundingClientRect().height:0,old:old.length};});
ok('one compact status row',hud.has&&hud.h<64&&hud.old===0,JSON.stringify(hud));
await answer(p,false);
const shake=await p.evaluate(()=>getComputedStyle(document.querySelector('.folder')).animationName);
ok('no wrong-answer shake',shake!=='shake'&&await p.isVisible('.stamp'),shake);
ok('wrong pick gets an outline animation',await p.evaluate(()=>{const e=document.querySelector('.opt.wrong');return !!e&&getComputedStyle(e).animationName!=='none';}));
ok('why panel opens with an animation',await p.evaluate(()=>getComputedStyle(document.querySelector('.debrief')).animationName!=='none'));
ok('no looping animation anywhere',await p.evaluate(()=>![...document.querySelectorAll('*')].some(e=>getComputedStyle(e).animationIterationCount==='infinite')));
ok('score counts up',await p.evaluate(async()=>{if(typeof countUp!=='function')return false;const el={textContent:'0'};countUp(el,500,50);await new Promise(r=>setTimeout(r,200));return String(el.textContent)==='500';}));
ok('previous files opens read-only review',await (async()=>{await p.click('#next');await p.waitForTimeout(300);await p.click('.strip .seg[data-i="0"]');await p.waitForTimeout(200);return (await p.evaluate(()=>S.view))===0;})());
ok('room play hides the rulebook button',await p.evaluate(()=>{S.room={paced:true,st:{}};let h="";try{h=hudHTML(CASES[S.cur]);}catch(e){h="ERR"}S.room=null;return h!==""&&h!=="ERR"&&!h.includes('openBook');}));
const o=await p.evaluate(()=>{S.view=null;S.screen='play';return CASES.filter(c=>c).map(c=>c.d);});
for(const d of [1,2,3]){const fit=await p.evaluate(dd=>{S.cur=CASES.findIndex(c=>c.d===dd);S.picked=null;S.view=null;S.hide=[];renderCase();return Math.max(...[...document.querySelectorAll('.opts .opt')].map(e=>e.getBoundingClientRect().bottom));},d);
  ok('answers fit at difficulty '+d,fit<=800,Math.round(fit));}
ok('flagging still works',await p.evaluate(()=>{S.cur=0;S.picked=null;S.flags={};renderCase();document.querySelector('.fl').click();return (S.flags[0]||[]).length===1;}));
ok('no page errors (laptop)',p.errs.length===0,p.errs.join('|'));

p=await open({width:390,height:844},{isMobile:true,hasTouch:true});await start(p);
await p.evaluate(()=>{CASES[S.cur].title="A very long case title ".repeat(4);CASES[S.cur].opts[0]="An option with quite a lot of text in it ".repeat(4);renderCase();});
const m=await p.evaluate(()=>({w:document.documentElement.scrollWidth,min:Math.min(...[...document.querySelectorAll('.opt')].map(e=>e.getBoundingClientRect().height))}));
ok('no horizontal overflow (phone)',m.w<=390,m.w);ok('phone options stay tappable',m.min>=56,Math.round(m.min));

p=await open({width:1280,height:800},{reducedMotion:'reduce'});await start(p);await answer(p,true);
const mv=await p.evaluate(()=>[...document.querySelectorAll('#game *')].filter(e=>{const s=getComputedStyle(e);return s.animationName!=='none'||parseFloat(s.transitionDuration)>0;}).length);
ok('reduced motion removes all motion',mv===0,mv);

p=await open({width:1280,height:800});
const st=await p.evaluate(()=>document.querySelector('#quick').getBoundingClientRect().bottom);
ok('start button visible without scrolling (laptop)',st<=800,Math.round(st));
ok('progress and badges still reachable',await p.evaluate(()=>{const d=document.querySelector('details.more');return !!d&&d.querySelectorAll('*').length>3;}));
// review fixes: hint stays on the file where it first showed; ? reopens it later; due banner sits below the start button
p=await open({width:1280,height:800});await start(p);
await p.click('.fl');await p.waitForTimeout(150);
ok('hint stays after flagging on the first file',await p.isVisible('.flaghint'));
await answer(p,true);await p.click('#next');await p.waitForTimeout(400);
ok('file 2 has a ? and no hint',await p.isVisible('.qmark')&&!(await p.isVisible('.flaghint')));
await p.click('.qmark');await p.waitForTimeout(150);
ok('? shows the hint again',await p.isVisible('.flaghint'));
await p.click('.qmark');await p.waitForTimeout(150);
ok('? hides the hint again',!(await p.isVisible('.flaghint')));
p=await open({width:1280,height:800});
const dueGo=await p.evaluate(()=>{window.dueHTML=()=>'<div class="due" style="height:70px"><button id="dueGo" class="btn">Review now</button></div>';renderIntro();return document.querySelector('#quick').getBoundingClientRect().bottom;});
ok('start button stays on screen when files are due',dueGo<=800,Math.round(dueGo));
await b.close();})();
