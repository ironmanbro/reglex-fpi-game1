/* Clerk sign-in with a stubbed Clerk (no real key, no network): guest fallback, button, merge, sync. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
const HOST='fake-app-12.clerk.accounts.dev',KEY='pk_test_'+Buffer.from(HOST+'$').toString('base64');
const UI="window.__internal_ClerkUICtor=function(){};";
const CLERKJS=`(function(){const T=window.__T||{};window.__upd=[];window.__opened=0;
 const user=T.user?{id:'user_1',unsafeMetadata:T.user.meta||{},async update(p){window.__upd.push(JSON.parse(JSON.stringify(p)));this.unsafeMetadata=p.unsafeMetadata;if(window.__ls)window.__ls({user:this});}}:null;
 window.Clerk={user,isSignedIn:!!user,async load(o){window.__loadOpts=o;},addListener(f){window.__ls=f;},openSignIn(){window.__opened++;},
  mountUserButton(n){n.innerHTML='<button id="fake-ub">Account</button>';},unmountUserButton(n){n.innerHTML='';}};})();`;
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const mk=async({key,seed,T,block})=>{const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
 await c.route('**/rest/v1/**',r=>r.fulfill({status:200,contentType:'application/json',body:'[]'}));
 const p=await c.newPage();p.errs=[];p.reqs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(/Content Security/i.test(m.text()))p.errs.push(m.text().slice(0,100));});
 p.on('request',r=>{if(/clerk/i.test(r.url()))p.reqs.push(r.url());});
 await p.route(BASE+'/',async r=>{const res=await r.fetch();let t=await res.text();t=t.replace(/const CLERK_PUBLISHABLE_KEY="[^"]*"/,'const CLERK_PUBLISHABLE_KEY="'+(key||'REPLACE_WITH_YOUR_CLERK_PUBLISHABLE_KEY')+'"');r.fulfill({response:res,body:t});});
 await p.route('https://'+HOST+'/**',r=>{if(block)return r.abort();const u=r.request().url();r.fulfill({status:200,contentType:'application/javascript',body:/ui\.browser/.test(u)?UI:CLERKJS});});
 await p.addInitScript(`window.__T=${JSON.stringify(T||{})};`);if(seed)await p.addInitScript(seed);
 await p.goto(BASE+'/');await p.waitForSelector('#go');await p.waitForTimeout(700);return p;};
const mem=m=>`localStorage.setItem('cdl-mem',${JSON.stringify(JSON.stringify(m))});`;
// 1 guest mode: placeholder key
let p=await mk({});
ok('placeholder key: Clerk is never requested',p.reqs.length===0,p.reqs.join(','));
ok('placeholder key: no sign-in button, no errors',!(await p.isVisible('#authbar'))&&p.errs.length===0,p.errs.join('|'));
await p.fill('#name','ZZ ck');await p.click('#go');await p.waitForTimeout(300);
ok('guest can still play',await p.isVisible('#opt0'));
// 2 key set, signed out
p=await mk({key:KEY});
ok('scripts load from the key\'s own host, UI bundle first',p.reqs.length===2&&/ui\.browser/.test(p.reqs[0])&&/clerk-js@6/.test(p.reqs[1])&&p.reqs[0].includes(HOST),p.reqs.join(' '));
ok('signed out shows "Sign in to save progress"',await p.isVisible('#signin')&&/Sign in to save progress/.test(await p.textContent('#signin')));
ok('Clerk loads with telemetry off',await p.evaluate(()=>window.__loadOpts&&window.__loadOpts.telemetry===false));
await p.click('#signin');ok('button opens the Clerk sign-in modal',await p.evaluate(()=>window.__opened===1));
ok('no user button when signed out',!(await p.isVisible('#user-button')));
ok('no errors',p.errs.length===0,p.errs.join('|'));
// 3 signed in, cloud ahead of local: merge both ways
const cloud={reglexProgress:{v:1,reputation:900,best:500,solvedIds:['A/1','A/2'],cs:{II:{a:10,c:7}},bd:{first:1000},roomName:'CloudName'}};
p=await mk({key:KEY,T:{user:{meta:cloud}},seed:"localStorage.setItem('cdl-career','300');"+mem({sv:{'B/1':1},bd:{clean:2000}})});
await p.waitForTimeout(500);
ok('signed in shows the Clerk user button and a synced badge',await p.isVisible('#fake-ub')&&await p.isVisible('#syncst')&&!(await p.isVisible('#signin')));
ok('local reputation lifts to the higher cloud value',await p.evaluate(()=>+localStorage.getItem('cdl-career')===900));
ok('solved ids are unioned locally',await p.evaluate(()=>Object.keys(JSON.parse(localStorage.getItem('cdl-mem')).sv).sort().join()==='A/1,A/2,B/1'));
ok('cloud room name fills an empty local name',await p.evaluate(()=>localStorage.getItem('cdl-name')==='CloudName'));
const up=await p.evaluate(()=>window.__upd.at(-1));
ok('merged progress is pushed up (guest points never lost)',up&&up.unsafeMetadata.reglexProgress.reputation===900&&up.unsafeMetadata.reglexProgress.solvedIds.length===3&&up.unsafeMetadata.reglexProgress.solved===3&&up.unsafeMetadata.reglexProgress.bd.first&&up.unsafeMetadata.reglexProgress.bd.clean,JSON.stringify(up).slice(0,160));
ok('a play-through does not re-push in a loop',await p.evaluate(()=>window.__upd.length)<=1);
// 4 signed in, local ahead of cloud
p=await mk({key:KEY,T:{user:{meta:{reglexProgress:{v:1,reputation:100,solvedIds:['A/1'],roomName:''}}}},seed:"localStorage.setItem('cdl-career','2000');localStorage.setItem('cdl-name','Mine');"});
await p.waitForTimeout(500);
const up2=await p.evaluate(()=>window.__upd.at(-1));
ok('local progress ahead of cloud is kept and pushed',up2&&up2.unsafeMetadata.reglexProgress.reputation===2000&&up2.unsafeMetadata.reglexProgress.roomName==='Mine');
ok('local name is not overwritten',await p.evaluate(()=>localStorage.getItem('cdl-name')==='Mine'));
// 5 saves after a case
p=await mk({key:KEY,T:{user:{meta:{keepMe:'yes'}}}});await p.waitForTimeout(400);
const n0=await p.evaluate(()=>window.__upd.length);
await p.fill('#name','ZZ ck');await p.click('#go');await p.waitForTimeout(400);
const ref=await p.evaluate(()=>CASES[S.cur].ref),j=await p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));
await p.click('#opt'+j);await p.waitForTimeout(3400);
const u3=await p.evaluate(()=>window.__upd.at(-1));
ok('answering a case saves it to the account within seconds',(await p.evaluate(()=>window.__upd.length))>n0&&u3.unsafeMetadata.reglexProgress.solvedIds.includes(ref)&&u3.unsafeMetadata.reglexProgress.solved>=1,ref);
ok('other metadata keys are preserved',u3.unsafeMetadata.keepMe==='yes');
// 6 Clerk unreachable
p=await mk({key:KEY,block:true});
ok('Clerk unreachable: stays a quiet guest',!(await p.isVisible('#authbar')));
await p.fill('#name','ZZ ck');await p.click('#go');await p.waitForTimeout(300);ok('and the game still plays',await p.isVisible('#opt0'));
await b.close();process.exit(0);})();
