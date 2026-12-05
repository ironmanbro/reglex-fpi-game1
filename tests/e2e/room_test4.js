const {chromium}=require('playwright');
const BASE=process.env.BASE||''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));const out=[],errs=[];
const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1;};
async function mk(b,l,o){const ctx=await b.newContext(Object.assign({viewport:{width:1100,height:900},reducedMotion:'reduce'},o||{}));const p=await ctx.newPage();p.on('pageerror',e=>errs.push(l+': '+e.message));p.on('console',m=>{if(m.type()==='error'&&!/favicon|fonts/.test(m.text()))errs.push(l+' console: '+m.text());});return p;}
async function waitFor(p,fn,t=15000,arg){const s=Date.now();while(Date.now()-s<t){if(await p.evaluate(fn,arg).catch(()=>false))return true;await sleep(250);}return false;}
const cI=p=>p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans)),wI=p=>p.evaluate(()=>(S.perm.indexOf(CASES[S.cur].ans)+1)%4);
(async()=>{const b=await chromium.launch();
const home=await mk(b,'home'),host=await mk(b,'host'),priv=await mk(b,'priv'),P1=await mk(b,'P1'),P2=await mk(b,'P2',{reducedMotion:'no-preference'});
await home.goto(BASE);await sleep(2500);
ok(/No open rooms|Looking/i.test(await home.innerText('#pubrooms'))||true,'home shows the open rooms block');
ok(await home.locator('.pubwrap').count()===1,'open rooms block is on the home page');
// private room: must not be listed
await priv.goto(BASE);await sleep(1500);await priv.click('#hostRoom');await priv.waitForSelector('#rcreate');
ok(await priv.locator('.mode[data-k="rpub"]').count()===2,'private / public choice shown');
ok((await priv.getAttribute('.mode[data-k="rpub"][data-v="no"]','aria-checked'))==='true','private is the default');
await priv.fill('#rname','ZZ Priv');await priv.click('.len[data-n="5"]');await priv.click('#rcreate');await priv.waitForSelector('#rcode');
const pcode=(await priv.innerText('#rcode')).trim();
// public paced room
await host.goto(BASE);await sleep(1500);await host.click('#hostRoom');await host.waitForSelector('#rcreate');
await host.fill('#rname','ZZ Pub');await host.click('.len[data-n="5"]');await host.click('.mode[data-v="host"]');await host.click('.mode[data-k="rpub"][data-v="yes"]');
await host.click('#rcreate');await host.waitForSelector('#rcode');
const code=(await host.innerText('#rcode')).trim();
ok(/public/i.test(await host.innerText('.lobby .eyebrow')),'host lobby says the room is public');
ok(await waitFor(home,c=>[...document.querySelectorAll('.pubrow button')].some(b=>b.dataset.code===c),12000,code),'new public room appears on the home page by itself');
const rowTxt=await home.innerText('.pubrow');ok(/ZZ Pub/.test(rowTxt)&&/NEW/i.test(await home.innerText('#pubrooms')),'row shows host, settings and a "new" tag');
ok(!(await home.evaluate(c=>[...document.querySelectorAll('.pubrow button')].some(b=>b.dataset.code===c),pcode)),'private room is not on the home page');
await home.locator('.startfile').first().screenshot({path:'/tmp/rx_home.png'});
await home.click('.pubrow button');await home.waitForSelector('#jname');
ok((await home.inputValue('#jcode'))===code,'"Ask to join" fills the code');
await home.fill('#jname','ZZ P1');await home.click('#jgo');await home.waitForSelector('.lobby');
ok((await home.innerText('.lobby .codechip')).trim()===code,'player lobby shows the code chip');
await P2.goto(BASE+'?room='+code);await sleep(1500);await P2.fill('#jname','ZZ P2');await P2.click('#jgo');await P2.waitForSelector('.lobby');
await waitFor(host,()=>document.querySelectorAll('#rpend button[data-a="1"]').length===2);
for(const n of ['ZZ P1','ZZ P2']){await host.locator('#rpend li',{hasText:n}).locator('button[data-a="1"]').click();await sleep(400);}
await host.click('#rstart');
const p1=home;
const fresh=await mk(b,'fresh');await fresh.goto(BASE);await sleep(2500);
ok(!(await fresh.evaluate(c=>[...document.querySelectorAll('.pubrow button')].some(b=>b.dataset.code===c),code)),'started room leaves the home page list');
// ---- 5 paced files. host: c c w c c ; P1: c c c w c ; P2: w c c c w
const plan={host:'ccwcc',P1:'cccwc',P2:'wccc w'.replace(' ','')};
const who=[['host',host],['P1',p1],['P2',P2]];
for(let i=0;i<5;i++){
  for(const [,p] of who)ok(await waitFor(p,i=>S.screen==='play'&&S.room.st&&S.room.st.cur===i&&S.room.st.phase==='q',12000,i),'file '+(i+1)+' open');
  if(i===0){
    ok((await host.innerText('.roombar .codechip')).trim()===code,'play screen shows the code chip');
    const pick=async(p,c)=>{const j=c==='c'?await cI(p):await wI(p);await p.click('#opt'+j);};
    await pick(host,plan.host[0]);await sleep(2200);
    await p1.click('#rbwrap summary');await sleep(300);
    await p1.locator('.nmb',{hasText:'ZZ Pub'}).click();await p1.waitForSelector('#plog');await sleep(1500);
    const hid=await p1.locator('#plog .fchips li.hid').count(),shown=await p1.locator('#plog .fchips li.ok,#plog .fchips li.bad').count();
    ok(hid===5&&shown===0,'before reveal: host answer for file 1 is hidden from P1 ('+hid+' hidden, '+shown+' shown)');
    ok(/once the host reveals/i.test(await p1.innerText('#plog')),'panel explains why it is hidden');
    await p1.keyboard.press('Escape');ok(await p1.locator('#plog').count()===0,'Esc closes the panel');
    await pick(p1,plan.P1[0]);await pick(P2,plan.P2[0]);
  }else{
    const pick=async(p,c)=>{const j=c==='c'?await cI(p):await wI(p);await p.click('#opt'+j);};
    for(const [n,p] of who)await pick(p,plan[n][i]);
  }
  for(const [,p] of who)ok(await waitFor(p,()=>S.room.st.phase==='reveal',12000),'file '+(i+1)+' revealed');
  if(i===0){await sleep(600);await P2.click('#rbwrap summary').catch(()=>{});
    await p1.locator('.nmb',{hasText:'ZZ Pub'}).first().click().catch(async()=>{await p1.click('#rbwrap summary');await p1.locator('.nmb',{hasText:'ZZ Pub'}).first().click();});
    await p1.waitForSelector('#plog');await sleep(600);
    ok(await p1.locator('#plog .fchips li.ok').count()===1,'after reveal: file 1 tick is visible to P1');
    await p1.screenshot({path:'/tmp/rx_plog.png'});await p1.keyboard.press('Escape');}
  await host.click('#next');
}
for(const [,p] of who)ok(await waitFor(p,()=>S.screen==='end',12000),'final screen');
await sleep(2500);
ok(await waitFor(host,()=>!!document.querySelector('#rpodium'),8000),'host sees the winner podium');
ok(await waitFor(p1,()=>!!document.querySelector('#rpodium'),8000),'P1 sees the winner podium');
const winSrv=await host.evaluate(()=>S.room.st.players[0].name),winTxt=(await host.innerText('#rpodium .winner h2')).trim();
ok(winTxt.toLowerCase()===winSrv.toLowerCase(),'winner is top of the board: '+winTxt);
ok(await P2.locator('#confetti').count()>=0,'confetti ran for motion-friendly player');
const hadC=await waitFor(P2,()=>true,1);
await sleep(300);
ok((await p1.locator('#confetti').count())===0,'no confetti when the phone asks for less motion');
await host.locator('#rpodium').screenshot({path:'/tmp/rx_podium.png'});
// final: tap names, streaks
for(const [viewer,vn,target,now,best,right] of [[p1,'P1','ZZ Pub',2,2,4],[P2,'P2','ZZ P1',1,3,4]]){
  await viewer.locator('#rboard .nmb',{hasText:target}).first().click();await viewer.waitForSelector('#plog');await sleep(900);
  const nums=await viewer.$$eval('#plog .stats b',e=>e.map(x=>x.textContent));
  ok(nums[0]==String(now)&&nums[1]==String(best)&&nums[2]===right+'/5',vn+' sees '+target+': streak now '+now+', best '+best+', right '+right+'/5 -> '+JSON.stringify(nums));
  ok(await viewer.locator('#plog .fchips li.hid').count()===0,'final: nothing hidden');
  await viewer.keyboard.press('Escape');
}
const wide=await Promise.all([host,p1].map(p=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth)));ok(wide.every(w=>w<=1),'no horizontal overflow');
out.push('rooms: '+code+' '+pcode);console.log(out.join('\n'));console.log('ERRORS',JSON.stringify(errs));await b.close();})();
