const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const out=[];const errs=[];
const run=async(label,mainVersion)=>{const ctx=await b.newContext({viewport:{width:1100,height:900},reducedMotion:'reduce'});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(label+': '+e.message));
 await p.route('**/rest/v1/rpc/save_round',r=>r.fulfill({status:200,body:'null'}));
 if(mainVersion)await p.route('**/index.html',r=>r.fulfill({status:200,contentType:'text/html',body:fs.readFileSync('/tmp/main_index.html','utf8')}));
 await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(2000);
 const plan=await p.evaluate(()=>{applyBank();const d=dailyPlan();return JSON.stringify([d.key,d.list,d.perms]);});
 const res={plan};
 for(const m of ['classic','blitz','daily']){
   await p.goto(''+(process.env.BASE||'http://localhost:8771').replace(/\/$/,'')+'/');await p.waitForTimeout(1500);
   await p.fill('#name','ZZ Reg');await p.click('[data-m='+m+']');await p.click('#go');await p.waitForTimeout(400);
   const n=await p.evaluate(()=>S.len);
   for(let i=0;i<n;i++){const j=await p.evaluate(()=>S.perm.indexOf(CASES[S.cur].ans));await p.click('#opt'+j);await p.waitForTimeout(150);await p.click('#next');await p.waitForTimeout(120);}
   res[m]=await p.evaluate(()=>S.screen+' '+S.correct+'/'+S.hist.length+' score '+S.score+' share:'+shareText().split('\n')[0]);
 }
 await ctx.close();return res;};
const a=await run('new',false),m=await run('main',true);
out.push('daily plan identical to main: '+(a.plan===m.plan));
for(const k of ['classic','blitz','daily'])out.push(k+' new: '+a[k]+' | main: '+m[k]);
console.log(out.join('\n'));console.log('ERRORS',JSON.stringify(errs));await b.close();})();
