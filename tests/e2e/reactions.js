/* Room reactions on the page (server mocked): bar, rate limit, floating, no echo of your own, no replay of history. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.calls=[];
await p.route('**/rest/v1/rpc/**',r=>{const n=r.request().url().split('/rpc/')[1];p.calls.push([n,JSON.parse(r.request().postData()||'{}')]);r.fulfill({status:200,contentType:'application/json',body:'null'});});
await p.goto(BASE+'/');await p.waitForSelector('#go');
const setup=(role,status,rx)=>p.evaluate(([role,status,rx])=>{
 const players=[{pid:'p1',name:'ZZ me',status:'accepted',answered:0,score:0,correct:0,ms:0},{pid:'p2',name:'ZZ other',status:'accepted',answered:0,score:0,correct:0,ms:0}];
 S.room={code:'ABCDE',role,pid:role==='player'?'p1':null,ptoken:role==='player'?'t':null,outbox:[],plan:null,
  st:{role,status,paced:false,n:5,mode:'classic',players,me:role==='player'?{pid:'p1',status:'accepted',answers:[]}:null,reactions:rx,answered:0}};
 const g=document.getElementById('game');g.innerHTML='<div id="rpodslot"></div>'+roomBarHTML();wireRoomBar();roomPaintLive();},[role,status,rx]);
await setup('player','live',[{id:5,pid:'p2',name:'ZZ other',emoji:'🔥'}]);
ok('player sees six reaction buttons',await p.locator('.rxb').count()===6);
ok('reactions already in the feed are not replayed',await p.locator('.rxf').count()===0);
// someone else reacts
await p.evaluate(()=>{S.room.st.reactions=[{id:5,pid:'p2',name:'ZZ other',emoji:'🔥'},{id:6,pid:'p2',name:'ZZ other',emoji:'😂'}];roomPaintLive();});
ok("another player's reaction floats up",await p.locator('.rxf').count()===1&&/😂/.test(await p.locator('.rxf').first().textContent()));
await p.evaluate(()=>{roomPaintLive();});
ok('the same reaction does not float twice',await p.locator('.rxf').count()===1);
// my own tap
await p.locator('.rxb').nth(0).tap();
ok('my tap floats at once',await p.locator('.rxf').count()===2);
ok('my tap calls room_react with the emoji',p.calls.some(([n,a])=>n==='room_react'&&a.p_emoji==='👏'&&a.p_pid==='p1'&&a.p_ptoken==='t'));
await p.locator('.rxb').nth(1).tap();
ok('a second tap within 2 s is ignored',p.calls.filter(([n])=>n==='room_react').length===1&&await p.locator('.rxf').count()===2);
await p.evaluate(()=>{S.room.st.reactions.push({id:7,pid:'p1',name:'ZZ me',emoji:'👏'});roomPaintLive();});
ok('the server echo of my own reaction is not shown again',await p.locator('.rxf').count()===2);
ok('buttons are at least 44px',await p.evaluate(()=>[...document.querySelectorAll('.rxb')].every(e=>{return e.offsetWidth>=44&&e.offsetHeight>=44;})));
// two players with the same name: the other one still shows
await setup('player','live',[]);await p.evaluate(()=>{S.room.st.reactions=[{id:9,pid:'p2',name:'ZZ me',emoji:'💪'}];roomPaintLive();});
ok('a same-named player\'s reaction still floats',await p.locator('.rxf').count()===1);
// no bar for the host-only console, nor in the lobby
await setup('host','live',[]);ok('host-only screen has no reaction bar',await p.locator('.rxb').count()===0);
await setup('player','lobby',[]);ok('no reaction bar in the lobby',await p.locator('.rxb').count()===0);
ok('no page errors',p.errs.length===0,p.errs[0]);
await b.close();})();
