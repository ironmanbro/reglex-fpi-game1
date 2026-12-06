/* LIVE: answered dots in a room, then a real host Rematch. Uses ZZ names; clean up after (see README). Needs LIVE_DB=1. */
const {chromium,devices}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));const errs=[];
const ok=(n,v,x)=>{console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));if(!v)process.exitCode=1;};
async function mk(b,label,opts){const c=await b.newContext(Object.assign({viewport:{width:390,height:844},reducedMotion:'reduce'},opts||{}));const p=await c.newPage();
  p.on('pageerror',e=>errs.push(label+': '+e.message));return p;}
async function waitFor(p,fn,t=15000){const s=Date.now();while(Date.now()-s<t){if(await p.evaluate(fn).catch(()=>false))return true;await sleep(250);}return false;}
(async()=>{const b=await chromium.launch();
const host=await mk(b,'host',devices['iPhone 13']),P1=await mk(b,'P1',devices['Pixel 7']);
await host.goto(BASE);await sleep(1500);await host.click('#hostRoom');await host.waitForSelector('#rcreate');
await host.click('.len[data-n="5"]');await host.click('.mode[data-k="rplay"][data-v="no"]');
await host.click('#rcreate');await host.waitForSelector('#rcode',{timeout:10000});
const code=(await host.innerText('#rcode')).trim();
ok('lobby has Share and WhatsApp for the real room',await host.isVisible('#rshare')&&/wa\.me\/\?text=/.test(await host.getAttribute('#rwa','href'))&&(await host.getAttribute('#rwa','href')).includes(code));
await P1.goto(BASE);await sleep(1200);await P1.click('#joinRoom');await P1.fill('#jcode',code);await P1.fill('#jname','ZZ Extra');await P1.click('#jgo');
await waitFor(host,()=>document.querySelectorAll('#rpend button[data-a="1"]').length===1);
await host.locator('#rpend li',{hasText:'ZZ Extra'}).locator('button[data-a="1"]').click();await sleep(600);
await host.click('#rstart');
ok('player is in the live round',await waitFor(P1,()=>S.screen==='play'&&S.room&&S.room.st&&S.room.st.status==='live',12000));
await sleep(2200);
const dots=await P1.evaluate(()=>{const e=document.getElementById('adots');return e?e.innerText+' | '+e.querySelectorAll('i.on').length+' lit of '+e.querySelectorAll('i').length:'none';});
ok('player sees the answered dots (own pace: finished count)',/0 of 1 finished/.test(dots),dots);
for(let i=0;i<5;i++){await waitFor(P1,()=>document.querySelector('.opt:not(:disabled)'),6000);const j=await P1.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));await P1.click('#opt'+j);await sleep(500);if(await P1.locator('#next').count())await P1.click('#next');await sleep(300);}
ok('room finishes',await waitFor(host,()=>S.room&&S.room.st&&S.room.st.status==='done',20000));
await sleep(1500);
ok('host sees Rematch',await host.isVisible('#rrem'));
await host.click('#rrem');
ok('rematch opens a new real room',await waitFor(host,()=>S.screen==='roomlobby'&&S.room&&S.room.role==='host',12000));
await sleep(1500);
const nc=(await host.innerText('#rcode').catch(()=>'')).trim();
ok('new room has a different code',/^[A-Z]{5}$/.test(nc)&&nc!==code,code+' -> '+nc);
const st=await host.evaluate(()=>({n:S.room.st&&S.room.st.n,paced:S.room.st&&S.room.st.paced,hp:S.room.st&&S.room.st.host_plays}));
ok('new room has the same settings',st.n===5&&st.paced===false&&st.hp===false,JSON.stringify(st));
ok('no page errors',errs.length===0,errs.join('|'));
await b.close();process.exit(process.exitCode||0);})();
