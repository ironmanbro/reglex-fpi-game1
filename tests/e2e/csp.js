const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const p=await c.newPage();
const v=[];p.on('console',m=>{if(/Content Security Policy|Refused/i.test(m.text()))v.push(m.text().slice(0,160));});p.on('pageerror',e=>v.push('PAGEERR '+e.message));
const reqs=[];p.on('request',r=>reqs.push(r.url()));const fails=[];p.on('requestfailed',r=>fails.push(r.url().slice(0,70)));
await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/?sw=1');await p.waitForSelector('#go');await p.waitForTimeout(1500);
await p.fill('#name','ZZ csp');await p.click('#go');await p.waitForTimeout(500);await p.locator('button.opt, .opts button').first().click();await p.waitForTimeout(800);
await p.click('#openBook').catch(()=>{});await p.waitForTimeout(300);await p.keyboard.press('Escape');
await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.click('#hostRoom');await p.waitForTimeout(500);
const login=await p.evaluate(()=>!!(document.getElementById('signin')||document.getElementById('authbar')||window.Clerk||typeof CLERK_PUBLISHABLE_KEY!=='undefined'));console.log((!login&&!reqs.some(u=>/clerk/i.test(u))?'PASS ':'FAIL ')+'no sign-in UI and no request to any login service');
console.log((v.length?'FAIL ':'PASS ')+'no CSP violations or page errors',JSON.stringify(v));const ff=fails.filter(u=>!/fonts\.|supabase\.co/.test(u));console.log((ff.length?'FAIL ':'PASS ')+'no blocked requests',JSON.stringify(ff));

await b.close();})();
