/* Regime selector: FPI, FDI and FVCI each play their own files. Daily, challenge and rooms stay FPI. */
const {chromium}=require('playwright');
const BASE=(process.env.BASE||'http://localhost:8771').replace(/\/$/,'');
(async()=>{const b=await chromium.launch();
const ok=(n,v,x)=>console.log((v?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));
const mk=async(url)=>{const c=await b.newContext({viewport:{width:390,height:844}});const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
 await p.goto(BASE+url);await p.waitForSelector('#go');await p.waitForTimeout(500);return p;};
let p=await mk('/');
ok('three regime buttons',await p.locator('[data-rg]').count()===3);
ok('FPI is the default',await p.evaluate(()=>REG==='FPI'&&ACT==='FPI'&&CASES.every(c=>!/^(FDI|FVC)\//.test(c.ref))));
const n=await p.evaluate(()=>({fpi:regCount('FPI'),fdi:regCount('FDI'),fvci:regCount('FVCI'),all:ALLCASES.length}));
ok('every regime has at least 10 files',n.fpi>=10&&n.fdi>=10&&n.fvci>=10&&n.fpi+n.fdi+n.fvci===n.all,JSON.stringify(n));
for(const r of ['FDI','FVCI']){
 await p.click(`[data-rg="${r}"]`);await p.waitForTimeout(200);
 ok(r+': button pressed and saved',await p.evaluate(r=>document.querySelector(`[data-rg="${r}"]`).getAttribute('aria-checked')==='true'&&localStorage.getItem('cdl-regime')===r,r));
 ok(r+': active bank holds only its files',await p.evaluate(r=>CASES.length>=10&&CASES.every(c=>regimeOf(c)===r),r));
 ok(r+': difficulty spread covers a 10-file plan',await p.evaluate(()=>[1,2,3].every(d=>CASES.filter(c=>c.d===d).length>=2)));
 await p.fill('#name','ZZ rg');await p.click('#go');await p.waitForTimeout(300);
 const run=await p.evaluate(()=>({len:S.len,ref:CASES[S.cur].ref,ch:chname(CASES[S.cur].ch)}));
 ok(r+': a round starts with a file from that regime',(r==='FDI'?/^FDI\//:/^FVC\//).test(run.ref)&&!/^[A-Z]{1,4}$/.test(run.ch),JSON.stringify(run));
 ok(r+': round length fits the bank',await p.evaluate(()=>S.len<=CASES.length));
 await p.evaluate(()=>{S.screen="intro";render();});await p.waitForTimeout(200);
}
// reload keeps the choice
await p.reload();await p.waitForSelector('#go');await p.waitForTimeout(400);
ok('choice survives reload',await p.evaluate(()=>REG==='FVCI'&&CASES.every(c=>regimeOf(c)==='FVCI')));
// every FDI/FVC row has a readable chapter name
ok('chapter names resolve for new rows',await p.evaluate(()=>ALLCASES.every(c=>chname(c.ch)!==c.ch||CH[c.ch])));
// daily forces FPI
await p.click('[data-m="daily"]');await p.fill('#name','ZZ rg');await p.click('#go');await p.waitForTimeout(300);
ok('File of the day uses FPI files even when FVCI is selected',await p.evaluate(()=>ACT==='FPI'&&S.daily.list.every(k=>regimeOf(CASES[k])==='FPI')));
// rooms force FPI
await p.evaluate(()=>{S.screen="intro";render();});await p.waitForTimeout(200);
await p.evaluate(()=>{S.screen="roomhost";render();});await p.waitForTimeout(300);
ok('room screens switch to the FPI bank',await p.evaluate(()=>ACT==='FPI'&&CASES.every(c=>regimeOf(c)==='FPI')));
await p.evaluate(()=>{S.screen="intro";render();});await p.waitForTimeout(200);
ok('back on the intro the saved regime returns',await p.evaluate(()=>ACT==='FVCI'));
ok('no page errors',p.errs.length===0,p.errs.join('|'));
await b.close();})();
