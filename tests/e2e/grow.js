/* Domestic custody track, daily return loop, area links, shorter end screen. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x!==undefined&&x!==''?'  ['+x+']':''));
const open=async(o)=>{o=o||{};const c=await b.newContext(Object.assign({viewport:o.vp||{width:1280,height:800},acceptDownloads:true},o.ctx||{}));
  if(o.seed)await c.addInitScript(o.seed);
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
  await p.goto(BASE+(o.url||'/'));await p.waitForSelector('#quick');await p.evaluate(()=>BANK.ready);return p;};
const playing=p=>p.waitForSelector('.folder:not(.startfile)');
const finish=async(p,right)=>{const n=await p.evaluate(()=>S.len);
  for(let i=0;i<n;i++){await p.evaluate(r=>pick(S.perm.indexOf(r?CASES[S.cur].ans:(CASES[S.cur].ans+1)%4)),right(i));await p.click('#next');}
  await p.waitForSelector('.report');await p.waitForTimeout(500);await p.evaluate(()=>{const r=document.getElementById('ruok');if(r)r.click();});};

/* domestic custody cases */
{const p=await open();const x=await p.evaluate(()=>{const d=CASES.filter(c=>c.ch==='CUS');return {n:d.length,lv:[1,2,3].map(l=>d.filter(c=>c.d===l).length),law:d.every(c=>c.law.length&&c.law[0][1]&&c.cite),name:CH.CUS};});
 ok('44 domestic custody cases, all levels, all quoted',x.n===44&&x.lv.every(n=>n>=10)&&x.law&&/Domestic custody/.test(x.name),JSON.stringify(x));
 ok('custody and fund roles see them more',await p.evaluate(()=>ROLE_TOPICS.custody.includes('DOM')&&ROLE_TOPICS.fund.includes('DOM')));
 await p.click('#tab-learn');await p.click('#areas summary');ok('one button per area, with counts',await p.evaluate(()=>document.querySelectorAll('#areas [data-area]').length===Object.keys(CH).length&&/44/.test(document.querySelector('[data-area=CUS]').textContent)));
 await p.click('[data-area=CUS]');await playing(p);const seen=[];
 for(let i=0;i<4;i++){seen.push(await p.evaluate(()=>CASES[S.cur].ch));await p.evaluate(()=>pick(0));await p.click('#next');}
 ok('area round stays in that area',seen.every(c=>c==='CUS'),seen.join());await p.context().close();}
{const p=await open({url:'/?area=cus'});ok('area link: the big button plays that area',/Domestic custody/.test(await p.textContent('#quick')));
 await p.click('#quick');await playing(p);ok('and starts it',await p.evaluate(()=>S.chOnly==='CUS'&&S.mode==='classic'&&CASES[S.cur].ch==='CUS'));await p.context().close();}
{const p=await open({url:'/?area=%3Cb%3E'});ok('an unknown area is ignored',/today's 5/.test(await p.textContent('#quick'))&&!p.errs.length);await p.context().close();}

/* daily: day turns at midnight India time; done state and history */
{const p=await open();ok('the day turns at midnight in India',await p.evaluate(()=>{const D=Date.now;try{Date.now=()=>Date.UTC(2027,0,1,18,29);const a=todayKey();Date.now=()=>Date.UTC(2027,0,1,18,31);return a==='2027-01-01'&&todayKey()==='2027-01-02'&&/23h 59m/.test(nextDaily());}finally{Date.now=D;}}));
 await p.click('#quick');await playing(p);await finish(p,()=>false);
 ok('end screen: result squares, next set and reminder',/🟥/.test(await p.textContent('.gridline'))&&/New files in/.test(await p.textContent('.report'))&&await p.isVisible('#remind'));
 const [d]=await Promise.all([p.waitForEvent('download'),p.click('#remind')]);const ics=require('fs').readFileSync(await d.path(),'utf8');
 ok('reminder is a weekday calendar file with the link',/BEGIN:VCALENDAR\r\n/.test(ics)&&/RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR/.test(ics)&&/daily=1/.test(ics)&&/DTSTART:\d{8}T093000\r\n/.test(ics));
 await p.click('#homeBtn');await p.waitForSelector('#quick');
 ok('home knows today is done, even with no points',/Play another round/.test(await p.textContent('#quick'))&&/Today's 5 done/.test(await p.textContent('.startfile')));
 ok('seven-day strip shows today',await p.evaluate(()=>document.querySelectorAll('.week i').length===7&&document.querySelector('.week i:last-child').className.includes('on')));
 await p.click('#quick');await playing(p);ok('then the big button starts a normal round',await p.evaluate(()=>S.mode==='classic'&&S.len>=10));await p.context().close();}
{const p=await open();await p.click('#quick');await playing(p);await finish(p,i=>i<3);const first=await p.evaluate(()=>JSON.parse(localStorage.getItem('cdl-days')));
 await p.click('#homeBtn');await p.click('#dailyAgain');await playing(p);await finish(p,()=>true);
 ok('a replay does not rewrite the first result',await p.evaluate(f=>localStorage.getItem('cdl-days')===JSON.stringify(f),first),JSON.stringify(first));await p.context().close();}

/* end screen */
{const p=await open();await p.click('#quick');await playing(p);await finish(p,i=>i>1);
 ok('calls are folded; missed ones show the right answer',await p.evaluate(()=>!document.querySelector('.revitem details[open]')&&document.querySelectorAll('.revitem[data-ok="0"] .rfix').length===2&&!document.querySelector('.revitem[data-ok="1"] .rfix')));
 ok('offers practice on the weakest area',await p.isVisible('#weak'));const w=await p.getAttribute('#weak','data-wk');
 await p.click('#weak');await playing(p);ok('and starts it',await p.evaluate(w=>S.chOnly===w,w));await p.context().close();}

/* leftovers from the last review */
{const p=await open({seed:()=>{if(!sessionStorage.s){sessionStorage.s=1;localStorage.setItem('cdl-name','Asha');}}});await p.click('#ways > summary').catch(()=>{});await p.evaluate(()=>{document.getElementById('ways').open=true;});
 await p.fill('#name','');await p.click('#quick');await playing(p);ok('clearing the name box clears the name',await p.evaluate(()=>/^Player-/.test(S.name)&&!localStorage.getItem('cdl-name')));await p.context().close();}
{const p=await open();ok('an automatic name never goes into a challenge link',await p.evaluate(()=>{S.name=anonName();S.chSeed='abc123';return !/Player/.test(chLink());}));
 await p.click('[data-role=fund]');ok('focus stays on the role',await p.evaluate(()=>document.activeElement.dataset.role==='fund'));
 ok('no Cloudflare claim while counting is off',!/Cloudflare/.test(await p.textContent('.startfile')));
 ok('NRI, OCI and IFSC say what they mean',await p.evaluate(()=>['NRI','OCI','IFSC'].every(k=>!/as defined/.test(GLOSSARY[k]))));await p.context().close();}
{const p=await open();await p.click('#quick');await playing(p);let bad=0;const n=30;
 for(let i=0;i<n;i++)if(await p.evaluate(i=>{S.cur=Math.floor(i*CASES.length/30);S.used=[S.cur];S.lastShown=S.cur;S.hintFile=-1;S.perm=[0,1,2,3];renderCase();window.scrollTo(0,0);return document.getElementById('opt3').getBoundingClientRect().bottom>innerHeight;},i))bad++;
 ok('laptop 1280x800: all four answers visible on most files',bad<=n*.2,bad+' of '+n+' cut off');await p.context().close();}

/* pages for search engines */
{const p=await b.newPage();const r=await p.goto(BASE+'/learn/');const links=await p.$$eval('a[href$=".html"]',a=>a.map(x=>x.getAttribute('href')));
 ok('learn index lists the areas',r.status()===200&&links.length>=9,links.length);await p.goto(BASE+'/learn/domestic-custody.html');
 ok('area page: cases, quotes, and a way into the game',await p.evaluate(()=>document.querySelectorAll('details').length>=6&&document.querySelectorAll('blockquote').length>=6&&!!document.querySelector('a[href="/?area=CUS"]')&&!!document.querySelector('link[rel=canonical]')));
 const m=await (await p.goto(BASE+'/sitemap.xml')).text(),rb=await (await p.goto(BASE+'/robots.txt')).text();ok('sitemap and robots',(m.match(/<loc>/g)||[]).length===links.length+2&&/Sitemap:/.test(rb));await p.close();}
await b.close();})();
