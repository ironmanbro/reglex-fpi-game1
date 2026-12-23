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

/* ---- task 3: roles and a gentle start ---- */
{const p=await open();
 const r=await p.evaluate(()=>{const k=CASES.findIndex(c=>c.ref.startsWith('KYC/'));S.used=[];S.level=CASES[k].d;S.room=null;
  const w=(role,mode,room)=>{localStorage.setItem('cdl-role',role);S.mode=mode;S.room=room||null;const v=weightOf(k,{});S.room=null;return v;};
  return [w('custody','classic')/w('','classic'),w('custody','blitz')/w('','blitz'),w('custody','review')/w('','review'),w('custody','classic',{})/w('','classic',{})];});
 ok('role doubles the weight in classic and blitz only',r.join()==='2,2,1,1',r.join());
 ok('daily ignores role',await p.evaluate(()=>{const f=x=>{localStorage.setItem('cdl-role',x);return dailyPlan().list.join();};const a=f('');return ['custody','global','fund','learn'].every(x=>f(x)===a);}));
 const two=await p.evaluate(()=>{let bad=0;for(let i=0;i<30;i++){localStorage.clear();S.mode='classic';S.name='';S.screen='intro';render();begin();if(CASES[S.cur].d!==1)bad++;pick(S.perm.indexOf(CASES[S.cur].ans));next();if(CASES[S.cur].d!==1)bad++;}return bad;});
 ok('new player gets two Rookie files',two===0,two);
 ok('returning player starts where they did before',await p.evaluate(()=>{localStorage.setItem('cdl-mem',JSON.stringify({seen:{x:1}}));S.screen='intro';render();begin();return S.level===2&&!S.warm;}));
 ok('learner starts at Rookie',await p.evaluate(()=>{localStorage.setItem('cdl-role','learn');S.screen='intro';render();begin();return S.level===1;}));
 await p.context().close();}
{const p=await open();await start(p);await answer(p,true);await p.evaluate(()=>{pauseRound();});await p.reload();await p.waitForSelector('#resumeGo');await p.click('#resumeGo');await p.waitForSelector('#next');
 await p.click('#next');await p.waitForTimeout(250);ok('warm-up survives pause',await p.evaluate(()=>S.warm===true&&CASES[S.cur].d===1));await p.context().close();}

/* ---- task 4: phone play screen and the after-answer panel ---- */
{const p=await open({vp:{width:390,height:664},ctx:{isMobile:true,hasTouch:true}});await start(p);
 const d=await p.evaluate(()=>{localStorage.setItem('cdl-flaghint-seen','1');S.hintFile=-1;S.hintOpen=false;const y=CASES.map((c,i)=>{S.cur=i;S.picked=null;S.view=null;S.hide=[];S.perm=[0,1,2,3];S.lastShown=i;renderCase();window.scrollTo(0,0);return document.getElementById('opt0').getBoundingClientRect().bottom;});return {share:y.filter(v=>v<=664).length/y.length,median:Math.round(y.sort((a,b)=>a-b)[y.length>>1]),w:document.documentElement.scrollWidth};});
 ok('phone: question and first answer visible on 70%+ of files',d.share>=.7&&d.w<=390,JSON.stringify(d));
 await p.evaluate(()=>{S.cur=0;S.lastShown=null;renderCase();window.scrollTo(0,0);});await answer(p,false);await p.evaluate(()=>window.scrollTo(0,0));
 ok('wrong answer: why, your call and the rule show; the rest is folded',await p.evaluate(()=>{const d=document.querySelector('.debrief'),o=d.querySelector('details.others');return !!d.querySelector('.why')&&!!d.querySelector('.picked li.mine')&&!!d.querySelector('.law')&&!!o&&!o.open&&o.querySelectorAll('li').length===2;}));
 const y=await p.evaluate(()=>document.getElementById('next').getBoundingClientRect().bottom);ok('Next file is on screen without scrolling',y>0&&y<=664,Math.round(y));
 await p.click('#next');await p.waitForTimeout(250);await p.evaluate(()=>window.scrollTo(0,0));await answer(p,true);
 ok('right answer folds all three others',await p.evaluate(()=>document.querySelectorAll('.debrief details.others li').length===3&&!document.querySelector('.debrief .picked')));
 await p.click('#next');await p.waitForTimeout(250);
 ok('phone status row never spills off screen',await p.evaluate(()=>[...document.querySelectorAll('.hud *')].every(e=>e.getBoundingClientRect().right<=390.5)));
 ok('no page errors (phone)',p.errs.length===0,p.errs.join('|'));await p.context().close();}

/* ---- task 5: end screen and readability ---- */
{const p=await open({vp:{width:390,height:664},ctx:{isMobile:true,hasTouch:true}});await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)');
 for(let i=0;i<5;i++){await answer(p,true);await p.click('#next');await p.waitForTimeout(250);await p.keyboard.press('Escape');}
 await p.waitForSelector('#again');
 const vis=await p.evaluate(()=>[...document.querySelectorAll('.report button,.report a')].filter(e=>e.getClientRects().length&&e.checkVisibility()).map(e=>e.id));
 ok('end screen leads with challenge and play again',vis.join()==='challengeBtn,again,remind'&&await p.evaluate(()=>!document.getElementById('endmore').open),vis.join());
 await p.evaluate(()=>{window.__sh=[];navigator.share=async d=>{window.__sh.push(d);};});await p.click('#challengeBtn');
 ok('challenge shares the round with its link',await p.evaluate(()=>window.__sh.length===1&&/\?daily=1/.test(window.__sh[0].text)));
 await p.click('#endmore>summary');await p.fill('#endname','Asha');await p.click('#endnameSave');
 ok('a name can be added after the round',await p.evaluate(()=>S.name==='Asha'&&localStorage.getItem('cdl-name')==='Asha'&&document.querySelector('.report p').textContent.startsWith('Asha')));
 ok('edge shading sits behind the page',await p.evaluate(()=>+getComputedStyle(document.body,'::after').zIndex<+getComputedStyle(document.querySelector('.wrap')).zIndex));
 ok('no page errors (end)',p.errs.length===0,p.errs.join('|'));await p.context().close();}

/* ---- task 6: glossary ---- */
{const p=await open();await start(p);
 const set=(q,facts,why)=>p.evaluate(([q,f,w])=>{const c=CASES[S.cur];c.q=q;c.facts=f.map(v=>['Fact',v]);c.why=w;S.picked=null;S.view=null;S.lastShown=S.cur;renderCase();},[q,facts,why||'x']);
 await set('Can the DDP register two FPIs?',['Has a PoA','Uses an ATM <b>now</b>']);
 ok('terms in the question are tappable, plurals too',await p.evaluate(()=>[...document.querySelectorAll('.q .term')].map(e=>e.textContent).join()==='DDP,FPIs'));
 await p.click('.q .term');ok('tap shows the definition',await p.isVisible('#termtip')&&/Chapter III/.test(await p.textContent('#termtip')));
 ok('tapping a term answers nothing',await p.evaluate(()=>S.picked===null));
 await p.click('.q .term');ok('tap again hides it',!(await p.isVisible('#termtip')));
 await p.focus('.q .term');await p.keyboard.press('Enter');ok('keyboard opens it',await p.isVisible('#termtip')&&await p.evaluate(()=>S.picked===null));
 await p.keyboard.press('Escape');ok('Escape hides it',!(await p.isVisible('#termtip')));
 ok('a term only in the facts is listed under the question',await p.evaluate(()=>[...document.querySelectorAll('.termline .term')].map(e=>e.textContent).join()==='PoA'));
 ok('no term inside facts or answers, whole words only, text stays escaped',await p.evaluate(()=>!document.querySelector('.fl .term,.opt .term')&&![...document.querySelectorAll('.term')].some(e=>e.textContent==='TM')&&!document.querySelector('.evidence b')));
 await p.context().close();}

/* ---- task 7: visit counting, privacy line ---- */
{const p=await open();const q=await p.evaluate(()=>document.querySelectorAll('script[src*="cloudflareinsights"]').length);
 const txt=await p.textContent('.startfile');ok('no token, no beacon; privacy line says what is saved',q===0&&/random device ID/.test(txt)&&!/Cloudflare/.test(txt),q);await p.context().close();}
{const c=await b.newContext();await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
 await c.route('**/config.js*',r=>r.fulfill({status:200,contentType:'application/javascript',body:'window.CDL_CONFIG={cfAnalyticsToken:"test-token"};'}));
 await c.route('https://static.cloudflareinsights.com/**',r=>r.fulfill({status:200,contentType:'application/javascript',body:''}));
 const p=await c.newPage();const viol=[];p.on('console',m=>{if(/Content Security/i.test(m.text()))viol.push(m.text().slice(0,120));});await p.goto(BASE+'/');await p.waitForTimeout(800);
 const s=await p.evaluate(()=>[...document.querySelectorAll('script[src*="cloudflareinsights"]')].map(e=>e.getAttribute('data-cf-beacon')));
 ok('token loads the beacon without a CSP violation',s.length===1&&/test-token/.test(s[0])&&!viol.length,JSON.stringify([s,viol]));await c.close();}

/* ---- review fixes ---- */
{const p=await open({nowait:true,pre:['**/questions.csv',r=>r.abort()]});await p.waitForTimeout(500);
 await p.click('#quick');await p.waitForTimeout(800);
 ok('no bank: the daily is not dealt from the built-in cases',await p.evaluate(()=>S.screen==='intro'&&/Could not load/.test(document.getElementById('nameErr').textContent)));
 await p.context().unroute('**/questions.csv');await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)',{timeout:8000}).catch(()=>{});
 ok('and works on the next tap once the bank loads',await p.evaluate(()=>S.screen==='play'&&BANK.source==='questions.csv'));await p.context().close();}
{const slow=['**/questions.csv',async r=>{await new Promise(z=>setTimeout(z,2000));r.continue();}];
 const p=await open({nowait:true,pre:slow,url:'/?daily=1'});await ways(p);await p.click('#go');await p.waitForSelector('.folder:not(.startfile)',{timeout:8000});
 ok('the normal start button also waits for the bank for set files',await p.evaluate(()=>BANK.source==='questions.csv'));await p.context().close();}
{const p=await open({nowait:true,pre:['**/questions.csv',async r=>{await new Promise(z=>setTimeout(z,2000));r.continue();}],seed:()=>localStorage.setItem('cdl-saved-round',JSON.stringify({v:1,at:1,mode:'classic',len:10,done:1}))});
 await p.evaluate(()=>{const q=document.getElementById('quick');q.click();q.click();});
 ok('loading is shown and the button is disabled',await p.evaluate(()=>{const q=document.getElementById('quick');return q.disabled&&/Loading/.test(q.textContent);}));
 await p.waitForTimeout(3000);ok('double tap opens one dialog only',await p.evaluate(()=>document.querySelectorAll('#dlg').length===1&&(document.body.innerText.match(/Replace your saved round\?/gi)||[]).length===1));await p.context().close();}
{const p=await open({seed:()=>{const R=window.RegExp;window.RegExp=function(a,b){if(String(a).includes('(?<'))throw new SyntaxError('no lookbehind');return new R(a,b);};window.RegExp.prototype=R.prototype;},nowait:true});
 await p.waitForTimeout(800);ok('a browser without lookbehind still gets the game',await p.isVisible('#quick')&&!p.errs.length,p.errs.join('|'));await p.context().close();}
{const p=await open();await start(p);await answer(p,false);await p.focus('.debrief details.others summary');await p.keyboard.press('Enter');await p.waitForTimeout(250);
 ok('Enter opens the folded reasons instead of skipping the file',await p.evaluate(()=>S.picked!==null&&document.querySelector('.debrief details.others').open));
 await p.evaluate(()=>{const c=CASES[S.cur];c.q='Who is the global custodian and the custodian?';S.picked=null;S.lastShown=S.cur;renderCase();});
 ok('global custodian is not given the Indian custodian definition',await p.evaluate(()=>document.querySelectorAll('.q .term').length===1));
 ok('SWAGAT-FI definition does not name who is eligible',await p.evaluate(()=>!/public retail|government/i.test(GLOSSARY['SWAGAT-FI'])));await p.context().close();}
{const p=await open({url:'/?ch=abcd1234&by=Ravi&s=900&c=5',vp:{width:390,height:664},ctx:{isMobile:true,hasTouch:true}});
 ok("challenge link: the big button plays Ravi's challenge",/Ravi's challenge/.test(await p.textContent('#quick')));await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)');
 ok('and it starts the challenge, not the daily',await p.evaluate(()=>S.mode==='challenge'&&S.len===10));await p.context().close();}
{const p=await open({seed:()=>localStorage.setItem('cdl-mode','daily')});await p.click('#quick');await p.waitForSelector('.folder:not(.startfile)');
 for(let i=0;i<5;i++){await answer(p,true);await p.click('#next');await p.waitForTimeout(250);await p.keyboard.press('Escape');}
 await p.click('#again');await p.waitForSelector('.folder:not(.startfile)');ok('play again never repeats the same daily',await p.evaluate(()=>S.mode==='classic'));await p.context().close();}
await b.close();})();
