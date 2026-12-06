/* Daily sharing and room extras that need no database: share sheet, WhatsApp, ?daily=1 link, answered dots, rematch (mocked). */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const mk=async(url,seed)=>{const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
 const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.calls=[];
 await p.route('**/rest/v1/rpc/**',async r=>{const u=r.request().url(),name=u.split('/rpc/')[1],body=JSON.parse(r.request().postData()||'{}');p.calls.push([name,body]);
  const mock=p.mock&&p.mock[name];r.fulfill({status:200,contentType:'application/json',body:JSON.stringify(mock===undefined?[]:mock)});});
 if(seed)await p.addInitScript(seed);await p.goto(BASE+url);await p.waitForSelector(url.includes('room=')?'#game':'#go');await p.waitForTimeout(300);return p;};
// 1 daily deep link
let p=await mk('/?daily=1');
ok('?daily=1 opens with File of the day selected',await p.evaluate(()=>S.mode==='daily'));
await p.close();
p=await mk('/?room=ABCDE&daily=1');ok('a room link wins over ?daily=1',await p.evaluate(()=>S.mode!=='daily'));await p.close();
// 2 finish a daily round, check the share card
p=await mk('/?daily=1',"localStorage.setItem('cdl-mem',JSON.stringify({st:{n:3,best:3,last:new Date().toISOString().slice(0,10)}}));");
await p.fill('#name','ZZ sh');await p.click('#go');await p.waitForTimeout(400);
await p.evaluate(()=>finish());await p.waitForTimeout(700);
const t=await p.evaluate(()=>shareText());
ok('daily card names the day and links with ?daily=1',/Reglex Daily \d{4}-\d\d-\d\d/.test(t)&&t.includes('?daily=1')&&/Beat my score/.test(t),t.split('\n').slice(-1)[0].slice(0,80));
ok('daily card shows the day streak',/\d+-day streak/.test(t));
ok('WhatsApp button links to wa.me with the card text',await p.evaluate(()=>{const a=document.getElementById('shareWa');return a&&a.href.startsWith('https://wa.me/?text=')&&decodeURIComponent(a.href.split('text=')[1])===shareText();}));
ok('WhatsApp opens in a new tab safely',await p.evaluate(()=>{const a=document.getElementById('shareWa');return a.target==='_blank'&&/noopener/.test(a.rel);}));
await p.evaluate(()=>{window.__sh=[];navigator.share=async o=>{window.__sh.push(o);};});
await p.click('#shareNative');ok('Share button uses the phone share sheet',await p.evaluate(()=>window.__sh.length===1&&/Reglex/.test(window.__sh[0].text)));
await p.evaluate(()=>{navigator.share=async()=>{const e=new Error('x');e.name='AbortError';throw e;};window.__cp=0;Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{window.__cp++;}},configurable:true});});
await p.click('#shareNative');await p.waitForTimeout(200);ok('cancelling the share sheet does not copy anything',await p.evaluate(()=>window.__cp===0));
await p.evaluate(()=>{navigator.share=undefined;});
await p.click('#shareNative');await p.waitForTimeout(200);ok('no share sheet: falls back to copying',await p.evaluate(()=>window.__cp===1)&&/Copied/.test(await p.textContent('#shareNative')));
// 3 answered dots
const d=await p.evaluate(()=>{const P=n=>Array.from({length:n},(_,i)=>({status:'accepted',answered:i<2?5:0}));
 return {paced:adotsHTML({paced:true,answered:2,n:5,players:P(4)}),own:adotsHTML({paced:false,answered:0,n:5,players:P(4)}),none:adotsHTML({paced:true,answered:0,n:5,players:[]}),big:adotsHTML({paced:true,answered:40,n:5,players:Array.from({length:60},()=>({status:'accepted'}))})};});
ok('paced dots read "2 of 4 answered" with 2 lit',/2 of 4 answered/.test(d.paced)&&(d.paced.match(/class="on"/g)||[]).length===2);
ok('own-pace dots count finished players',/2 of 4 finished/.test(d.own));
ok('no players: no dots',d.none==='');
ok('dots are capped at 24',(d.big.match(/<i /g)||[]).length===24&&/40 of 60 answered/.test(d.big));
// 4 rematch with mocked server
await p.close();p=await mk('/');
const bank=await p.evaluate(()=>bankHash());
p.mock={room_create:{code:'NEWCD',pid:'11111111-1111-1111-1111-111111111111',ptoken:'t',host_token:'h'},
 room_state:{role:'host',code:'NEWCD',status:'lobby',n:10,mode:'blitz',paced:true,host_plays:false,bank,chapters:'FEE,DDP',public:true,cur:0,phase:'q',elapsed:0,answered:0,players:[],me:null,reveal:null}};
await p.evaluate(b=>{S.name='ZZ Host';S.screen='end';S.room={code:'OLDCD',role:'host',pid:'p',ptoken:'t',htoken:'h',outbox:[],plan:null,sig:'',
  st:{status:'done',n:10,mode:'blitz',paced:true,host_plays:false,bank:b,chapters:'FEE,DDP',public:true,players:[]}};render();},bank);
ok('host sees a Rematch button on the final board',await p.isVisible('#rrem'));
await p.click('#rrem');await p.waitForTimeout(900);
const rc=p.calls.find(c=>c[0]==='room_create');
ok('rematch reuses the same settings',rc&&rc[1].p_n===10&&rc[1].p_mode==='blitz'&&rc[1].p_paced===true&&rc[1].p_host_plays===false&&rc[1].p_chapters==='FEE,DDP'&&rc[1].p_public===true,JSON.stringify(rc&&rc[1]).slice(0,150));
ok('host lands in the new room lobby with the new code',await p.evaluate(()=>S.room.code==='NEWCD'&&S.screen==='roomlobby')&&/NEWCD/.test(await p.textContent('#rcode')));
ok('lobby has Copy link, Share and WhatsApp',await p.isVisible('#rcopy')&&await p.isVisible('#rshare')&&/wa\.me\/\?text=.*NEWCD/.test(await p.getAttribute('#rwa','href')));
await p.close();p=await mk('/');
await p.evaluate(b=>{S.screen='end';S.room={code:'OLDCD',role:'player',pid:'p',ptoken:'t',outbox:[],plan:null,sig:'',st:{status:'done',n:10,mode:'classic',paced:false,host_plays:false,bank:b,chapters:'',public:false,players:[]}};render();},bank);
ok('players get no Rematch button, just a hint',!(await p.isVisible('#rrem'))&&/rematch/i.test(await p.textContent('#game')));
ok('no page errors',p.errs.length===0,p.errs.join('|'));
await b.close();process.exit(0);})();
