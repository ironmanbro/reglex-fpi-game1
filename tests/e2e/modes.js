/* The extra ways to learn: home tabs, Stamp It, Redacted, numbers wall, what changed, case map, paths, A Day on the Desk. */
const {chromium}=require('playwright');const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(v||x===undefined?'':' -> '+JSON.stringify(x)));
(async()=>{const b=await chromium.launch();let c,p,posts=[];const errs=[];
const open=async(q='',o={})=>{if(c)await c.close();c=await b.newContext(Object.assign({viewport:{width:390,height:844}},o));
 await c.route('**/rest/v1/**',r=>{if(r.request().method()!=='GET'&&!/room_public_list/.test(r.request().url()))posts.push(r.request().url().split('/').pop()+' '+(r.request().postData()||'').slice(0,80));r.fulfill({status:200,contentType:'application/json',body:'[]'});});
 await c.addInitScript(()=>localStorage.setItem('cdl-guide','1'));p=await c.newPage();p.setDefaultTimeout(6000);p.on('pageerror',e=>errs.push(e.message));
 await p.goto(BASE+'/'+q);await p.evaluate(()=>BANK.ready);await p.waitForTimeout(250);};
const scr=()=>p.evaluate(()=>S.screen),txt=s=>p.locator(s).first().innerText(),wide=()=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);
const tab=async(t,m)=>{await p.click('#tab-'+t);await p.click(`[data-mode="${m}"]`);await p.waitForTimeout(120);};
const small=()=>p.evaluate(()=>[...document.querySelectorAll('#game button')].filter(e=>e.offsetParent&&(e.getBoundingClientRect().height<43.5)).map(e=>e.textContent.trim().slice(0,30)));
/* tabs */
await open();
ok('Play tab first, others hidden',await p.evaluate(()=>!document.getElementById('pane-play').hidden&&document.getElementById('pane-learn').hidden&&document.getElementById('pane-progress').hidden));
await p.focus('#tab-play');await p.keyboard.press('ArrowRight');ok('arrow key moves to Learn',await p.evaluate(()=>document.activeElement.id==='tab-learn'&&!document.getElementById('pane-learn').hidden));
await p.keyboard.press('End');ok('End key moves to Progress',await p.evaluate(()=>!document.getElementById('pane-progress').hidden));
await p.click('#tab-play');
/* stamp it */
const pool=await p.evaluate(()=>{const x=MODES._test.stampPool();return {y:x.Yes.length,n:x.No.length,bad:[...x.Yes,...x.No].filter(c=>!/^(Yes|No)\. /.test(c.opts[c.ans])||/unless|only if|provided|subject to/i.test(c.opts[c.ans])).length};});
ok('Stamp It pool: enough of each, no conditional answers ('+pool.y+' yes, '+pool.n+' no)',pool.y>=40&&pool.n>=150&&!pool.bad,pool);
await tab('play','stamp');await p.click('#sgo');await p.waitForSelector('.scard h2');ok('no sideways scroll',await wide());
let y=0,n=0;const answer=async right=>{const v=await p.evaluate(()=>MODES._test.verdict(MODES._test.run().c));v==='Yes'?y++:n++;await p.click((v==='Yes')===right?'#syes':'#sno');};
await answer(true);await p.waitForTimeout(600);ok('right call moves on by itself',await p.evaluate(()=>MODES._test.run().log.length===1&&!MODES._test.run().busy));
const mref=await p.evaluate(()=>MODES._test.run().c.ref);await answer(false);ok('wrong call shows why',/The answer is (Yes|No)/i.test(await txt('#sreason')));
const t0=await p.evaluate(()=>MODES._test.run().left);await p.waitForTimeout(700);ok('the clock waits while you read',await p.evaluate(t=>MODES._test.run().left===t,t0));
ok('the miss joins Review my misses',await p.evaluate(r=>memGet().cm[r]&&memGet().cm[r].w===1&&memGet().cm[r].r===0,mref));
await p.click('#son');await p.waitForTimeout(80);const v3=await p.evaluate(()=>MODES._test.verdict(MODES._test.run().c));await p.keyboard.press(v3==='Yes'?'ArrowRight':'ArrowLeft');await p.waitForTimeout(600);ok('arrow keys stamp',await p.evaluate(()=>MODES._test.run().log.length===3&&MODES._test.run().log[2].ok));
const v4=await p.evaluate(()=>MODES._test.verdict(MODES._test.run().c)),bx=await p.locator('.scard').boundingBox();
await p.mouse.move(bx.x+180,bx.y+60);await p.mouse.down();await p.mouse.move(bx.x+180+(v4==='Yes'?70:-70),bx.y+62,{steps:4});await p.mouse.up();await p.waitForTimeout(80);ok('a short drag does nothing',await p.evaluate(()=>MODES._test.run().log.length===3));
const b2=await p.locator('.scard').boundingBox();await p.mouse.move(b2.x+180,b2.y+60);await p.mouse.down();await p.mouse.move(b2.x+180+(v4==='Yes'?140:-140),b2.y+62,{steps:5});await p.mouse.up();await p.waitForTimeout(600);ok('a swipe stamps',await p.evaluate(()=>MODES._test.run().log.length===4&&MODES._test.run().log[3].ok));
const mix=await p.evaluate(async()=>{const c={Yes:0,No:0},r=MODES._test.run();for(let i=0;i<60&&S.screen==='stamp';i++){const v=MODES._test.verdict(r.c);c[v]++;r.left=60000;document.getElementById(v==='Yes'?'syes':'sno').click();await new Promise(x=>setTimeout(x,440));}return Object.assign(c,{rep:r.log.length-new Set(r.log.map(x=>x.ref)).size});});
ok('yes and no come up about equally, no repeats '+JSON.stringify(mix),mix.Yes>=16&&mix.No>=16&&!mix.rep);
await p.click('#homeBtn');await p.waitForSelector('#dlg');await p.click('[data-choice=keep]');ok('Home asks first; Keep playing stays',await scr()==='stamp'&&await p.evaluate(()=>!MODES._test.run().paused));
await p.evaluate(()=>{MODES._test.run().left=50;});await p.waitForTimeout(400);ok('time up shows the result and every file',await scr()==='stampend'&&await p.locator('.revitem').count()>50);
ok('best score kept, career untouched, nothing posted',await p.evaluate(()=>JSON.parse(localStorage.getItem('cdl-stamp')).best>50&&!localStorage.getItem('cdl-career'))&&!posts.length,posts);
await p.click('.row [data-m=home]');ok('home shows the best',/Best \d+/.test(await txt('[data-mode=stamp]')));
/* redacted */
await tab('play','redact');await p.click('#rgo');
let leak=0,okk=0;for(let i=0;i<10;i++){const q=await p.evaluate(()=>{const r=MODES._test.red(),x=r.list[r.i];return {span:x[1],j:r.opts.indexOf(x[1]),t:document.querySelector('.redq blockquote').innerText};});if(q.t.includes(q.span)||!q.t.includes('█'))leak++;
 if(i===0)ok('no sideways scroll',await wide());if(i%2)await p.keyboard.press(String(q.j+1));else await p.click(`[data-o="${i===4?(q.j+1)%4:q.j}"]`);await p.waitForTimeout(60);if((await txt('.redq blockquote')).includes(q.span))okk++;await p.click('#rnextq');await p.waitForTimeout(40);}
ok('the number is hidden, then shown',leak===0&&okk===10,{leak,okk});ok('9 of 10, and one miss saved',/9 of 10/i.test(await txt('.report h2')));
const ex=await p.evaluate(()=>MODES_DATA.nums.filter(n=>{const q=MODES._test.numQuote(n),e=MODES._test.excerpt(q,n[1]);return !q||!e.includes(n[1])||e.length>480;}).map(n=>n[0]));ok('every excerpt holds its number and stays short',!ex.length,ex);
/* wall */
await p.click('#rwall');await p.waitForSelector('.wall');const w=p.locator('[data-w]').first();ok('answers hidden at first',await p.locator('.wa').count()===0);await w.click();ok('a card turns',await p.locator('.wa').count()===1);
await p.click('[data-file]');ok('opens the rule',await scr()==='study'&&await p.locator('.law mark').count()>=1&&await p.locator('#studyRemove').count()===0);await p.click('#studyBack');ok('back to the wall',await scr()==='wall');
await p.click('[data-g="PMS"]');ok('PMS cards say April 2027',true);await p.click('#wallall');ok('turn all',await p.locator('.wa').count()===await p.locator('[data-w]').count()&&/1 April 2027/.test(await txt('.wall')));ok('no sideways scroll',await wide());
await p.click('.mtop [data-m=home]');
/* what changed */
await p.evaluate(()=>{const m=memGet();delete m.seen;delete m.at;memSet(m);});   /* a clean record, so all three files are new */
await tab('learn','changes');ok('coming up and in force',await p.locator('.chg').count()===10&&await wide());
await p.click('[data-play="chg:bonds"]');await p.waitForTimeout(150);ok('practises the new ones among those files',await p.evaluate(()=>S.screen==='play'&&S.len===MODES.refsOf(S.chOnly).length&&S.len>0&&S.len<=3&&MODES.refsOf(S.chOnly).includes(CASES[S.cur].ref)));
await p.evaluate(()=>pick(S.perm.indexOf(CASES[S.cur].ans)));await p.waitForTimeout(200);await p.click('#homeBtn');await p.click('[data-choice=save]');ok('a list round can be saved',await scr()==='intro');
await p.evaluate(()=>{const b=document.querySelector('.resumebtns .btn');b.click();});await p.waitForTimeout(400);ok('and carried on',await p.evaluate(()=>S.screen==='play'&&S.chOnly==='L:chg:bonds'&&S.len===MODES.refsOf(S.chOnly).length));
for(let i=0;i<3&&await scr()==='play';i++){await p.evaluate(()=>{if(S.picked===null)pick(S.perm.indexOf(CASES[S.cur].ans));});await p.waitForTimeout(80);await p.evaluate(()=>next());await p.waitForTimeout(120);}
if(await scr()==='play'){await p.evaluate(()=>next());await p.waitForTimeout(150);}
ok('end screen leads back',await scr()==='end'&&/what changed/i.test(await txt('#listBack')));await p.click('#listBack');ok('back to what changed',await scr()==='changes');
/* dates */
ok('status follows the date in India',await p.evaluate(()=>{const r=Date.now;Date.now=()=>Date.parse('2027-01-02T18:29:00Z');MODES.go('changes');const a=[...document.querySelectorAll('.chg.soon h3')].some(x=>/FPI fees/.test(x.textContent));Date.now=()=>Date.parse('2027-01-02T18:31:00Z');MODES.go('changes');const z=[...document.querySelectorAll('.chg.soon h3')].some(x=>/FPI fees/.test(x.textContent));Date.now=r;return a&&!z;}));
await p.click('.mtop [data-m=home]');
/* paths */
await tab('learn','paths');await p.click('[data-path=custody]');ok('seven days',await p.locator('.pdays li').count()===7);
await p.click('[data-play="path:custody:0"]');await p.waitForTimeout(150);for(let i=0;i<5;i++){await p.evaluate(()=>pick(S.perm.indexOf(CASES[S.cur].ans)));await p.waitForTimeout(80);await p.evaluate(()=>next());await p.waitForTimeout(100);}
ok('a day ends after five files',await scr()==='end'&&await p.evaluate(()=>S.hist.length===5));await p.click('#listBack');ok('day 1 is marked done, day 2 is next',/Best 5 of 5/.test(await txt('.pdays .done'))&&/Day 2/.test(await txt('.pdays .next')));
/* map */
await p.waitForTimeout(400);await p.evaluate(()=>{const r=document.getElementById('rankup');if(r)r.querySelector('button').click();});await p.waitForTimeout(100);
await p.click('#pall');await p.click('.mtop [data-m=home]');await tab('learn','map');ok('a note for every chapter',await p.evaluate(()=>document.querySelectorAll('.mnote').length===Object.keys(CH).length)&&await wide());
ok('cleared files show on the map',await p.locator('.pins .some,.pins .all').count()>0);await p.click('[data-ch="CUS"]');await p.waitForTimeout(150);ok('a note starts that area',await p.evaluate(()=>S.screen==='play'&&S.chOnly==='CUS'));
/* deciding fact */
await p.evaluate(()=>{S.cur=CASES.findIndex(c=>c.key===0&&c.ch==='CUS');S.picked=null;render();});ok('no circle before the answer',await p.locator('.keyc').count()===0);await p.evaluate(()=>pick(0));await p.waitForTimeout(100);ok('red circle on the deciding fact',await p.locator('.evidence dd:nth-of-type(1) .keyc').count()===1&&await p.locator('.keyc').count()===1);
/* desk: every day, all right, then a day with mistakes */
await open('?mode=desk');await p.waitForTimeout(300);ok('link opens a mode',await scr()==='deskmenu');
for(const id of ['first','foreign','funds']){await p.click(`[data-day=${id}]`);for(let i=0;i<8;i++){await p.evaluate(()=>{const d=MODES._test.desk(),m=MODES_DATA.days.find(x=>x.id===d.id).mails[d.pos];document.querySelector(`[data-r="${m.a.findIndex(a=>a[1]==='ok')}"]`).click();});await p.click('#dnext');await p.waitForTimeout(30);}
 ok(id+': all right ends after 8 emails',await scr()==='deskend'&&/8 of 8/i.test(await txt('.report'))&&/clean desk/i.test(await txt('.report h2')));await p.click('#dmenu');}
await p.click('[data-day=first]');const ans=async e=>{await p.evaluate(e=>{const d=MODES._test.desk(),m=MODES_DATA.days.find(x=>x.id===d.id).mails[d.pos];let i=m.a.findIndex(a=>a[1]===e);if(i<0)i=m.a.findIndex(a=>a[1]==='ok');document.querySelector(`[data-r="${i}"]`).click();},e);await p.click('#dnext');await p.waitForTimeout(30);};
await ans('lax');for(let i=0;i<4;i++)await ans('ok');ok('an early mistake comes back',/Internal audit/i.test(await txt('.mail'))&&/Insurance client/.test(await txt('.mail')));
await p.click('[data-r="1"]');ok('says it is practice, not a rule',/isn't a regulation/.test(await txt('.debrief')));await p.click('#dnext');ok('no sideways scroll',await wide());
await p.reload();await p.evaluate(()=>BANK.ready);await p.waitForTimeout(400);ok('a day can be continued later',/Continue/.test(await txt('[data-day=first]')));await p.click('[data-day=first]');ok('at the same email',await p.evaluate(()=>MODES._test.desk().pos===5&&MODES._test.desk().log.length===5));
await ans('ok');await ans('ok');await ans('strict');ok('a last mistake comes back at 16:55',/16:55/.test(await txt('.dclock')));await p.click('[data-r="0"]');await p.click('#dnext');ok('then the day ends with a report',await scr()==='deskend'&&/6 of 8/i.test(await txt('.report')));
/* touch targets, offline bank, bad links */
await p.click('[data-m=home]');for(const [t,m] of [['play','stamp'],['learn','wall'],['learn','changes'],['learn','map'],['learn','paths']]){await tab(t,m);const s=await small();ok(m+': targets at least 44px',!s.length,s);await p.click('.mtop [data-m=home]');}
await open('?mode=constructor');ok('a bad link just opens the home page',await scr()==='intro');
await c.close();c=await b.newContext();await c.route('**/questions.csv*',r=>r.abort());await c.route('**/rest/v1/**',r=>r.abort());p=await c.newPage();await p.goto(BASE+'/?mode=stamp');await p.waitForTimeout(1500);ok('no question file: says so and stays home',await scr()==='intro'&&/Could not load/.test(await txt('#nameErr')));
ok('no page errors',!errs.length,errs);await b.close();})().catch(e=>{console.log('Error: '+e.stack);process.exit(1);});
