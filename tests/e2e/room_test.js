const {chromium,devices}=require('playwright');
const BASE=process.env.BASE||''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const out=[];const errs=[];
const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1;};
async function mk(b,label,opts){const ctx=await b.newContext(Object.assign({viewport:{width:1100,height:900},reducedMotion:'reduce'},opts||{}));const p=await ctx.newPage();
    p.on('response',async r=>{if(r.status()>=400&&/supabase/.test(r.url()))errs.push(label+' HTTP '+r.status()+' '+(await r.text()).slice(0,120));});p.on('pageerror',e=>errs.push(label+': '+e.message));p.on('console',m=>{if(m.type()==='error'&&!/favicon|fonts/.test(m.text()))errs.push(label+' console: '+m.text());});return p;}
const correctIdx=p=>p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));
const wrongIdx=p=>p.evaluate(()=>(S.perm.indexOf(CASES[S.cur].ans)+1)%4);
async function waitFor(p,fn,t=15000,arg){const s=Date.now();while(Date.now()-s<t){if(await p.evaluate(fn,arg).catch(()=>false))return true;await sleep(250);}return false;}
(async()=>{
const b=await chromium.launch();
const host=await mk(b,'host'),A=await mk(b,'A'),B=await mk(b,'B'),C=await mk(b,'C',devices['iPhone 13']);
await host.goto(BASE);await sleep(1800);
// ---- host sets up a paced 5-file room
await host.click('#hostRoom');await host.waitForSelector('#rcreate');
await host.fill('#rname','ZZ Host');await host.click('.len[data-n="5"]');await host.click('.mode[data-v="host"]');
await host.click('#rcreate');await host.waitForSelector('#rcode',{timeout:10000});
const code=(await host.innerText('#rcode')).trim();ok(/^[BCDFGHJKLMNPQRSTVWXZ]{5}$/.test(code),'room code made: '+code);
// ---- players join by link
for(const [p,n] of [[A,'ZZ A'],[B,'ZZ B'],[C,'ZZ C']]){await p.goto(BASE+'?room='+code);await sleep(1500);await p.waitForSelector('#jname');await p.fill('#jname',n);await p.click('#jgo');await p.waitForSelector('.lobby',{timeout:8000});}
ok(true,'3 players asked to join');
// duplicate name refused
const D=await mk(b,'D');await D.goto(BASE+'?room='+code);await sleep(1500);await D.fill('#jname','zz a');await D.click('#jgo');await sleep(1200);
ok((await D.innerText('#rmsg')).includes('already in the room'),'duplicate name refused with plain message');await D.context().close();
// host sees 3 pending, accepts A,B, rejects C
await waitFor(host,()=>document.querySelectorAll('#rpend button[data-a="1"]').length===3);
ok(await host.locator('#rpend button[data-a="1"]').count()===3,'host sees 3 pending');
const names=await host.$$eval('#rpend li span:first-child',e=>e.map(x=>x.textContent));
for(const n of ['ZZ A','ZZ B']){const li=host.locator('#rpend li',{hasText:n});await li.locator('button[data-a="1"]').click();await sleep(400);}
await host.locator('#rpend li',{hasText:'ZZ C'}).locator('button[data-a="0"]').click();
await sleep(2500);
ok(await waitFor(C,()=>/not this time/i.test(document.body.innerText),8000),'rejected player sees the rejection');
ok(await waitFor(A,()=>/you are in/i.test(document.body.innerText),8000),'accepted player sees "You are in"');
await host.click('#rstart');
// ---- play 5 paced files
const plan=[ {A:'c',B:'c',H:'c'},{A:'c',B:'w',H:'c'},{A:'c',B:'c',H:'w'},{A:'w',B:'c',H:'c'},{A:'c',B:'c',H:'c'} ];
for(let i=0;i<5;i++){
  for(const p of [host,A,B])ok(await waitFor(p,i=>S.screen==='play'&&S.room&&S.room.st&&S.room.st.cur===i&&S.room.st.phase==='q',12000,i),'file '+(i+1)+' open for all');
  if(i===0){const t1=await A.evaluate(()=>CASES[S.cur].ref),t2=await B.evaluate(()=>CASES[S.cur].ref),t3=await host.evaluate(()=>CASES[S.cur].ref);ok(t1===t2&&t2===t3,'same file for all: '+t1);
    const o1=await A.$$eval('.opt span',e=>e.map(x=>x.textContent).join('|')),o2=await B.$$eval('.opt span',e=>e.map(x=>x.textContent).join('|'));ok(o1===o2,'same option order for all');}
  if(i===2){await A.reload();await sleep(2500);ok(await waitFor(A,()=>S.screen==='play'&&S.hist.length===2&&S.room.st.cur===2,10000),'player refresh mid-room: restored at file 3 with 2 answers');}
  const pick=async(p,k)=>{const j=k==='c'?await correctIdx(p):await wrongIdx(p);await p.click('#opt'+j);};
  await pick(A,plan[i].A);
  if(i===0){await sleep(1800);const hold=await A.innerText('.debrief.wait h3').catch(()=>'');ok(/locked in/i.test(hold),'answered player is held (no answer shown)');
    const leak=await A.$$eval('.opt.right,.opt.wrong',e=>e.length);ok(leak===0,'no right/wrong colours leaked before reveal');}
  await pick(B,plan[i].B);
  if(i===0){await sleep(800);ok(await host.locator('#rrev').count()>0,'host has Reveal button before everyone answered');}
  await pick(host,plan[i].H);
  for(const p of [host,A,B])ok(await waitFor(p,()=>S.room.st.phase==='reveal'&&document.querySelector('.rreveal'),12000),'file '+(i+1)+' reveal shown');
  if(i===1){await sleep(500);await A.screenshot({path:'/tmp/rm_reveal_A.png',fullPage:true});await host.screenshot({path:'/tmp/rm_reveal_host.png',fullPage:true});}
  if(i===0){const txt=await A.innerText('.rreveal');ok(/Right:/.test(txt)&&/scoreboard/i.test(txt),'reveal panel lists who was right and the scoreboard');
    ok(await A.locator('#next').count()===0,'player has no Next button in host-paced');}
  await host.click('#next');
}
// ---- final board
for(const p of [host,A,B])ok(await waitFor(p,()=>S.screen==='end',12000),'final screen shown');
await sleep(1500);
const server=await host.evaluate(()=>S.room.st.players.map(p=>[p.name,p.score]));
const local=await Promise.all([[host,'ZZ Host'],[A,'ZZ A'],[B,'ZZ B']].map(async([p,n])=>[n,await p.evaluate(()=>S.score)]));
ok(local.every(([n,s])=>server.find(x=>x[0]===n)[1]===s),'local score == server board for every player '+JSON.stringify(local));
const boardTxt=await A.innerText('#rboard');ok(/ZZ Host/.test(boardTxt)&&/ZZ B/.test(boardTxt)&&!/ZZ C/.test(boardTxt),'final board lists accepted players only');
out.push('server board: '+JSON.stringify(server));
// overflow on phone
ok((await C.evaluate(()=>document.documentElement.scrollWidth-innerWidth))<=1,'phone: no horizontal overflow on reject screen');
await A.screenshot({path:'/tmp/room_final_A.png',fullPage:true});
// ---- cleanup this room
out.push('room code used: '+code);
console.log(out.join('\n'));console.log('ERRORS',JSON.stringify(errs));
await b.close();
})();
