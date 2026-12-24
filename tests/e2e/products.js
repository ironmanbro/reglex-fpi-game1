/* Seven product cards, product pages, easy first round, room chapter cap. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x!==undefined&&x!==''?'  ['+x+']':''));
const open=async(url,vp)=>{const c=await b.newContext({viewport:vp||{width:1280,height:800},permissions:['clipboard-read','clipboard-write']});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
  await p.goto(BASE+(url||'/'));await p.waitForSelector('#quick,#prodPlay,#prodBack');await p.evaluate(()=>BANK.ready);await p.waitForTimeout(100);return p;};
const playing=p=>p.waitForSelector('.folder:not(.startfile)');
const finish=async p=>{const n=await p.evaluate(()=>S.len);const seen=[];
  for(let i=0;i<n;i++){seen.push(await p.evaluate(()=>({ref:CASES[S.cur].ref,d:CASES[S.cur].d,ch:CASES[S.cur].ch})));await p.evaluate(()=>pick(S.perm.indexOf(CASES[S.cur].ans)));await p.click('#next');}
  await p.waitForSelector('.report');await p.waitForTimeout(500);await p.evaluate(()=>{const r=document.getElementById('ruok');if(r)r.click();});return seen;};

/* the bank */
{const p=await open();const n=await p.evaluate(()=>Object.fromEntries(PRODUCTS.map(x=>[x.k,CASES.filter(c=>inArea(c,'P:'+x.k)).length])));
 ok('files per product',Object.keys(n).length>=8&&['FPI','FDI','FVCI','MF','AIF','PMS','IPO','ROUTE'].every(k=>n[k]>=200),JSON.stringify(n));
 ok('every file belongs to a product or is general custody',await p.evaluate(()=>CASES.every(c=>c.ch==='CUS'||PRODUCTS.some(x=>inArea(c,'P:'+x.k)))));
 ok('withdrawn debt rules are gone',await p.evaluate(()=>!CASES.some(c=>/^INV\/D(FL|BT)/.test(c.ref)&&/prevalent corporate debt limit|reckoned as investments in corporate debt|domestic investor or/.test(JSON.stringify(c)))));
/* home */
 ok('main button is unchanged',/today's 5 files/.test(await p.textContent('#quick')));
 const g=await p.$$eval('.prodgrp',e=>e.map(x=>[x.querySelector('.lab').textContent,[...x.querySelectorAll('[data-prod]')].map(y=>y.dataset.prod).join()]));
 ok('two groups, seven cards',JSON.stringify(g)===JSON.stringify([['Foreign money','FPI,FDI,FVCI'],['Indian money','MF,AIF,PMS,IPO']]),JSON.stringify(g));
 const w=await p.$('[data-prod=ROUTE]');ok('which-route card sits after the products',w&&/Which route/.test(await w.textContent())&&await p.evaluate(()=>!document.querySelector('.prodgrp [data-prod=ROUTE]')));
/* page */
 await p.click('[data-prod=MF]');await p.waitForSelector('#prodPlay');
 ok('product page: what it is, who does what, progress, play',await p.evaluate(()=>document.querySelectorAll('.flow li').length>=4&&/0 of \d+ cleared/.test(document.querySelector('.product').textContent)&&/5 easy files/.test(document.querySelector('.product').textContent)));
 ok('focus moves to the heading',await p.evaluate(()=>document.activeElement.id==='prodT'));
 await p.click('#prodShare');ok('share link',/\?product=mf$/.test(await p.evaluate(()=>navigator.clipboard.readText())));
 await p.click('#prodBack');ok('back to home',await p.isVisible('#quick'));
/* first round easy, second normal */
 await p.click('[data-prod=MF]');await p.click('#prodPlay');await playing(p);let s=await finish(p);
 ok('first round: five easy mutual fund files',s.length===5&&s.every(x=>x.d===1&&(x.ch==='MF'||/^DOM\/MFC/.test(x.ref))),JSON.stringify(s));
 ok('end screen offers the product again',/Mutual funds/.test(await p.textContent('#prodAgain')));
 await p.click('#prodAgain');await playing(p);ok('next round is longer and not all easy',await p.evaluate(()=>S.len===10&&!S.easy&&S.chOnly==='P:MF'));
 await p.click('#homeBtn');await p.evaluate(()=>{const d=document.querySelector('[data-choice=leave],[data-choice=discard],#dlg [data-choice]');if(d)d.click();});
 await p.waitForSelector('#quick');ok('home card shows progress',/5\/\d+/.test(await p.textContent('[data-prod=MF]')),await p.textContent('[data-prod=MF]'));
 ok('no page errors',!p.errs.length,p.errs.join());await p.context().close();}
/* links */
for(const [k,re] of [['ipo',/Initial public/],['fvci',/venture/i],['fdi',/direct investment/i]]){const p=await open('/?product='+k);ok('link opens '+k,re.test(await p.textContent('#prodT')));await p.click('#prodPlay');await playing(p);
 const s=await finish(p);ok(k+' first round has five files of its own',s.length===5&&new Set(s.map(x=>x.ref)).size===5&&await p.evaluate(()=>S.hist.every(h=>inArea(CASES[h.k],S.chOnly))));await p.context().close();}
{const p=await open('/?product=route');ok('link opens the which-route round',/Which route/.test(await p.textContent('#prodT'))&&await p.evaluate(()=>['FPI','FDI','FVCI'].every(k=>document.querySelector('.flow').textContent.includes(k))));await p.click('#prodPlay');await playing(p);
 const s=await finish(p);ok('which-route first round: five easy files',s.length===5&&s.every(x=>x.d===1&&(x.ch==='RTE'||/^(FDI|MON)/.test(x.ref))),JSON.stringify(s));ok('end button reads well',(await p.textContent('#prodAgain'))==='Another route round',await p.textContent('#prodAgain'));await p.context().close();}
{const p=await open('/?product=fdi');ok('FDI page says new rules are only a draft',/draft/.test(await p.textContent('.prodnews')));await p.context().close();}
/* PMS: playable now, and every file says from when its rules apply, until they do */
{const p=await open('/?product=pms');ok('PMS page says the rules start on 1 April 2027',/1 April 2027/.test(await p.textContent('.prodnews')));ok('PMS has at least 200 files',await p.evaluate(()=>CASES.filter(c=>inArea(c,'P:PMS')).length)>=200);
 await p.click('#prodPlay');await playing(p);const r=await p.evaluate(()=>{const n=k=>{const d=document.createElement('div');d.innerHTML=folderHTML(CASES.find(k),null,[],false);return !!d.querySelector('.newrule');};
  const real=Date.now,a=n(c=>c.ch==='PMS'),b=n(c=>c.ch==='MF');Date.now=()=>Date.parse('2027-03-31T18:29:00Z');const x=n(c=>c.ch==='PMS');Date.now=()=>Date.parse('2027-03-31T18:31:00Z');const y=n(c=>c.ch==='PMS');Date.now=real;return [a,b,x,y].join();});
 ok('label on PMS files only, gone at midnight India time on 1 April',r==='true,false,true,false',r);
 ok('no label on the case whose answer is the 2020 rules',await p.evaluate(()=>{const d=document.createElement('div');d.innerHTML=folderHTML(CASES.find(c=>c.ref==='PMS/DAT/034'),null,[],false);return !d.querySelector('.newrule');}));
 const s=await finish(p);ok('PMS first round: five easy files',s.length===5&&s.every(x=>x.d===1&&(x.ch==='PMS'||x.ref==='DOM/PMS/871')),JSON.stringify(s));await p.context().close();}
{const p=await open('/?product=%3Cb%3E');ok('an unknown product is ignored',await p.isVisible('#quick')&&!p.errs.length);await p.context().close();}
/* product head round: only the new styles, never easy ones, the second file on the same rule as the first where there is one */
for(const k of ['route','pms']){const p=await open('/?product='+k);await p.click('#prodHard');await playing(p);
 ok(k+' hard round: the file says how it is built',/Twin file|Close call|Do the sum|Find the error|Pick the route/.test(await p.textContent('.kindline')));
 const r=await p.evaluate(()=>{pauseRound();S.screen='intro';render();return resumeRound()+S.expert;});ok(k+' hard round survives a pause',r==='oktrue',r);
 const s=await p.evaluate(()=>{const o=[];S.len=10;while(S.used.length<10){draw();o.push(S.pair);}return {u:S.used.map(i=>CASES[i]).map(c=>[!!c.kind,c.d,c.cite,inArea(c,S.chOnly)]),pairs:o};});
 ok(k+' hard round: every file is in the product, styled and not easy',new Set(s.u.map(String)).size>1&&s.u.every(x=>x[0]&&x[1]>1&&x[3]),JSON.stringify(s));
 /* a single round can have no pair by chance (about 1 in 12 on PMS), so look across twelve rounds; every marked pair must be a real one */
 const m=await p.evaluate(()=>{const o=[];for(let n=0;n<12;n++){S.used=[];draw();const pairs=[];while(S.used.length<10){draw();pairs.push(S.pair);}o.push({c:S.used.map(i=>CASES[i].cite),pairs});}return o;});
 ok(k+' hard round: a file marked as a pair shares its rule with the one before',[{c:s.u.map(x=>x[2]),pairs:s.pairs},...m].every(r=>r.pairs.every((q,i)=>!q||r.c[i+1]===r.c[i])),JSON.stringify(m));
 ok(k+' hard round: pairs do turn up',m.some(r=>r.pairs.some(Boolean)),JSON.stringify(m.map(r=>r.pairs)));
 ok(k+' hard round does not use up the easy first round',await p.evaluate(()=>!prodPlayed()[prodOf(S.chOnly).k])&&!p.errs.length,p.errs.join());await p.context().close();}
/* labels: 2026 rules are flagged wherever they appear, the 2025 Master Circular is not */
{const p=await open('/?product=pms');await p.click('#prodPlay');await playing(p);const r=await p.evaluate(()=>{const n=f=>CASES.filter(f).map(c=>!!newRules(c));return [n(c=>c.ch==='PMS'&&/^PMS Master Circular/.test(c.cite)),n(c=>c.ch==='RTE'&&/^PMS Regs 2026/.test(c.cite))].map(a=>a.length+':'+a.filter(Boolean).length);});
 ok('rules in force now carry no start date, new ones do',/^[1-9]\d*:0$/.test(r[0])&&r[1].split(':')[0]===r[1].split(':')[1]&&r[1]!=='0:0',r.join());await p.context().close();}
/* pause and continue keeps the product */
{const p=await open('/?product=aif');await p.click('#prodPlay');await playing(p);const r=await p.evaluate(()=>{pauseRound();S.screen='intro';render();return resumeRound()+S.chOnly+S.easy;});ok('a saved product round comes back',r==='okP:AIFtrue',r);await p.context().close();}
/* rooms: the database takes up to eight codes, or all */
{const p=await open();await p.click('#hostRoom');await p.click('#rall');const n=await p.evaluate(()=>Object.keys(CH).length);
 for(let i=0;i<9;i++)await p.evaluate(i=>document.querySelectorAll('[data-ch]')[i].click(),i);
 ok('nine of '+n+' chapters is refused in plain words',/8/.test(await p.textContent('#rav'))&&await p.isDisabled('#rcreate'),await p.textContent('#rav'));
 await p.evaluate(()=>document.querySelectorAll('[data-ch]')[0].click());ok('eight is fine',!await p.isDisabled('#rcreate'));await p.context().close();}
/* phone */
{const p=await open('/',{width:375,height:740});ok('phone: no sideways scroll, big enough cards',await p.evaluate(()=>document.documentElement.scrollWidth<=375&&[...document.querySelectorAll('[data-prod]')].every(e=>e.getBoundingClientRect().height>=44)));
 await p.click('[data-prod=FPI]');await p.waitForSelector('#prodPlay');ok('phone: product page fits, play is on the first screen',await p.evaluate(()=>document.documentElement.scrollWidth<=375&&document.getElementById('prodPlay').getBoundingClientRect().bottom<740));await p.context().close();}
await b.close();})();
