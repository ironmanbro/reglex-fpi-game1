const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [nm,vp] of [['360x640',{width:360,height:640}],['390x844',{width:390,height:844}]]){
 const c=await b.newContext({viewport:vp,hasTouch:true,isMobile:true,deviceScaleFactor:2});await c.route('**/rest/v1/**',r=>r.abort());const p=await c.newPage();
 const rep=async(tag)=>{const r=await p.evaluate(()=>{const W=document.documentElement.clientWidth;const o=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1)&&getComputedStyle(e).position!=='fixed'&&!e.closest('[hidden]')&&r.height)o.push((e.id||e.className||e.tagName).toString().slice(0,30)+':'+Math.round(r.right));});
  const small=[];document.querySelectorAll('button,a,input,select,summary,[role=radio],[role=checkbox]').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height&&(r.height<40||r.width<40)&&!e.closest('[hidden]')&&getComputedStyle(e).visibility!=='hidden')small.push((e.id||e.className||e.tagName).toString().slice(0,24)+' '+Math.round(r.width)+'x'+Math.round(r.height));});
  const inp=[];document.querySelectorAll('input,select,textarea').forEach(e=>{const fs=parseFloat(getComputedStyle(e).fontSize);if(fs<16&&e.getBoundingClientRect().width)inp.push((e.id||e.tagName)+' '+fs);});
  return {sw:document.documentElement.scrollWidth,W,over:o.slice(0,8),small:[...new Set(small)].slice(0,14),inputsUnder16:inp};});console.log(nm,tag,JSON.stringify(r));};
 await p.goto((process.env.BASE||'http://localhost:8771')+'/');await p.waitForSelector('#go');await rep('intro');
 await p.fill('#name','ZZ ph');await p.click('#go');await p.waitForTimeout(500);await rep('play');
 await p.locator('button.opt, .opts button').first().click();await p.waitForTimeout(400);await rep('debrief');
 await p.click('#hostRoom').catch(()=>{});await c.close();}
await b.close();})();
