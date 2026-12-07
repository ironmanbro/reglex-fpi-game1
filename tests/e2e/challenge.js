/* Friend challenge: a link replays the same ten files and compares scores. No database. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const mk=async(url)=>{const c=await b.newContext({viewport:{width:390,height:844}});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
 await p.goto(BASE+url);await p.waitForSelector(url.includes('room=')?'#game':'#go');await p.waitForTimeout(300);return p;};
const play=async(p,score,correct)=>{await p.fill('#name','ZZ ch');await p.click('#go');await p.waitForTimeout(300);
 const list=await p.evaluate(()=>S.daily.list.slice());
 await p.evaluate(([sc,co])=>{S.score=sc;S.correct=co;finish();},[score,correct]);await p.waitForTimeout(600);return list;};
// 1 incoming link
let p=await mk('/?ch=abc123&by=Asha&s=640&c=7');
ok('link selects the challenge mode',await p.evaluate(()=>S.mode==='challenge'&&S.chIn.seed==='abc123'));
ok('intro names the challenger and the score to beat',/Asha/.test(await p.textContent('#chnote'))&&/640/.test(await p.textContent('#chnote')));
const l1=await play(p,700,8);
ok('the round uses the seeded ten files',l1.length===10&&JSON.stringify(l1)===JSON.stringify(await p.evaluate(()=>planFor('ch-abc123',[1,1,2,2,2,2,3,3,3,3]).list)));
ok('higher score: "You beat Asha"',/You beat Asha: 700 to 640/.test(await p.textContent('#chres')));
const t=await p.evaluate(()=>shareText());
ok('share text links back to the same seed with the new score',t.includes('?ch=abc123')&&t.includes('&s=700')&&t.includes('&c=8')&&/by=ZZ(%20|\+)ch/.test(t),t.split('\n').slice(-1)[0].slice(0,110));
await p.close();
// 2 same link twice gives the same files
p=await mk('/?ch=abc123&by=Asha&s=640&c=7');const l2=await play(p,100,2);
ok('a second visit gets the same files',JSON.stringify(l2)===JSON.stringify(l1));
ok('lower score: Asha wins',/Asha wins: 640 to 100/.test(await p.textContent('#chres')));
await p.evaluate(()=>{S.score=640;});ok('equal score is a dead heat',await p.evaluate(()=>/Dead heat with Asha at 640/.test(chResult())));
await p.close();
// 3 hostile or broken params
p=await mk('/?ch=abc123&by=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E&s=99999999&c=-5');
ok('name is stripped of markup',await p.evaluate(()=>!/[<>=()]/.test(S.chIn.by)),await p.evaluate(()=>S.chIn.by));
ok('score and count are clamped',await p.evaluate(()=>S.chIn.s===9999&&S.chIn.c===0));
ok('no injected element on the page',await p.locator('#chnote img').count()===0);
await p.close();
p=await mk('/?ch=ab');ok('a too-short code is ignored',await p.evaluate(()=>S.mode!=='challenge'&&!S.chIn));await p.close();
p=await mk('/?room=ABCDE&ch=abc123');ok('a room link wins over a challenge link',await p.evaluate(()=>!S.chIn&&S.mode!=='challenge'));await p.close();
// 4 starting your own challenge
p=await mk('/');await p.click('.mode[data-m="challenge"]');
ok('picker shows the challenge mode',await p.evaluate(()=>S.mode==='challenge'&&!S.chIn));
await play(p,500,6);const own=await p.evaluate(()=>S.chSeed);
ok('your own challenge makes a seed and links to it',/^[a-z0-9]{6}$/.test(own)&&(await p.evaluate(()=>shareText())).includes('?ch='+own));
ok('your own round has no result line against anyone',!/beat|wins|heat/.test(await p.textContent('#chres')));
await p.close();
// 5 leaving the challenge
p=await mk('/?ch=abc123&by=Asha&s=640&c=7');await p.click('.mode[data-m="classic"]');
ok('choosing another mode drops the incoming challenge',await p.evaluate(()=>!S.chIn&&S.mode==='classic'));
ok('no page errors',p.errs.length===0,p.errs[0]);
await b.close();})();
