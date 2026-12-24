/* Checks tickets.js: every rule rests on a live case or a quoted law, and every answer is worked out a second time
   here, from the facts printed on the ticket. Run: node tests/check_tickets.js */
const fs=require('fs'),path=require('path'),root=path.join(__dirname,'..'),TK=require(path.join(root,'tickets.js')),csv=fs.readFileSync(path.join(root,'questions.csv'),'utf8');
let bad=0;const fail=m=>{if(bad++<20)console.log('FAIL '+m);};
/* the number each bank rule must still contain: if a case is rewritten, its ticket has to be looked at again */
const MUST={'MON/LIM/108':/below ten per cent[\s\S]*five trading days from the date of settlement/,'AIF/LIM/021':/twenty five per cent/,'AIF/LIM/022':/ten per cent/,'MON/INV/117':/twenty five percent/,'MFU/BOR/021':/twenty per cent of the net assets/,'INV/SET/404':/only after their settlement/,'IPO/ANC/021':/at least ten crore/,'IPO/BID/003':/not more than two lakhs/,'SET/NET/703':/along with non-outright purchase obligations/,'SET/NET/702':/shall not be adjusted/,'FEE/LAT/176':/4,500[\s\S]*Rs\. 500/,'FEE/ODI/174':/75,000[\s\S]*once every three years/,'FDI/REP/012':/thirty days from the date of issue/,'FDI/PAY/011':/sixty days from the date of receipt/,'FDI/REP/014':/sixty days[\s\S]*whichever is earlier/};
const row=ref=>{const i=csv.search(new RegExp('^'+ref+',live,','m'));return i<0?'':csv.slice(i,csv.slice(i+5).search(/\r?\n[A-Z]{3}\/[A-Z]{3}\/\d+,/)+i+5);};
const N=s=>[...String(s).matchAll(/([\d,]*\d(?:\.\d+)?)( crore)?/g)].map(m=>+m[1].replace(/,/g,'')*(m[2]?1e7:1)),one=s=>N(s)[0],D=s=>new Date(String(s).match(/\d{1,2} [A-Z][a-z]+ \d{4}/)[0]+' UTC').getTime(),dd=864e5;
const near=(a,b)=>Math.abs(a-b)<=Math.max(1,1e-9*Math.abs(b));
/* f: facts by label. Returns the expected amount, date or a test on the text */
const SOLVE={
  room10:(f,k)=>{const n=N(f.Company).pop(),h=k.facts.slice(1,3).map(x=>one(x[1])).reduce((a,b)=>a+b);return Math.ceil(n*.1)-1-h;},
  after:(f,k)=>{const s=k.facts.slice(1).map(x=>+x[1].match(/([\d.]+)%/)[1]).reduce((a,b)=>a+b);return s>=9.9999?/^Breach.*excess within 5 trading days of settlement/:/^Allowed\. The group/;},
  selldown:f=>{const n=N(f.Company).pop(),h=one(f['Group holding'].split(': ')[1]);let x=0;x=Math.floor(h-n*.1)+1;return x;},
  fivedays:f=>{let d=D(f.Settled),n=5;while(n){d+=dd;if(new Date(d).getUTCDay()%6)n--;}return {d};},
  aiflimit:f=>one(f['Investable funds'])*(/Category III /.test(f.Fund)?.1:.25)-one(f['Already in']),cat3:f=>one(f.Fund)*.25-one(f['Holds now']),mfborrow:f=>one(f['Net assets'])*.2-one(f['Already borrowed']),
  unsettled:f=>one(f['Settled holding']),
  anchor:(f,k)=>{const p=one(f['Anchor price']),w=k.opts.filter(o=>one(o[0])*p>=1e8);if(w.length!==1)fail('anchor: '+w.length+' fit');return one(w[0][0]);},
  retail:f=>Math.floor(2e5/(one(f['Lot size'])*one(f['Bid price']))),
  netshort:f=>one(f['Bought only'])-one(f['Sold only'])+N(f['Bought and sold'].split('bought ')[1])[0],netlong:f=>N(f['Bought and sold'].split('bought ')[1])[0],
  latefee:f=>one(f.Paid)*(/Category II /.test(f.Category)?500:4500),odifee:f=>one(f['ODI subscribers'])*75000,
  fcgpr:f=>({d:D(f['Shares issued'])+30*dd}),issue60:f=>({d:D(f['Money arrived'])+60*dd}),fctrs:f=>({d:Math.min(D(f['Money received']),D(f['Shares transferred']))+60*dd}),
  stcg:f=>{const [a,b]=N(f['Cost and sale']);return (b-a)*.2;},ltcg:f=>{const [a,b]=N(f['Cost and sale']);return (b-a-125000)*.125;},
  holding:f=>{const b=new Date(D(f.Bought));b.setUTCFullYear(b.getUTCFullYear()+1);return D(f.Sold)>b?/^Long-term, taxed at 12\.5%/:/^Short-term, taxed at 20%/;},
  dividend:f=>{const t=one(f['Treaty rate']);return one(f.Dividend)*(f['Tax residency certificate']==='On file'&&t<20?t:20)/100;},
  coupons:f=>one(f['Company bond'])*.2,gsecgain:f=>one(f.Shares)*.2,bondgain:f=>one(f.Gain)*(one(f.Held)>12?.125:.3),notds:()=>/^Nothing$/,
  loss:f=>(one(f.Gain)-(/short-term/.test(f.Loss)?one(f.Loss):0))*.2,
  sttcash:f=>(one(f.Bought)+one(f.Sold))/1000,sttfo:f=>one(f['Futures sold'])*.05/100+one(f['Options sold'])*.15/100,stampduty:f=>one(f['Shares bought'])*.015/100};
const all=TK.ids('all'),seen=new Set();let n=0,dup=0;
for(const id of all){
  if(!SOLVE[id]){fail(id+': no second working in this file');continue;}
  for(let i=0;i<1500;i++){const k=TK.build(id),f=Object.fromEntries(k.facts),want=SOLVE[id](f,k),got=k.opts[0][0];n++;
    const ok=want instanceof RegExp?want.test(got):want.d?D(got)===want.d:near(one(got),want);
    if(!ok)fail(id+': says '+got+', expected '+(want.d?new Date(want.d).toUTCString():want)+' from '+JSON.stringify(f));
    if(k.opts.length!==4||k.opts.slice(1).some(o=>!o[1]))fail(id+': a wrong choice has no reason');
    if(k.facts.length!==4||Object.keys(f).length!==4)fail(id+': facts');
    if(k.ref){if(!MUST[k.ref])fail(id+': '+k.ref+' is not listed in MUST');}else if(!k.law||!k.law.length||k.law.some(l=>l.length!==2||!l[0]||!l[1])||!k.cite)fail(id+': no law');
    if(/—/.test(JSON.stringify([k.t,k.facts,k.q,k.opts,k.work])))fail(id+': long dash');
    const s=JSON.stringify(k.facts);if(seen.has(s))dup++;seen.add(s);}
}
for(const r in MUST){const x=row(r);if(!x)fail(r+' is not a live case');else if(!MUST[r].test(x))fail(r+': the quote has changed, check its ticket');}
if(dup>n*.005)fail('too many identical tickets: '+dup);
for(const d in TK.DESKS)if(TK.ids(d).length<8)fail('desk '+d+' has fewer than 8 rules');
console.log((bad?'FAIL ':'PASS ')+`${all.length} kinds of ticket, ${n} drawn and worked out twice, ${dup} identical`);process.exit(bad?1:0);
