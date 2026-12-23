/* axe-core accessibility scan of the main screens on a phone. Needs: npm i axe-core (AXE env = path to axe.min.js). */
const {chromium}=require('playwright');const fs=require('fs');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
const AXE=fs.readFileSync(process.env.AXE||require.resolve('axe-core/axe.min.js'),'utf8');
let FAILS=0;
(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
const p=await c.newPage();let bad=0;
const scan=async tag=>{await p.addScriptTag({content:AXE}).catch(()=>{});
 const r=await p.evaluate(()=>axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}));
 console.log('== '+tag+': '+r.violations.length+' issue types');
 for(const v of r.violations){console.log((v.impact==='critical'||v.impact==='serious'?'FAIL ':'WARN ')+v.id+' ('+v.impact+', '+v.nodes.length+') '+v.help);
  v.nodes.slice(0,3).forEach(n=>console.log('     '+n.target.join(' ')+'  '+(n.any[0]&&n.any[0].message||'').slice(0,110)));
  if(v.impact==='critical'||v.impact==='serious')FAILS++;}};
await p.goto(BASE+'/');await p.waitForSelector('#go');await p.waitForTimeout(1400);
await p.evaluate(()=>{const g=document.getElementById('guide');if(g&&!g.hidden)g.querySelector('#gskip')?.click();});
await scan('start screen');
await p.fill('#name','ZZ ax');await p.click('#go');await p.waitForTimeout(600);await scan('question');
await p.locator('.opts button, button.opt').first().click();await p.waitForTimeout(500);await scan('after answer');
await p.evaluate(()=>{try{finish()}catch(e){}});await p.waitForTimeout(800);await scan('end screen');
await p.goto(BASE+'/');await p.waitForSelector('#go');await p.waitForTimeout(500);
await p.evaluate(()=>{const b=document.getElementById('clogOpen');b&&b.click();});await p.waitForTimeout(300);await scan('change log open');
await p.evaluate(()=>{document.getElementById('clogbox').hidden=true;const g=document.querySelector('[data-guide]');g&&g.click();});await p.waitForTimeout(400);await scan('guide open');
await p.goto(BASE+'/');await p.waitForSelector('#go');await p.evaluate(()=>{localStorage.setItem('cdl-career','1400');const d=document.querySelector('.badges');d&&(d.open=true);});await p.reload();await p.waitForSelector('#go');await p.waitForTimeout(400);await p.evaluate(()=>{document.querySelector('#gskip')?.click();document.querySelector('.badges').open=true;});await scan('badges panel open');
await p.fill('#name','ZZ ax');await p.click('#go');await p.waitForTimeout(400);
for(let i=0;i<3;i++){const j=await p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));await p.click('#opt'+j);await p.waitForTimeout(150);if(i<2)await p.click('#next');await p.waitForTimeout(150);}
await p.evaluate(()=>finish());await p.waitForTimeout(900);await p.screenshot({path:'/tmp/ax/rankup.png'});await scan('rank-up screen');
await p.goto(BASE+'/');await p.waitForSelector('#go');await p.evaluate(()=>document.querySelector('#gskip')?.click());await p.fill('#name','ZZ ax');await p.click('#go');await p.waitForTimeout(400);await p.click('#ll5050');await p.waitForTimeout(200);await scan('50/50 used');
/* the extra modes */
await p.goto(BASE+'/');await p.evaluate(()=>BANK.ready);await p.waitForTimeout(300);await p.evaluate(()=>document.querySelector('#gskip')?.click());
for(const t of ['learn','progress']){await p.click('#tab-'+t);await p.waitForTimeout(150);await scan(t+' tab');}
for(const m of ['tickets','stamp','redact','wall','changes','map','paths','deskmenu']){await p.evaluate(m=>MODES.go(m),m);await p.waitForTimeout(250);await scan(m);}
await p.click('[data-day=first]');await p.waitForTimeout(400);await scan('desk email');await p.click('[data-r="1"]');await p.waitForTimeout(500);await scan('desk answer');
await p.evaluate(()=>MODES.go('paths'));await p.click('[data-path=fund]');await p.waitForTimeout(200);await scan('path days');
await p.evaluate(()=>MODES.go('tickets'));await p.click('[data-desk=tax]');await p.waitForTimeout(400);await scan('trade ticket');await p.click('[data-t="1"]');await p.waitForTimeout(500);await scan('trade answer');await p.evaluate(()=>{MODES._test.shift().i=99;document.getElementById('tnext').click();});await p.waitForTimeout(300);await scan('trade result');
await p.evaluate(()=>MODES.go('redact'));await p.click('#rgo');await p.waitForTimeout(200);await scan('redacted question');await p.click('[data-o="0"]');await p.waitForTimeout(600);await scan('redacted answer');
await p.evaluate(()=>{MODES.go('wall');});await p.click('#wallall');await p.waitForTimeout(300);await scan('wall turned');
await p.evaluate(()=>MODES.go('stamp'));await p.click('#sgo');await p.waitForTimeout(400);await scan('stamp card');await p.evaluate(()=>document.getElementById(MODES._test.verdict(MODES._test.run().c)==='Yes'?'sno':'syes').click());await p.waitForTimeout(500);await scan('stamp reason');await p.evaluate(()=>MODES._test.end('stamp'));await p.waitForTimeout(300);await scan('stamp result');
console.log((FAILS?'FAIL ':'PASS ')+'no serious or critical accessibility issues');await b.close();process.exit(0);})();
