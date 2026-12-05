const {chromium,webkit,devices}=require('playwright');
const URL='https://reglex.ironmanbro.workers.dev/';
const out=[],ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
async function run(name,dev,eng){
  let b;try{b=await eng.launch();}catch(e){out.push('SKIP '+name+' ('+eng.name()+' not installed)');return;}
  const ctx=await b.newContext({...dev});const p=await ctx.newPage();const errs=[];
  p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/favicon|400/.test(m.text()))errs.push(m.text())});
  const ovf=()=>p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
  const small=()=>p.evaluate(()=>[...document.querySelectorAll('button,.opt,a.btn,input')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<30&&e.getBoundingClientRect().width>0).map(e=>(e.id||e.className||e.tagName).toString().slice(0,25)));
  await p.goto(URL);await p.waitForTimeout(2500);
  ok(!await ovf(),name+': home no sideways scroll');
  await p.screenshot({path:`/tmp/ph_${name}_home.png`,fullPage:true});
  console.log(name,'home small tap targets:',JSON.stringify([...new Set(await small())]));
  await p.fill('#name','ZZ Phone');await p.click('.len[data-n="10"]');await p.click('#go');await p.waitForTimeout(600);
  ok(!await ovf(),name+': play screen no sideways scroll');
  const right=await p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));
  await p.tap('#opt'+right);await p.waitForTimeout(500);
  ok(await p.locator('.debrief').count()>0,name+': tap answer shows debrief');
  ok(!await ovf(),name+': debrief no sideways scroll');
  await p.screenshot({path:`/tmp/ph_${name}_debrief.png`});
  await p.tap('#next');await p.waitForTimeout(300);
  // rulebook
  const rb=await p.locator('#rbBtn,button:has-text("Rulebook")').first();
  if(await rb.count()){await rb.tap();await p.waitForTimeout(400);ok(await p.locator('#drawer:not([hidden])').count()>0,name+': rulebook opens');ok(!await ovf(),name+': drawer no sideways scroll');await p.fill('#dq','kyc');await p.waitForTimeout(300);ok(await p.locator('#dres article').count()>0,name+': rulebook search works');await p.screenshot({path:`/tmp/ph_${name}_book.png`});await p.tap('#dclose');}
  else out.push('NOTE '+name+': rulebook button not visible mid-file');
  // host room + QR
  await p.goto(URL);await p.waitForTimeout(2000);
  await p.tap('#hostRoom');await p.waitForSelector('#rcreate');
  ok(!await ovf(),name+': host setup no sideways scroll');
  await p.fill('#rname','ZZ Ph '+name.slice(0,3));await p.tap('.len[data-n="5"]');await p.tap('#rcreate');await p.waitForSelector('#rqr svg',{timeout:15000});
  const qr=await p.locator('#rqr').boundingBox();ok(qr&&qr.width>=120&&qr.width<=innerWidthOf(dev),name+': QR visible, '+Math.round(qr.width)+'px');
  ok(!await ovf(),name+': lobby no sideways scroll');
  await p.screenshot({path:`/tmp/ph_${name}_lobby.png`,fullPage:true});
  out.push(name+' errors '+JSON.stringify(errs));await b.close();
}
const innerWidthOf=d=>d.viewport.width;
(async()=>{
 await run('iPhone13',devices['iPhone 13'],chromium);
 await run('Pixel7',devices['Pixel 7'],chromium);
 await run('iPhoneSE',devices['iPhone SE'],chromium);
 await run('iPhone13-webkit',devices['iPhone 13'],webkit);
 console.log(out.join('\n'));})()
