/* Reading and tapping: nothing under 12px, main controls at least 44px, answers on the first screen, no emoji used as icons. */
const {chromium}=require('playwright');const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(v||x===undefined?'':' -> '+JSON.stringify(x)));
(async()=>{const b=await chromium.launch(),errs=[];
const open=async(w,h)=>{const c=await b.newContext({viewport:{width:w,height:h},isMobile:w<600,hasTouch:w<600,reducedMotion:'reduce'});await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
 await c.addInitScript(()=>localStorage.setItem('cdl-guide','1'));const p=await c.newPage();p.setDefaultTimeout(8000);p.on('pageerror',e=>errs.push(e.message));await p.goto(BASE+'/');await p.evaluate(()=>BANK.ready);await p.waitForTimeout(250);return p;};
const small=p=>p.evaluate(()=>{const out=new Set(),w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!n.data.trim()||!e.checkVisibility()||e.closest('script,style'))continue;const f=parseFloat(getComputedStyle(e).fontSize);if(f<12)out.add(f+' '+n.data.trim().slice(0,30));}return [...out];});
await Promise.all([[375,812],[1280,800]].map(async([w,h])=>{const p=await open(w,h),bad=[],see=async n=>{const s=await small(p);if(s.length)bad.push([n,s]);};
 await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));await see('home');
 for(const t of ['learn','progress']){await p.click('#tab-'+t);await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));await see(t);
  ok(w+' '+t+' tab opens at its own content',await p.evaluate(()=>!document.querySelector('.hero h2.herotop').checkVisibility()));}
 ok(w+' a new player can start from Progress',await p.isVisible('#firstGo'));
 ok(w+' badges are drawn, not emoji',await p.evaluate(()=>document.querySelectorAll('.bgrid svg.ic').length>=12&&!/\p{Extended_Pictographic}/u.test(document.querySelector('.bgrid').textContent)));
 ok(w+' footer links are easy to tap',await p.evaluate(()=>[...document.querySelectorAll('footer summary,footer .by a')].every(e=>e.getBoundingClientRect().height>=43.5)));
 await p.click('#firstGo');await p.waitForSelector('#opt3');await see('play');
 ok(w+' play tools use drawn icons',await p.evaluate(()=>!!document.querySelector('#openBook svg')&&!!document.querySelector('.sndbtn svg')));
 await p.click('#opt0');await p.waitForTimeout(300);
 ok(w+' the right answer has a mark as well as a colour',await p.evaluate(()=>/2713|✓/.test(getComputedStyle(document.querySelector('.opt.right>span:last-child'),'::after').content)));
 await see('answered');ok(w+' no text under 12px',!bad.length,bad);await p.context().close();}));
await Promise.all([[375,812,10],[390,844,10],[360,740,25]].map(async([w,h,max])=>{const p=await open(w,h);await p.evaluate(()=>{S.mode='classic';begin();});
 const cut=await p.evaluate(()=>{let n=0;for(let i=0;i<100;i++){S.cur=Math.floor(i*CASES.length/100);S.used=[S.cur];S.lastShown=S.cur;S.hintFile=-1;S.perm=[0,1,2,3];renderCase();if(document.getElementById('opt3').getBoundingClientRect().bottom>innerHeight)n++;}return n;});
 ok(w+'x'+h+' all four answers on the first screen for most files',cut<=max,cut+'%');await p.context().close();}));
{const p=await open(375,812);const v=()=>p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--smoke').trim());const x=await v();await p.emulateMedia({contrast:'more'});ok('more contrast when the device asks for it',x!==await v());
 await p.emulateMedia({contrast:'no-preference'});await p.click('#hostRoom');ok('the room page keeps the name of its button',await p.evaluate(()=>[...document.querySelectorAll('#game h2')].some(h=>h.textContent==='Host a room')));await p.context().close();}
{const p=await open(320,700);ok('no sideways scroll at 320px',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await p.context().close();}
ok('no page errors',!errs.length,errs);await b.close();})().catch(e=>{console.log('FAIL crashed '+e.message);process.exit(1);});
