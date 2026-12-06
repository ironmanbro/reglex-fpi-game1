/* First-time guide: shown once to new visitors only, reopenable, accurate, usable on a small phone. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const fresh=async(vp,url,seed)=>{const c=await b.newContext({viewport:vp||{width:1000,height:800},isMobile:!!(vp&&vp.width<500),hasTouch:!!(vp&&vp.width<500)});
  await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
  const p=await c.newPage();p.viol=[];p.on('console',m=>{if(/Content Security/i.test(m.text()))p.viol.push(m.text().slice(0,100));});p.on('pageerror',e=>p.viol.push(e.message));
  if(seed)await p.addInitScript(seed);await p.goto(BASE+(url||'/'));await p.waitForSelector(/room=/.test(url||'')?'#game':'#go');return p;};
let p=await fresh();
await p.waitForSelector('#guide:not([hidden])',{timeout:4000}).catch(()=>{});
ok('new visitor sees the guide automatically',await p.isVisible('#guide'));
ok('starts at step 1 of 5, no Back button',/Step 1 of 5/.test(await p.textContent('#gstep'))&&!(await p.isVisible('#gback')));
const pts=await p.evaluate(()=>PTS);
let txt='';for(let i=0;i<4;i++){txt+=await p.textContent('#gbody');await p.click('#gnext');}
txt+=await p.textContent('#gbody');
ok('scoring text uses the real point values',[pts[1],pts[2],pts[3]].every(v=>txt.includes(String(v))),JSON.stringify(pts));
ok('last step says Start playing and hides Skip',/Start playing/.test(await p.textContent('#gnext'))&&!(await p.isVisible('#gskip')));
await p.click('#gback');ok('Back goes to step 4',/Step 4 of 5/.test(await p.textContent('#gstep')));
await p.click('#gnext');await p.click('#gnext');
ok('finishing closes it and remembers',!(await p.isVisible('#guide'))&&await p.evaluate(()=>localStorage.getItem('cdl-guide')==='1'));
await p.reload();await p.waitForSelector('#go');await p.waitForTimeout(1300);ok('does not show again after a reload',!(await p.isVisible('#guide')));
await p.click('footer summary');await p.click('footer [data-guide]');ok('footer link reopens it at step 1',await p.isVisible('#guide')&&/Step 1 of 5/.test(await p.textContent('#gstep')));
await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowRight');ok('arrow keys move between steps',/Step 3 of 5/.test(await p.textContent('#gstep')));
await p.keyboard.press('Escape');ok('Escape closes it',!(await p.isVisible('#guide')));
await p.click('.hero [data-guide]');ok('start-screen link reopens it',await p.isVisible('#guide'));
await p.click('#gskip');ok('Skip closes it',!(await p.isVisible('#guide')));
ok('no CSP violations or page errors',p.viol.length===0,JSON.stringify(p.viol));await p.context().close();
p=await fresh(null,'/',()=>{localStorage.setItem('cdl-name','Returning');});await p.waitForTimeout(1500);
ok('returning player (saved name) is not interrupted',!(await p.isVisible('#guide')));await p.context().close();
p=await fresh(null,'/?room=BCDFG');await p.waitForTimeout(1500);
ok('arriving through a room link is not interrupted',!(await p.isVisible('#guide')));await p.context().close();
// focus stays inside the dialog
p=await fresh();await p.waitForSelector('#guide:not([hidden])');
await p.keyboard.press('Tab');await p.keyboard.press('Tab');await p.keyboard.press('Tab');await p.keyboard.press('Tab');
ok('Tab keeps focus inside the guide',await p.evaluate(()=>document.getElementById('guide').contains(document.activeElement)));await p.context().close();
// small phone
for(const vp of [{width:360,height:640},{width:390,height:844}]){
  p=await fresh(vp);await p.waitForSelector('#guide:not([hidden])');let allVisible=true,minH=999,over=false;
  for(let i=0;i<5;i++){
    const r=await p.evaluate(()=>{const n=document.getElementById('gnext').getBoundingClientRect(),g=document.querySelector('.gin').getBoundingClientRect();return {nb:n.bottom,nh:n.height,vh:innerHeight,gb:g.bottom,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth};});
    if(r.nb>r.vh+1||r.nb<0)allVisible=false;minH=Math.min(minH,r.nh);if(r.sw>r.cw)over=true;
    if(i<4)await p.click('#gnext');}
  ok(vp.width+'px: Next button on screen at every step',allVisible);ok(vp.width+'px: buttons at least 44px tall',minH>=44,minH);ok(vp.width+'px: no sideways scroll',!over);
  await p.screenshot({path:require('os').tmpdir()+'/guide_'+vp.width+'.png'});await p.context().close();}
await b.close();})();
