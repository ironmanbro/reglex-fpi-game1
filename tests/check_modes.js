/* Checks modes-data.js against questions.csv: every case exists and is live, every number is in its quote,
   and every right reply on the desk rests on a real case. Run: node tests/check_modes.js */
const fs=require('fs'),path=require('path'),root=path.join(__dirname,'..'),D=require(path.join(root,'modes-data.js'));
function csv(t){const R=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++;}else q=false;}else f+=c;}else if(c==='"')q=true;else if(c===','){r.push(f);f='';}else if(c==='\n'){r.push(f);R.push(r);r=[];f='';}else if(c!=='\r')f+=c;}if(f||r.length){r.push(f);R.push(r);}return R;}
const rows=csv(fs.readFileSync(path.join(root,'questions.csv'),'utf8').replace(/^\uFEFF/,'')),h=rows[0],bank={};
rows.slice(1).forEach(r=>{const o={};h.forEach((k,i)=>o[k]=r[i]||'');if(o.ref)bank[o.ref]=o;});
let bad=0;const fail=m=>{bad++;console.log('FAIL '+m);},need=(ref,w)=>{const c=bank[ref];if(!c){fail(w+': no case '+ref);return null;}if(/^(retired|no|n|false|0|draft)$/i.test(c.status||c.active||''))fail(w+': '+ref+' is not live');return c;};
const uniq=(a,w)=>{if(new Set(a).size!==a.length)fail(w+': repeated entry');};
for(const [ref,span,wrong,ask,short] of D.nums){const c=need(ref,'numbers');if(!c)continue;
  if(!c.quote_1.includes(span))fail('numbers: "'+span+'" is not in the quote of '+ref);
  if(wrong.length!==3)fail('numbers: '+ref+' needs three wrong choices');uniq([span,...wrong],'numbers '+ref);
  wrong.forEach(w=>{if(c.quote_1.includes(w))fail('numbers: the quote of '+ref+' also contains the wrong choice "'+w+'"');});
  if(!ask||!short)fail('numbers: '+ref+' has no wall text');}
uniq(D.nums.map(n=>n[0]),'numbers');
for(const x of D.changes){if(!/^\d{4}-\d\d-\d\d$/.test(x.on))fail('changes: bad date '+x.id);x.refs.forEach(r=>need(r,'changes '+x.id));uniq(x.refs,'changes '+x.id);}
for(const p of D.paths){if(p.days.length!==7)fail('path '+p.id+' needs 7 days');p.days.forEach(d=>{d[1].forEach(r=>need(r,'path '+p.id));if(d[1].length!==5)fail('path '+p.id+' day "'+d[0]+'" needs 5 files');});uniq(p.days.flatMap(d=>d[1]),'path '+p.id);}
for(const d of D.days){let last='';for(const m of d.mails){need(m.ref,'desk '+d.id);if(m.at<=last)fail('desk '+d.id+': times out of order at '+m.at);last=m.at;
  if(m.a.length!==3||m.a.filter(a=>a[1]==='ok').length!==1||m.a.some(a=>!['ok','lax','strict'].includes(a[1])))fail('desk '+d.id+': bad replies at '+m.at);uniq(m.a.map(a=>a[0]),'desk '+m.at);}}
console.log((bad?'FAIL ':'PASS ')+`${D.nums.length} numbers, ${D.changes.length} changes, ${D.paths.length} paths and ${D.days.length} desk days checked against ${Object.keys(bank).length} cases`);process.exit(bad?1:0);
