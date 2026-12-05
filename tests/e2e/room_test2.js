const {chromium,devices}=require('playwright');
const BASE=process.env.BASE||''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const out=[],errs=[];const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1;};
async function mk(b,label,opts){const ctx=await b.newContext(Object.assign({viewport:{width:1100,height:900},reducedMotion:'reduce'},opts||{}));const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push(label+': '+e.message));p.on('console',m=>{if(m.type()==='error'&&!/favicon|fonts/.test(m.text()))errs.push(label+' console: '+m.text());});return p;}
async function waitFor(p,fn,t=15000,arg){const s=Date.now();while(Date.now()-s<t){if(await p.evaluate(fn,arg).catch(()=>false))return true;await sleep(250);}return false;}
const cidx=p=>p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));
(async()=>{
const b=await chromium.launch();
const host=await mk(b,'host',devices['iPhone 13']),P1=await mk(b,'P1',devices['Pixel 7']),P2=await mk(b,'P2');
await host.goto(BASE);await sleep(1800);
await host.click('#hostRoom');await host.waitForSelector('#rcreate');
await host.click('.len[data-n="5"]');await host.click('.mode[data-v="blitz"]');await host.click('.mode[data-k="rplay"][data-v="no"]');
ok(await host.locator('#rname').count()===0,'host name field hidden when host only runs it');
await host.screenshot({path:'/tmp/rm_host_setup.png',fullPage:true});
await host.click('#rcreate');await host.waitForSelector('#rcode',{timeout:10000});
const code=(await host.innerText('#rcode')).trim();
await host.screenshot({path:'/tmp/rm_host_lobby.png',fullPage:true});
for(const [p,n] of [[P1,'ZZ P1'],[P2,'ZZ P2']]){await p.goto(BASE);await sleep(1500);await p.click('#joinRoom');await p.fill('#jcode',code.toLowerCase());await p.fill('#jname',n);await p.click('#jgo');await p.waitForSelector('.lobby',{timeout:8000});}
await waitFor(host,()=>document.querySelectorAll('#rpend button[data-a="1"]').length===2);
await host.screenshot({path:'/tmp/rm_host_pending.png',fullPage:true});
for(const n of ['ZZ P1','ZZ P2']){await host.locator('#rpend li',{hasText:n}).locator('button[data-a="1"]').click();await sleep(500);}
await host.click('#rstart');
ok(await waitFor(host,()=>S.screen==='roomconsole'&&S.room.st.status==='live',10000),'host-only console shown when live');
for(const p of [P1,P2])ok(await waitFor(p,()=>S.screen==='play'&&S.mode==='blitz'&&document.querySelector('#timer'),10000),'player in blitz room sees timer');
// late join refused
const L=await mk(b,'L');await L.goto(BASE+'?room='+code);await sleep(1500);await L.fill('#jname','ZZ Late');await L.click('#jgo');await sleep(1200);
ok(/already started/i.test(await L.innerText('#rmsg')),'late join refused with plain message');await L.context().close();
// P1 plays all correctly with a refresh at file 3; P2 times out file 1 then plays on
const play=async(p,n)=>{for(let i=0;i<n;i++){await waitFor(p,()=>document.querySelector('.opt:not(:disabled)'),6000);const j=await cidx(p);await p.click('#opt'+j);await sleep(400);if(await p.locator('#next').count())await p.click('#next');await sleep(300);}};
await play(P1,2);
await P1.reload();await sleep(2500);
ok(await waitFor(P1,()=>S.screen==='play'&&S.hist.length===2&&S.used.length===3,10000),'self-paced refresh: restored at file 3');
// P2: force a timeout on file 1
await waitFor(P2,()=>document.querySelector('.opt:not(:disabled)'),6000);
await P2.evaluate(()=>{S.deadline=Date.now()+300});await sleep(1500);
ok(/time ran out/i.test(await P2.innerText('.debrief h3')),'blitz timeout escalates file 1 for P2');
await P2.click('#next');await sleep(300);
const hostMid=await host.innerText('#rboard');ok(/ZZ P1/.test(hostMid)&&/ZZ P2/.test(hostMid),'host-only console shows live board');
await host.screenshot({path:'/tmp/rm_host_console.png',fullPage:true});
await play(P1,3);await play(P2,4);
for(const p of [P1,P2])ok(await waitFor(p,()=>S.screen==='end',10000),'player reaches final board');
await sleep(2000);
ok(await waitFor(host,()=>S.room.st.status==='done',8000),'room marked done when all finished');
const srv=await host.evaluate(()=>S.room.st.players.map(p=>[p.name,p.score,p.answered]));
const loc=[await P1.evaluate(()=>S.score),await P2.evaluate(()=>S.score)];
ok(srv.find(x=>x[0]==='ZZ P1')[1]===loc[0]&&srv.find(x=>x[0]==='ZZ P2')[1]===loc[1],'scores match server '+JSON.stringify(srv));
ok(srv.find(x=>x[0]==='ZZ P2')[1]<srv.find(x=>x[0]==='ZZ P1')[1],'timed-out player ranks below perfect player');
for(const [p,n] of [[host,'host'],[P1,'P1']]){ok((await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth))<=1,n+': no horizontal overflow at end');}
await P1.screenshot({path:'/tmp/rm_p1_end.png',fullPage:true});
await host.screenshot({path:'/tmp/rm_host_final.png',fullPage:true});
// leaving clears state
await P2.click('#rexit');await sleep(600);ok(await P2.evaluate(()=>S.screen==='intro'&&!S.room&&!localStorage.getItem('cdl-room')),'leave room returns to start and clears saved room');
out.push('room: '+code);console.log(out.join('\n'));console.log('ERRORS',JSON.stringify(errs));await b.close();
})();
