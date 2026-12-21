/* Pause and resume a round, Home button, bookmarks. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const open=async(vp,url,opt)=>{const c=await b.newContext(Object.assign({viewport:vp||{width:1280,height:800}},opt||{}));
  await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
  await p.goto(BASE+(url||'/'));await p.waitForSelector('#go');await p.evaluate(()=>BANK.ready);return p;};
const reload=async p=>{await p.reload();await p.waitForSelector('#go');await p.evaluate(()=>BANK.ready);};
const start=async(p,mode)=>{await p.fill('#name','Test');if(mode)await p.click('[data-m='+mode+']');await p.click('#go');await p.waitForSelector('.folder');await p.waitForTimeout(300);};
const answer=async(p,right)=>{const j=await p.evaluate(r=>{const a=S.perm.indexOf(CASES[S.cur].ans);return r?a:(a+1)%4;},right);await p.click('#opt'+j);await p.waitForTimeout(350);};
const nextFile=async p=>{await p.click('#next');await p.waitForTimeout(300);};
const play3=async p=>{await answer(p,true);await nextFile(p);await answer(p,true);await nextFile(p);await answer(p,false);await nextFile(p);};
const snap=p=>p.evaluate(()=>({score:S.score,streak:S.streak,n:S.hist.length,ref:CASES[S.cur].ref}));

// ---- Task 1: engine
let p=await open();await start(p);await play3(p);
const before=await snap(p);
ok('pauseRound stores the round',await p.evaluate(()=>typeof pauseRound==='function'&&pauseRound()===true));
ok('pausedGet reports files answered',await p.evaluate(()=>typeof pausedGet==='function'&&!!pausedGet()&&pausedGet().done===3));
await reload(p);
ok('resume returns ok',await p.evaluate(()=>typeof resumeRound==='function'&&resumeRound()==='ok'));
await p.waitForSelector('.folder');
const after=await snap(p);
ok('round trip keeps score, streak, answers and file',JSON.stringify(before)===JSON.stringify(after),JSON.stringify([before,after]));
ok('slot is cleared after resume',await p.evaluate(()=>pausedGet()===null));

p=await open();await start(p);await answer(p,true);await nextFile(p);
await p.click('#ll5050');await p.waitForTimeout(200);
const q0=await p.evaluate(()=>({perm:S.perm.slice(),hide:S.hide.slice(),ll:S.ll.f}));
await p.evaluate(()=>pauseRound());await reload(p);await p.evaluate(()=>resumeRound());await p.waitForSelector('.folder');
const q1=await p.evaluate(()=>({perm:S.perm.slice(),hide:S.hide.slice(),ll:S.ll.f,f5:S.f5}));
ok('unanswered question keeps its option order and 50/50',JSON.stringify([q0.perm,q0.hide,q0.ll])===JSON.stringify([q1.perm,q1.hide,q1.ll])&&q1.f5===true,JSON.stringify([q0,q1]));

p=await open();await start(p);await answer(p,true);await nextFile(p);await answer(p,false);
await p.evaluate(()=>pauseRound());await reload(p);await p.evaluate(()=>resumeRound());await p.waitForSelector('.debrief');
ok('answered question resumes on its debrief',await p.isVisible('.debrief'));
await nextFile(p);
ok('Next file continues after resume',await p.evaluate(()=>S.hist.length===2&&S.picked===null&&S.used.length===3));

p=await open();await start(p,'blitz');
await p.evaluate(()=>{S.deadline=Date.now()+20000;pauseRound();});await p.waitForTimeout(1500);await reload(p);
await p.evaluate(()=>resumeRound());await p.waitForSelector('.folder');
const left=await p.evaluate(()=>S.deadline-Date.now());
ok('blitz time left is kept',Math.abs(left-20000)<900,left);

p=await open();await start(p,'daily');const dl=await p.evaluate(()=>S.daily.list.map(k=>CASES[k].ref));
await p.evaluate(()=>pauseRound());await reload(p);await p.evaluate(()=>resumeRound());await p.waitForSelector('.folder');
ok('daily plan survives',JSON.stringify(await p.evaluate(()=>S.daily.list.map(k=>CASES[k].ref)))===JSON.stringify(dl)&&await p.evaluate(()=>S.mode==='daily'));
p=await open({width:1280,height:800},'/?ch=abcd12&by=Sam&s=500&c=6');await start(p);const cl=await p.evaluate(()=>S.daily.list.map(k=>CASES[k].ref));
await p.evaluate(()=>pauseRound());await reload(p);await p.evaluate(()=>resumeRound());await p.waitForSelector('.folder');
ok('challenge plan survives',JSON.stringify(await p.evaluate(()=>S.daily.list.map(k=>CASES[k].ref)))===JSON.stringify(cl)&&await p.evaluate(()=>S.mode==='challenge'&&!!S.chIn));

p=await open();await start(p);await answer(p,true);
await p.evaluate(()=>{pauseRound();const s=JSON.parse(localStorage.getItem('cdl-saved-round'));s.used[0]='ZZ/NONE/000';localStorage.setItem('cdl-saved-round',JSON.stringify(s));});
await reload(p);
ok('stale bank drops the round',await p.evaluate(()=>resumeRound()==='stale'&&pausedGet()===null));
ok('nothing saved resumes as none',await p.evaluate(()=>resumeRound()==='none'));

p=await open();await start(p);
ok('no saving in rooms',await p.evaluate(()=>{S.room={};const r=pauseRound();S.room=null;return r===false&&pausedGet()===null;}));
ok('no saving on the home screen',await p.evaluate(()=>{S.screen='intro';const r=pauseRound();S.screen='play';return r===false;}));
ok('storage failure returns false',await p.evaluate(()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(){throw new Error('full');};const r=pauseRound();Storage.prototype.setItem=o;return r===false;}));
ok('no page errors (engine)',p.errs.length===0,p.errs.join('|'));

// ---- Task 2: Home button and dialog
p=await open();await start(p);await answer(p,true);await nextFile(p);
ok('title is a Home button on the play screen',await p.isVisible('#homeBtn'));
await p.click('#homeBtn');await p.waitForSelector('#dlg');
ok('dialog offers save, leave and keep',await p.evaluate(()=>['save','leave','keep'].every(id=>!!document.querySelector('#dlg [data-choice='+id+']'))));
await p.click('#dlg [data-choice=keep]');await p.waitForTimeout(200);
ok('Keep playing leaves the round untouched',await p.evaluate(()=>S.screen==='play'&&S.hist.length===1&&!document.querySelector('#dlg')));
await p.click('#homeBtn');await p.waitForSelector('#dlg');await p.keyboard.press('Escape');await p.waitForTimeout(200);
ok('Escape keeps playing',await p.evaluate(()=>S.screen==='play'&&!document.querySelector('#dlg')));
await p.click('#homeBtn');await p.waitForSelector('#dlg');await p.click('#dlg [data-choice=leave]');await p.waitForTimeout(300);
ok('Leave without saving goes home and writes nothing',await p.evaluate(()=>S.screen==='intro'&&pausedGet()===null&&!document.querySelector('#dlg')));
p=await open();await start(p);await answer(p,true);await nextFile(p);await answer(p,false);
await p.click('#homeBtn');await p.waitForSelector('#dlg');await p.click('#dlg [data-choice=save]');await p.waitForTimeout(300);
ok('Save and go home stores the round',await p.evaluate(()=>S.screen==='intro'&&!!pausedGet()&&pausedGet().done===2));
p=await open();await start(p);await answer(p,true);
await p.evaluate(()=>{window.__o=Storage.prototype.setItem;Storage.prototype.setItem=function(){throw new Error('full');};});
await p.click('#homeBtn');await p.waitForSelector('#dlg');await p.click('#dlg [data-choice=save]');await p.waitForTimeout(300);
ok('save failure keeps you in the round',await p.evaluate(()=>S.screen==='play'&&!!document.querySelector('#dlgErr')&&!document.querySelector('#dlg [data-choice=save]')));
await p.click('#dlg [data-choice=keep]');await p.waitForTimeout(200);
ok('after a failed save the round is intact',await p.evaluate(()=>{Storage.prototype.setItem=window.__o;return S.screen==='play'&&S.hist.length===1;}));
p=await open();await start(p);
await p.evaluate(()=>{for(let i=0;i<S.len;i++){const j=S.perm.indexOf(CASES[S.cur].ans);pick(j);if(S.hist.length<S.len)next();}next();});await p.waitForTimeout(500);
ok('round reached the end screen',await p.evaluate(()=>S.screen==='end'));
await p.evaluate(()=>{const r=document.getElementById('rankup');if(r)r.hidden=true;});
await p.click('#homeBtn');await p.waitForTimeout(300);
ok('finished round goes home without a dialog',await p.evaluate(()=>S.screen==='intro'&&!document.querySelector('#dlg')));
await p.click('#homeBtn');await p.waitForTimeout(200);
ok('Home on the intro screen does nothing visible',await p.evaluate(()=>S.screen==='intro'&&!document.querySelector('#dlg')));
p=await open({width:390,height:844},'/',{isMobile:true,hasTouch:true});await start(p);
await p.click('#homeBtn');await p.waitForSelector('#dlg');
const dm=await p.evaluate(()=>({w:document.documentElement.scrollWidth,h:[...document.querySelectorAll('#dlg [data-choice]')].map(e=>e.getBoundingClientRect().height)}));
ok('dialog fits a 390px phone with 44px buttons',dm.w<=390&&dm.h.length>=3&&Math.min(...dm.h)>=44,JSON.stringify(dm));
ok('room play asks to confirm leaving',await p.evaluate(async()=>{await new Promise(r=>setTimeout(r,50));document.querySelector('#dlg [data-choice=keep]').click();S.room={code:'X'};S.screen='roomconsole';let ids;setTimeout(()=>{ids=[...document.querySelectorAll('#dlg [data-choice]')].map(e=>e.dataset.choice);document.querySelector('#dlg [data-choice=keep]').click();},60);await goHome();S.room=null;S.screen='play';return JSON.stringify(ids)==='["leave","keep"]';}));

// ---- Task 3: Continue card and replace-confirm
const pauseAt3=async(vp)=>{const q=await open(vp);await start(q);await play3(q);await q.evaluate(()=>pauseRound());await q.click('#homeBtn');await q.waitForSelector('#dlg');await q.click('#dlg [data-choice=leave]');await q.waitForTimeout(200);return q;};
p=await open();await start(p);await play3(p);await p.evaluate(()=>pauseRound());await p.evaluate(()=>{S.screen='intro';render();});await p.waitForTimeout(200);
ok('Continue card shows file 4 of 10',await p.evaluate(()=>{const r=document.querySelector('.resume');return !!r&&/File 4 of 10/.test(r.textContent);}));
const rb=await p.evaluate(()=>document.querySelector('#resumeGo').getBoundingClientRect().bottom);
ok('Continue button is visible without scrolling (laptop)',rb<=800,Math.round(rb));
await p.click('#resumeGo');await p.waitForSelector('.folder');await p.waitForTimeout(300);
ok('Continue brings the round back',await p.evaluate(()=>S.screen==='play'&&S.hist.length===3&&pausedGet()===null));
p=await open();await start(p);await play3(p);await p.evaluate(()=>{pauseRound();S.screen='intro';render();});await p.waitForTimeout(200);
await p.click('#resumeDrop');await p.waitForTimeout(200);
ok('Discard clears the saved round',await p.evaluate(()=>pausedGet()===null&&!document.querySelector('.resume')));
p=await open();await start(p);await play3(p);await p.evaluate(()=>{pauseRound();S.screen='intro';render();});await p.waitForTimeout(200);
await p.fill('#name','Test');await p.click('#go');await p.waitForSelector('#dlg');
ok('new round asks before replacing',await p.evaluate(()=>!!document.querySelector('#dlg [data-choice=replace]')&&!!document.querySelector('#dlg [data-choice=keep]')));
await p.click('#dlg [data-choice=keep]');await p.waitForTimeout(200);
ok('Keep leaves the saved round and stays home',await p.evaluate(()=>S.screen==='intro'&&pausedGet()!==null&&!document.querySelector('#dlg')));
await p.click('#go');await p.waitForSelector('#dlg');await p.keyboard.press('Escape');await p.waitForTimeout(200);
ok('Escape also keeps the saved round',await p.evaluate(()=>S.screen==='intro'&&pausedGet()!==null));
await p.click('#go');await p.waitForSelector('#dlg');await p.click('#dlg [data-choice=replace]');await p.waitForSelector('.folder');await p.waitForTimeout(300);
ok('Replace starts a fresh round and clears the slot',await p.evaluate(()=>S.screen==='play'&&S.hist.length===0&&pausedGet()===null));
p=await open();await start(p);await play3(p);await p.evaluate(()=>{pauseRound();const s=JSON.parse(localStorage.getItem('cdl-saved-round'));s.cur='ZZ/NONE/000';localStorage.setItem('cdl-saved-round',JSON.stringify(s));S.screen='intro';render();});await p.waitForTimeout(200);
await p.click('#resumeGo');await p.waitForTimeout(400);
ok('stale saved round shows the message and the card goes',await p.evaluate(()=>S.screen==='intro'&&/out of date/.test(document.querySelector('#nameErr').textContent)&&!document.querySelector('.resume')));
p=await open();
ok('fresh player sees no card',await p.evaluate(()=>!document.querySelector('.resume')));
await b.close();})();
