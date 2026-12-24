/* Extra ways to learn: Stamp It, Redacted, A Day on the Desk, Trade Desk, learning paths, what changed, numbers wall, case map.
   Loaded before the main script in index.html and uses its helpers ($, esc, CASES, S, render, begin...) only when called.
   Nothing here touches career rank or the round saved on the server: scores stay on this device. */
const MODES=(()=>{
  const D=MODES_DATA,ROUND_MS=60000,DAY_NAMES=n=>"Day "+(n+1);
  const read=(k,f)=>{try{const v=JSON.parse(lsGet(k)||"null");return v&&typeof v==="object"?v:f;}catch(e){return f;}};
  const save=(k,v)=>lsSet(k,JSON.stringify(v));
  let ix=null,ixOf=null;
  function byRef(ref){if(ixOf!==CASES){ix=new Map(CASES.map(c=>[c.ref,c]));ixOf=CASES;}return ix.get(ref);}
  const calm=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
  const back=t=>`<div class="mtop"><button class="btn ghost small" type="button" data-m="home">← ${t||"Home"}</button></div>`;
  const label=c=>newRules(c)?`<p class="mnew">Under the rules that start on ${newRules(c)}</p>`:"";
  const src=c=>(c.law&&c.law[0]&&c.law[0][0])||c.cite;

  /* a file missed here joins "Review my misses", exactly as in a normal round */
  function miss(ref){const m=memGet();m.cm=m.cm||{};const x=m.cm[ref]||{w:0,r:0};x.w++;x.r=0;x.d=Date.now()+DAY;m.cm[ref]=x;memSet(m);}

  /* ---- files kept for one mode, so that classic rounds don't use them up first ----
     "redact" and "desk": the files their content is written on. "daily": 30 days of five. "stamp": yes or no files.
     Twins, close calls and sums (c.kind) are left for product head rounds, so that pairs stay together.
     Any mode may still deal them once nothing else is left (see freshest in index.html). */
  let hold=null,holdOf=null,daily=null;
  function holds(){
    if(holdOf===CASES)return hold;
    hold=new Map();holdOf=CASES;daily=null;if(CASES.length<400)return hold;
    D.nums.forEach(n=>hold.set(n[0],"redact"));D.days.forEach(d=>d.mails.forEach(m=>hold.set(m.ref,"desk")));
    const order=k=>CASES.filter(c=>!hold.has(c.ref)&&!c.kind&&c.t!==SEC).map(c=>[hash32(k+c.ref),c]).sort((a,b)=>a[0]-b[0]||(a[1].ref<b[1].ref?-1:1)).map(x=>x[1]);
    /* a first round on a product starts with five easy files: always leave it those */
    const easy=PRODUCTS.map(x=>({has:x.has,n:CASES.filter(c=>c.d===1&&x.has(c)&&!hold.has(c.ref)).length})),spare=c=>{if(c.d>1)return true;const a=easy.filter(x=>x.has(c));if(a.some(x=>x.n<=5))return false;a.forEach(x=>{x.n--;});return true;};
    const o=order("daily-"),L=[[1,60],[2,60],[3,30]].map(([d,n])=>{const a=[];for(const c of o)if(a.length<n&&c.d===d&&spare(c))a.push(c);return a;});
    if(L[0].length===60&&L[1].length===60&&L[2].length===30){daily=L;L.flat().forEach(c=>hold.set(c.ref,"daily"));}
    const v={Yes:0,No:0};order("stamp-").forEach(c=>{const x=verdict(c);if(x&&v[x]<45&&spare(c)){v[x]++;hold.set(c.ref,"stamp");}});
    return hold;
  }
  const holder=ref=>holds().get(ref)||"",dailySet=()=>{holds();return daily;};

  /* ---- open a screen: these need the full question bank, never the small built-in set ---- */
  async function open(screen,arg){
    if(S.loading)return;const mine=S;mine.loading=true;const from=S.screen;
    await BANK.ready;applyBank();if(BANK.source!=="questions.csv"){BANK.ready=loadBank();await BANK.ready;applyBank();}
    mine.loading=false;if(S!==mine||S.screen!==from)return;
    if(BANK.source!=="questions.csv"){if(from==="intro"){homeTab("play");$("nameErr").textContent="Could not load the files. Check your connection and try again.";}return;}
    if($("name"))S.name=$("name").value;
    S.marg=arg;go(screen);
  }
  function go(screen){S.screen=screen;S.view=null;render();window.scrollTo({top:0});const h=document.querySelector("#game h2");if(h){h.tabIndex=-1;h.focus({preventScroll:true});}}
  function home(){stopClock();S.screen="intro";render();window.scrollTo({top:0});}
  /* asked by the Home button; false keeps the player here */
  async function leave(){
    const live=(S.screen==="stamp"&&run&&!run.over)||(S.screen==="redact"&&red&&red.log.length&&!red.over)||(S.screen==="trade"&&shift&&shift.log.length&&!shift.over);
    if(!live)return true;
    const was=run&&run.paused;if(run)run.paused=true;
    const id=await askDialog({title:"Leave this round?",body:"Your score for this round will be lost.",choices:[{id:"leave",label:"Leave round"},{id:"keep",label:"Keep playing",primary:true}],cancelId:"keep"});
    if(id==="leave"){stopClock();return true;}
    if(run)run.paused=was;return false;
  }

  /* ================= Stamp It ================= */
  const AGAIN="You have now met every file this game can use, so some of these came round again.";
  let run=null,clock=null;
  function stopClock(){clearInterval(clock);clock=null;}
  const AUX=/^(is|are|can|may|does|do|did|must|will|should|has|have|would)\b/i,COND=/\b(unless|only if|provided|subject to|except)\b/i;
  const flen=c=>c.facts.reduce((n,f)=>n+f[0].length+f[1].length,c.q.length);
  /* only a plain "Yes." or "No." counts. Conditional answers stay out, and so do long files */
  const verdict=c=>{const a=c.opts[c.ans],m=/^(Yes|No)\. /.exec(a);return m&&AUX.test(c.q)&&!COND.test(a)&&flen(c)<=230?m[1]:"";};
  function stampPool(){const p={Yes:[],No:[]};CASES.forEach(c=>{const v=verdict(c);if(v&&c.t!==SEC)p[v].push(c);});return p;}
  function stampNext(){
    const r=run,l=r.log.slice(-2).map(x=>x.v),same=l.length===2&&l[0]===l[1]?l[0]:"";
    let v=Math.random()<.5?"Yes":"No";if(same&&Math.random()<.6)v=same==="Yes"?"No":"Yes";
    const fresh=a=>a.filter(c=>!r.used.has(c.ref));
    let a=fresh(r.pool[v]);if(!a.length)a=fresh(r.pool[v==="Yes"?"No":"Yes"]);if(!a.length)return end("stamp");
    if(a.every(c=>isMet(c.ref))){const o=fresh(r.pool[v==="Yes"?"No":"Yes"]);if(o.some(c=>!isMet(c.ref)))a=o;}   /* a new file matters more than an even mix */
    const f=new Set(freshest(a.map(c=>c.ref),"stamp"));a=a.filter(c=>f.has(c.ref));
    r.c=a[Math.floor(Math.random()*a.length)];if(isMet(r.c.ref))r.again=true;r.used.add(r.c.ref);meet(r.c.ref);r.wrong=null;r.busy=false;stampCard();
  }
  function stampStart(){
    stopClock();
    run={left:ROUND_MS,at:performance.now(),paused:false,log:[],streak:0,top:0,used:new Set(),pool:stampPool(),over:false};
    S.screen="stamp";render();window.scrollTo({top:0});
    clock=setInterval(()=>{const now=performance.now(),d=Math.min(250,now-run.at);run.at=now;   /* a hidden tab barely moves the clock */
      if(S.screen!=="stamp"){stopClock();return;}
      if(run.paused||run.busy)return;run.left-=d;paintClock();if(run.left<=0)end("stamp");},100);
  }
  function paintClock(){const b=$("sbar"),t=$("ssec");if(!b)return;b.style.width=Math.max(0,100*run.left/ROUND_MS)+"%";const s=Math.max(0,Math.ceil(run.left/1000));if(t.textContent!==s+"s")t.textContent=s+"s";b.classList.toggle("low",run.left<10000);}
  function stampScreen(){
    if(!run||run.over)return stampIntro();
    $("game").innerHTML=`<section class="stampit"><div class="timer" id="stimer"><i id="sbar"></i><span id="ssec"></span></div>
      <div class="sline"><span>Stamped right <b id="sok">0</b></span><span id="sstreak"></span></div><div id="scard"></div>
      <div class="sbtns"><button class="btn sno" type="button" id="sno">← No</button><button class="btn syes" type="button" id="syes">Yes →</button></div><div id="sreason" role="status"></div></section>`;
    $("sno").onclick=()=>stampPick("No");$("syes").onclick=()=>stampPick("Yes");
    if(run.c)stampCard();else stampNext();paintClock();
  }
  function stampIntro(){
    const m=read("cdl-stamp",{});
    $("game").innerHTML=`${back()}<article class="folder startfile" data-tab="Stamp It"><h2>Stamp It</h2>
      <p class="prodline">Each file asks a yes or no question. You have 60 seconds.</p>
      <ul class="mlist"><li><b>Swipe right for Yes, left for No.</b> Buttons and arrow keys work too.</li><li>A wrong call stops the clock and shows you the reason.</li><li>Yes and No come up about equally often.</li></ul>
      <div class="row"><button class="btn quick" type="button" id="sgo">Start the clock</button></div>
      <p class="note">${m.best?"Your best: "+m.best+" right in a minute. ":""}Career rank doesn't change here.</p></article>`;
    $("sgo").onclick=stampStart;
  }
  function stampCard(){
    const c=run.c,box=$("scard");if(!box)return;
    $("sok").textContent=run.log.filter(x=>x.ok).length;$("sstreak").textContent=run.streak>1?"Streak "+run.streak:"";
    box.innerHTML=`<article class="folder scard${calm()?"":" enter"}" data-tab="${esc((CH[c.ch]||c.ch).replace(/^.*· /,""))}"><h2>${esc(c.title)}</h2>${label(c)}
      <dl class="evidence">${c.facts.map(([k,v])=>`<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("")}</dl><p class="sq">${esc(c.q)}</p><span class="shint l" aria-hidden="true">No</span><span class="shint r" aria-hidden="true">Yes</span></article>`;
    $("sreason").innerHTML="";["sno","syes"].forEach(i=>{$(i).disabled=false;});
    const el=box.firstElementChild;let x0=null,y0=0,dx=0;
    const move=v=>{dx=v;el.style.transform=v?`translateX(${v}px) rotate(${v/28}deg)`:"";el.dataset.side=v>40?"r":v<-40?"l":"";};
    el.onpointerdown=e=>{if(run.busy||run.paused||e.button)return;x0=e.clientX;y0=e.clientY;el.classList.remove("enter");try{el.setPointerCapture(e.pointerId);}catch(_){}};
    el.onpointermove=e=>{if(x0===null)return;move(e.clientX-x0);};
    el.onpointerup=()=>{if(x0===null)return;x0=null;if(Math.abs(dx)>90)stampPick(dx>0?"Yes":"No");else move(0);};
    el.onpointercancel=()=>{x0=null;move(0);};
  }
  function stampPick(v){
    if(!run||run.over||run.busy||run.paused||!run.c)return;
    const c=run.c,right=verdict(c),ok=v===right,el=$("scard").firstElementChild;run.busy=true;
    run.log.push({ref:c.ref,ok,v:right});["sno","syes"].forEach(i=>{$(i).disabled=true;});
    if(ok){run.streak++;run.top=Math.max(run.top,run.streak);SND.ok(Math.min(4,run.streak-1));$("sok").textContent=run.log.filter(x=>x.ok).length;}
    else{run.streak=0;miss(c.ref);SND.bad();}
    el.insertAdjacentHTML("beforeend",`<div class="stamp ${ok?"ok":"bad"}">${ok?"Right":"Wrong"}</div>`);el.dataset.side="";
    if(ok){el.style.transform=calm()?"":`translateX(${v==="Yes"?46:-46}px) rotate(${v==="Yes"?2:-2}deg)`;const mine=run;setTimeout(()=>{if(run===mine&&!run.over&&S.screen==="stamp")stampNext();},calm()?500:420);return;}
    el.style.transform="";
    $("sreason").innerHTML=`<section class="debrief bad"><h3>The answer is ${right}</h3><p><b>${esc(c.opts[c.ans].replace(/^(Yes|No)\. /,""))}</b></p><p>${esc(c.why)}</p><div><button class="btn" type="button" id="son">Keep going</button></div></section>`;
    $("son").onclick=()=>{run.at=performance.now();stampNext();};$("son").focus({preventScroll:true});$("sreason").scrollIntoView({block:"nearest",behavior:calm()?"auto":"smooth"});
  }
  function end(which){
    stopClock();
    if(which==="stamp"){const n=run.log.filter(x=>x.ok).length,m=read("cdl-stamp",{});run.over=true;run.first=!m.best;run.newBest=n>(m.best||0);
      save("cdl-stamp",{best:Math.max(m.best||0,n)});if(run.log.length)streakBump();go("stampend");}
    else{const n=red.log.filter(x=>x.ok).length,m=read("cdl-redact",{});red.over=true;red.newBest=n>(m.best||0);
      save("cdl-redact",{best:Math.max(m.best||0,n)});streakBump();go("redactend");}
  }
  /* the list of files at the end of any extra mode, each with its rule */
  function filesHTML(log){return `<ol class="revlist">${log.map((h,i)=>{const c=byRef(h.ref);return c?`<li class="revitem"><details><summary><span class="rnum">${i+1}</span><span class="rmark ${h.ok?"ok":"bad"}">${h.ok?"Right":"Missed"}</span><span class="rtitle">${esc(c.title)}</span><span class="rmeta">${esc(CH[c.ch]||c.ch)} · ${esc(c.ref)}</span></summary>
      <div class="rbody"><p class="rq">${esc(c.q)}</p><p class="rwhy"><b>${esc(c.opts[c.ans])}.</b> ${esc(c.why)}</p><div class="law"><p class="sec">What the regulation says</p>${lawHTML(c)}</div><p class="cite">Filed under: ${esc(c.cite)}</p></div></details></li>`:"";}).join("")}</ol>`;}
  function stampEnd(){
    if(!run)return stampIntro();const n=run.log.filter(x=>x.ok).length,b=read("cdl-stamp",{}).best||0;
    $("game").innerHTML=`<section class="panel report"><div class="eyebrow">Stamp It</div><h2>${n} right in a minute</h2>
      <p>${run.log.length?`You stamped ${run.log.length} file${run.log.length>1?"s":""}${run.top>1?", with a best streak of "+run.top:""}. `:"No files stamped this time. "}${run.newBest&&!run.first?"That is your best yet.":b>n?"Your best is "+b+".":""}${n<run.log.length?" The ones you missed will come back in Review my misses.":""}${run.again?" "+AGAIN:""}</p>
      <div class="row"><button class="btn" type="button" id="sagain">Play again</button><button class="btn ghost" type="button" data-m="home">Home</button></div></section>
      ${run.log.length?`<section class="panel review"><h2>Your files</h2>${filesHTML([...run.log].sort((a,b)=>a.ok-b.ok))}</section>`:""}`;
    $("sagain").onclick=stampStart;
  }

  /* ================= Redacted ================= */
  let red=null;
  /* the part of the quote around the hidden number, cut at a clause where there is one nearby */
  function excerpt(q,span){
    const at=q.indexOf(span),stop=at+span.length;let a=Math.max(0,at-190),b=Math.min(q.length,stop+150);
    if(a>0){const m=[...q.slice(a,at).matchAll(/(?:[;:]|[a-z\d)]\.) /g)].pop();a=m&&at-(a+m.index)>50?a+m.index+m[0].length:q.indexOf(" ",a)+1;}
    if(b<q.length){const m=/(?:[;:]|[a-z\d)]\.)(?= )/.exec(q.slice(stop,b));b=m?stop+m.index+m[0].length:q.lastIndexOf(" ",b);}
    return (a>0?"… ":"")+q.slice(a,b).trim()+(b<q.length?" …":"");
  }
  const numQuote=n=>{const c=byRef(n[0]);return c&&c.law&&c.law[0]&&c.law[0][1].includes(n[1])?c.law[0][1]:"";};
  function redactStart(){
    const all=shuffle(D.nums.filter(numQuote)),by=new Map(all.map(n=>[n[0],n])),list=[];
    while(list.length<10&&by.size){const f=freshest([...by.keys()],"redact");if(isMet(f[0])&&list.length>=5&&!isMet(list[0][0]))break;f.slice(0,10-list.length).forEach(r=>{list.push(by.get(r));by.delete(r);});}   /* a short round of new rules beats a full one with repeats */
    red={list,again:list.some(n=>isMet(n[0])),i:0,log:[],picked:null,opts:null,over:false};go("redact");
  }
  function redactScreen(){
    if(!red||red.over||!red.list.length)return redactIntro();
    const n=red.list[red.i],c=byRef(n[0]);if(!red.opts){red.opts=shuffle([n[1],...n[2]]);meet(n[0]);}
    const done=red.picked!==null,ok=done&&red.picked===n[1],parts=excerpt(numQuote(n),n[1]).split(n[1]).map(esc);
    const bar=done?`<mark class="lift">${esc(n[1])}</mark>`:`<span class="ink" role="img" aria-label="blacked out">${"█".repeat(8)}</span>`;
    $("game").innerHTML=`<div class="strip">${red.list.map((_,k)=>`<i class="${red.log[k]?(red.log[k].ok?"ok":"bad"):k===red.i?"cur":""}"></i>`).join("")}</div>
      <div class="law redq"><p class="sec">${esc(src(c))}</p><h2>${esc(n[3])}</h2>${label(c)}<blockquote>${parts.join(bar)}</blockquote></div>
      <p class="q" id="rq">What is under the ink?</p>
      <div class="opts two">${red.opts.map((o,j)=>`<button class="opt${done?o===n[1]?" right":o===red.picked?" wrong":" dim":""}" type="button" data-o="${j}" ${done?"disabled":""}><kbd>${j+1}</kbd><span>${esc(o)}</span></button>`).join("")}</div>
      ${done?`<section class="debrief ${ok?"ok":"bad"}"><h3>${ok?"Right":"Not this time"}: ${esc(n[4])}</h3><p class="cite">${esc(c.title)} · ${esc(c.cite)}</p></section><div class="nextrow"><button class="btn" type="button" id="rnextq">${red.i+1<red.list.length?"Next rule":"See the result"}</button></div>`:""}`;
    document.querySelectorAll("[data-o]").forEach(b=>b.onclick=()=>redactPick(+b.dataset.o));
    if($("rnextq")){$("rnextq").onclick=redactNext;$("rnextq").focus({preventScroll:true});}
  }
  function redactPick(j){if(!red||red.picked!==null||!red.opts||j>=red.opts.length)return;const n=red.list[red.i];red.picked=red.opts[j];const ok=red.picked===n[1];red.log.push({ref:n[0],ok});if(ok)SND.ok(0);else{SND.bad();miss(n[0]);}redactScreen();const d=document.querySelector(".debrief");if(d)d.scrollIntoView({block:"nearest",behavior:calm()?"auto":"smooth"});}
  function redactNext(){red.i++;red.picked=null;red.opts=null;if(red.i>=red.list.length)return end("redact");redactScreen();window.scrollTo({top:0});}
  function redactIntro(){
    const m=read("cdl-redact",{});
    $("game").innerHTML=`${back()}<article class="folder startfile" data-tab="Redacted"><h2>Redacted</h2><p class="prodline">Someone has inked out the number in a real regulation. Work out what it says.</p>
      <ul class="mlist"><li>Up to ten rules, no clock.</li><li>Every line is quoted from the regulation, circular or guideline itself.</li></ul>
      <div class="row"><button class="btn quick" type="button" id="rgo">Start</button></div><p class="note">${m.best?"Your best: "+m.best+" of 10. ":""}Career rank doesn't change here.</p></article>`;
    $("rgo").onclick=redactStart;
  }
  function redactEnd(){
    if(!red)return redactIntro();const n=red.log.filter(x=>x.ok).length;
    $("game").innerHTML=`<section class="panel report"><div class="eyebrow">Redacted</div><h2>${n} of ${red.log.length}</h2><p>${n===red.log.length?"Every number right.":"The rules you missed will come back in Review my misses."}${red.newBest?" That is your best yet.":""}${red.again?" "+AGAIN:""}</p>
      <div class="row"><button class="btn" type="button" id="ragain">Play again</button><button class="btn ghost" type="button" id="rwall">Open the numbers wall</button><button class="btn ghost" type="button" data-m="home">Home</button></div></section>
      <section class="panel review"><h2>Your rules</h2>${filesHTML([...red.log].sort((a,b)=>a.ok-b.ok))}</section>`;
    $("ragain").onclick=redactStart;$("rwall").onclick=()=>open("wall");
  }

  /* ================= highlighter: the number that matters, marked in the quote ================= */
  let mk=null,mkOf=null;
  function mark(t){
    if(mkOf!==CASES){mk=new Map();D.nums.forEach(n=>{const q=numQuote(n);if(q&&!mk.has(q))mk.set(q,n[1]);});mkOf=CASES;}
    const s=mk.get(t);return s?t.split(s).map(esc).join(`<mark>${esc(s)}</mark>`):esc(t);
  }

  /* ================= Numbers wall ================= */
  const GROUPS=[["FPI",/^(ONB|MON|DDO|OBL|KYC|FEE|SWG|GSF|INV)\//],["Domestic custody",/^DOM\//],["MF",/^MFU\//],["AIF",/^AIF\//],["PMS",/^PMS\//],["IPO",/^IPO\//],["FDI",/^FDI\//],["FVCI",/^FVC\//]];
  const wall={g:"FPI",open:new Set()};
  function wallScreen(){
    const re=GROUPS.find(g=>g[0]===wall.g)[1],list=D.nums.filter(n=>re.test(n[0])&&byRef(n[0])),all=list.every(n=>wall.open.has(n[0]));
    $("game").innerHTML=`${back()}<h2 class="mh">Numbers wall</h2><p class="mlede">Limits, fees and deadlines. Say the answer first, then turn the card.</p>
      <div class="chips" role="group" aria-label="Choose an area">${GROUPS.map(g=>`<button class="mchip" type="button" data-g="${g[0]}" aria-pressed="${g[0]===wall.g}">${g[0]}</button>`).join("")}</div>
      <div class="wbar"><span>${list.length} cards</span><button class="linkbtn" type="button" id="wallall">${all?"Turn all cards back":"Turn all cards over"}</button></div>
      <ul class="wall">${list.map(n=>{const c=byRef(n[0]),on=wall.open.has(n[0]);return `<li class="wcard${on?" on":""}"><button type="button" data-w="${esc(n[0])}" aria-expanded="${on}"><span class="wq">${esc(n[3])}</span>${on?`<b class="wa">${esc(n[4])}</b>`:'<span class="wt" aria-hidden="true">Turn</span>'}</button>${on?`${label(c)}<button class="linkbtn" type="button" data-file="${esc(n[0])}">Read the rule</button>`:""}</li>`;}).join("")}</ul>`;
    document.querySelectorAll("[data-g]").forEach(b=>b.onclick=()=>{wall.g=b.dataset.g;wallScreen();const x=document.querySelector(`[data-g="${wall.g}"]`);if(x)x.focus();});
    document.querySelectorAll("[data-w]").forEach(b=>b.onclick=()=>{const r=b.dataset.w;wall.open.has(r)?wall.open.delete(r):wall.open.add(r);wallScreen();const x=document.querySelector(`[data-w="${r}"]`);if(x){x.focus({preventScroll:true});if(!calm())x.parentElement.classList.add("turn");}});
    $("wallall").onclick=()=>{list.forEach(n=>all?wall.open.delete(n[0]):wall.open.add(n[0]));wallScreen();$("wallall").focus();};
  }

  /* ================= What changed ================= */
  const dayMs=on=>Date.parse(on+"T00:00:00+05:30"),nice=on=>new Date(dayMs(on)+IST).toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});
  const soon=x=>dayMs(x.on)>Date.now();
  function changesScreen(){
    const live=D.changes.filter(x=>x.refs.some(byRef)),row=x=>{const s=soon(x),n=x.refs.filter(byRef).length,nw=x.refs.filter(r=>byRef(r)&&!isMet(r)).length,left=Math.ceil((dayMs(x.on)-Date.now())/DAY);
      return `<li class="chg${s?" soon":""}"><p class="chd">${s?"Starts "+nice(x.on)+" · "+(left===1?"tomorrow":"in "+left+" days"):"Since "+nice(x.on)}</p><h3>${esc(x.t)}</h3>
        <div class="ba"><div><span class="lab">${s?"Until then":"Before"}</span><p>${esc(x.was)}</p></div><div class="nw"><span class="lab">${s?"From then":"Now"}</span><p>${esc(x.now)}</p></div></div>
        <button class="btn ghost small" type="button" data-play="chg:${x.id}">${nw?`Practise ${nw} new file${nw>1?"s":""}`:`Go over ${n===1?"this file":"these "+n+" files"} again`}</button></li>`;};
    const a=live.filter(soon).sort((p,q)=>dayMs(p.on)-dayMs(q.on)),b=live.filter(x=>!soon(x)).sort((p,q)=>dayMs(q.on)-dayMs(p.on));
    $("game").innerHTML=`${back()}<h2 class="mh">What changed</h2><p class="mlede">Recent and upcoming rule changes covered by the case files.</p>
      ${a.length?`<h3 class="msub">Coming up</h3><ul class="chgs">${a.map(row).join("")}</ul>`:""}<h3 class="msub">Already in force</h3><ul class="chgs">${b.map(row).join("")}</ul>`;
  }

  /* ================= Case map ================= */
  function mapScreen(){
    const m=memGet(),sv=m.sv||{},cm=m.cm||{};let tot=0,done=0;
    const notes=Object.keys(CH).map(k=>{const t=new Map();CASES.forEach(c=>{if(c.ch!==k)return;const x=topicOf(c),r=t.get(x)||{n:0,ok:0,bad:0};r.n++;if(sv[c.ref])r.ok++;const y=cm[c.ref];if(y&&y.w>0&&y.r<3)r.bad++;t.set(x,r);});
      const v=[...t.values()],n=v.reduce((a,x)=>a+x.n,0),ok=v.reduce((a,x)=>a+x.ok,0),rev=v.filter(x=>x.bad).length;tot+=n;done+=ok;if(!n)return "";
      return `<li><button type="button" class="mnote" data-ch="${k}" aria-label="${esc(CH[k])}: ${ok} of ${n} files cleared${rev?", "+rev+" topics to revisit":""}. Play this area"><b>${esc(CH[k].replace(/^.*· /,""))}</b><span>${ok} of ${n} files</span><span class="pins" aria-hidden="true">${v.map(x=>`<i class="${x.bad?"bad":x.ok===x.n?"all":x.ok?"some":""}"></i>`).join("")}</span></button></li>`;}).join("");
    $("game").innerHTML=`${back()}<h2 class="mh">Case map</h2><p class="mlede">${done} of ${tot} files cleared on this device. Each pin is a topic. Tap a note to play that area.</p>
      <ul class="legend"><li><i></i>Not started</li><li><i class="some"></i>Started</li><li><i class="all"></i>All cleared</li><li><i class="bad"></i>Missed, revisit</li></ul><ul class="cork">${notes}</ul>`;
    document.querySelectorAll("[data-ch]").forEach(b=>b.onclick=()=>play(b.dataset.ch));
  }

  /* ================= Learning paths ================= */
  const paths=()=>read("cdl-paths",{});
  function pathsScreen(){
    const id=S.marg&&D.paths.some(p=>p.id===S.marg)?S.marg:"";
    if(!id){$("game").innerHTML=`${back()}<h2 class="mh">Learning paths</h2><p class="mlede">Seven short days, five files a day. Go at your own pace.</p><ul class="mcards">${D.paths.map(p=>{const n=Object.keys(paths()[p.id]||{}).length;return `<li><button type="button" class="mcard" data-path="${p.id}"><b>${esc(p.t)}</b><span>${esc(p.s)}</span><small>${n?n===7?"Finished":n+" of 7 days done":"7 days"}</small></button></li>`;}).join("")}</ul>`;
      document.querySelectorAll("[data-path]").forEach(b=>b.onclick=()=>{S.marg=b.dataset.path;go("paths");});return;}
    const p=D.paths.find(x=>x.id===id),got=paths()[id]||{},nx=p.days.findIndex((_,i)=>!got[i]);
    $("game").innerHTML=`<div class="mtop"><button class="btn ghost small" type="button" id="pall">← All paths</button></div><h2 class="mh">${esc(p.t)}</h2><p class="mlede">${nx<0?"You have finished this path. Play any day again with new files on the same subject, while there are some.":esc(p.s)+"."}</p>
      <ol class="pdays">${p.days.map((d,i)=>`<li class="${got[i]?"done":i===nx?"next":""}"><span class="pdn">${DAY_NAMES(i)}</span><span class="pdt"><b>${esc(d[0])}</b><small>${got[i]?"Best "+got[i]+" of "+d[1].length:d[1].length+" files"}</small></span><button class="btn${i===nx?"":" ghost"} small" type="button" data-play="path:${id}:${i}" aria-label="${got[i]?"Play again":"Start"} ${DAY_NAMES(i)}, ${esc(d[0])}">${got[i]?"Play again":"Start"}</button></li>`).join("")}</ol>`;
    $("pall").onclick=()=>{S.marg="";go("paths");};
  }
  /* a fixed list of files plays as a normal round: S.chOnly is "L:" plus one of these codes */
  function refsOf(code){const [k,a,b]=code.replace(/^L:/,"").split(":");
    const pk=read("cdl-pick",{});if(pk.code===code&&Array.isArray(pk.refs)&&pk.refs.length&&pk.refs.every(byRef))return pk.refs;
    return base(k,a,b);}
  function base(k,a,b){
    if(k==="chg"){const x=D.changes.find(x=>x.id===a);return x?x.refs:[];}
    if(k==="path"){const x=D.paths.find(x=>x.id===a);return x&&x.days[+b]?x.days[+b][1]:[];}return [];}
  /* what to deal for a path day or a rule change. A file already met is swapped for a new one on the same subject;
     a rule change has only its own files, so it plays the new ones, or all of them when none is new */
  function pick(code){
    const [,k,a,b]=code.split(":"),refs=base(k,a,b).filter(byRef),out=refs.filter(r=>!isMet(r));
    if(k==="chg")return out.length?out:refs;
    const tp=new Set(refs.map(r=>topicOf(byRef(r)))),chs=new Set(refs.map(r=>byRef(r).ch)),later=new Set(D.paths.flatMap(p=>p.days.flatMap(d=>d[1]))),free=f=>shuffle(CASES.filter(c=>f(c)&&!isMet(c.ref)&&!holder(c.ref)&&!later.has(c.ref)&&!refs.includes(c.ref)).map(c=>c.ref));
    const spare=[...free(c=>tp.has(topicOf(c))),...free(c=>chs.has(c.ch)&&!tp.has(topicOf(c)))];
    return refs.map(r=>isMet(r)&&spare.length?spare.shift():r);
  }
  function play(ch){if(ch.startsWith("L:")&&/^L:(path|chg):/.test(ch))save("cdl-pick",{code:ch,refs:pick(ch)});S.prevMode=S.mode;S.mode="classic";S.quick=true;begin(ch);}
  function backTo(){const c=typeof S.chOnly==="string"&&S.chOnly.startsWith("L:")?S.chOnly.split(":"):null;return !c?null:c[1]==="path"?{t:"Back to the path",s:"paths",a:c[2]}:{t:"Back to what changed",s:"changes"};}
  function finished(){const c=typeof S.chOnly==="string"?S.chOnly.split(":"):[];if(c[1]!=="path"||c[0]!=="L"||S.ended)return;const p=paths();p[c[2]]=p[c[2]]||{};p[c[2]][c[3]]=Math.max(+p[c[2]][c[3]]||0,S.correct)||"0";save("cdl-paths",p);}

  /* ================= A Day on the Desk ================= */
  const EFF={ok:{trust:1,risk:0},lax:{trust:0,risk:2},strict:{trust:-2,risk:0}},clamp=v=>Math.max(0,Math.min(10,v));
  /* what happens later when an earlier call was wrong. This is desk practice, not a rule, and the screen says so */
  const LATER={lax:{from:"Internal audit",body:s=>`We checked a sample of today's files. Your call on "${s}" doesn't meet the rule. What will you do?`,a:[["Reverse it today and log the error",{trust:0,risk:-1}],["Fix it quietly and leave no record",{trust:0,risk:1}],["Leave it for the yearly review",{trust:0,risk:2}]],good:"Owning up early keeps a small error small.",bad:"An error with no record looks worse when someone else finds it."},
    strict:{from:"Head of client service",body:s=>`We held up "${s}", but the rule allows it. The person who asked wants to know why. What will you tell them?`,a:[["Apologise, explain the rule and put it right today",{trust:1,risk:0}],["Say that it is our policy",{trust:-1,risk:0}],["Don't reply",{trust:-2,risk:0}]],good:"A plain explanation wins back some trust.",bad:"They now think the desk doesn't know the rule."}};
  let desk=null;
  const deskDay=()=>D.days.find(d=>d.id===desk.id);
  const deskSave=()=>save("cdl-desk",{id:desk.id,pos:desk.pos,log:desk.log,trust:desk.trust,risk:desk.risk,stage:desk.stage,late:desk.late});
  function deskLoad(){const s=read("cdl-desk",null);if(!s||!Array.isArray(s.log)||!D.days.some(d=>d.id===s.id&&s.pos<=d.mails.length))return null;return Object.assign({sent:null,order:null},s);}
  function deskMenu(){
    const best=read("cdl-desk-best",{}),s=deskLoad();
    $("game").innerHTML=`${back()}<h2 class="mh">A Day on the Desk</h2><p class="mlede">Answer the inbox from nine to five. A bad call in the morning can come back in the afternoon.</p>
      <ul class="mcards">${D.days.map(d=>`<li><button type="button" class="mcard" data-day="${d.id}"><b>${esc(d.t)}</b><span>${esc(d.s)}</span><small>${s&&s.id===d.id?"Continue your day":best[d.id]!==undefined?"Your best: "+best[d.id]+" of "+d.mails.length:"About 5 minutes"}</small></button></li>`).join("")}</ul>`;
    document.querySelectorAll("[data-day]").forEach(b=>b.onclick=()=>{const old=deskLoad();desk=old&&old.id===b.dataset.day?old:{id:b.dataset.day,pos:0,log:[],trust:6,risk:0,stage:"mail",late:null,sent:null,order:null};go("desk");});
  }
  const meter=(t,v,c)=>`<div class="dm ${c}"><span>${t}</span><span class="dbar" role="img" aria-label="${t}: ${v} of 10"><i style="width:${v*10}%"></i></span><b>${v}</b></div>`;
  function deskScreen(){
    if(!desk)return deskMenu();
    const d=deskDay(),fu=desk.stage==="late",m=fu?null:d.mails[desk.pos],L=fu?LATER[desk.late.eff]:null,opts=fu?L.a:m.a,c=fu?null:byRef(m.ref),sent=desk.sent;
    if(!desk.order)desk.order=shuffle(opts.map((_,i)=>i));
    const at=fu?desk.late.at:m.at,sub=fu?"About an earlier call":m.sub,eff=sent===null?"":fu?(sent===0?"ok":"lax"):opts[sent][1];
    $("game").innerHTML=`<div class="dtop"><span class="dclock">${at}</span><div class="dms">${meter("Client trust",desk.trust,"tr")}${meter("Audit risk",desk.risk,"ri")}</div></div>
      <div class="strip">${d.mails.map((_,i)=>{const l=desk.log[i];return `<i class="${l?(l.eff==="ok"?"ok":"bad"):i===desk.pos?"cur":""}"></i>`;}).join("")}</div>
      <article class="mail${sent===null&&!calm()?" enter":""}${fu?" late":""}"><p class="mfrom"><b>From</b> ${esc(fu?L.from:m.from)}</p><h2>${esc(sub)}</h2>${c?label(c):""}<p>${esc(fu?L.body(desk.late.sub):m.body)}</p></article>
      <p class="q">${sent===null?"Your reply":"You replied"}</p>
      <div class="opts">${desk.order.map((i,j)=>{const good=fu?i===0:opts[i][1]==="ok";return `<button class="opt${sent===null?"":good?" right":i===sent?" wrong":" dim"}" type="button" data-r="${i}" ${sent===null?"":"disabled"}><kbd>${j+1}</kbd><span>${esc(opts[i][0])}</span></button>`;}).join("")}</div>
      ${sent===null?"":`<section class="debrief ${eff==="ok"?"ok":"bad"}"><h3>${eff==="ok"?"Good call":fu?"That makes it worse":eff==="lax"?"That breaks the rule":"Too strict: the rule allows it"}</h3>
        ${fu?`<p>${esc(eff==="ok"?L.good:L.bad)}</p><p class="note">This is about good desk practice. It isn't a regulation.</p>`:`<p>${termsHTML(c.why)}</p><div class="law"><p class="sec">What the regulation says</p>${lawHTML(c)}</div><span class="cite">Filed under: ${esc(c.cite)}</span>`}</section>
        <div class="nextrow"><button class="btn" type="button" id="dnext">${deskLast()?"End the day":"Next email"}</button></div>`}`;
    document.querySelectorAll("[data-r]").forEach(b=>b.onclick=()=>deskPick(+b.dataset.r));
    if($("dnext")){$("dnext").onclick=deskNext;$("dnext").focus({preventScroll:true});}
  }
  /* mistakes since the last follow-up; checked after the fifth email and at the end of the day */
  const pending=()=>desk.log.map((l,i)=>Object.assign({i},l)).filter(l=>l.eff!=="ok"&&!l.done);
  function deskLast(){const n=deskDay().mails.length;return desk.stage==="late"?desk.pos>=n:desk.pos===n-1&&!pending().length;}
  function deskPick(i){
    if(!desk||desk.sent!==null)return;const fu=desk.stage==="late",m=fu?null:deskDay().mails[desk.pos],o=(fu?LATER[desk.late.eff].a:m.a)[i],e=fu?o[1]:EFF[o[1]];
    desk.sent=i;desk.trust=clamp(desk.trust+e.trust);desk.risk=clamp(desk.risk+e.risk);
    const ok=fu?i===0:o[1]==="ok";if(!fu){desk.log.push({eff:o[1],ref:m.ref});meet(m.ref);if(!ok)miss(m.ref);}
    if(ok)SND.ok(0);else SND.bad();deskScreen();const d=document.querySelector(".debrief");if(d)d.scrollIntoView({block:"nearest",behavior:calm()?"auto":"smooth"});
  }
  function deskAdvance(){
    const d=deskDay(),n=d.mails.length;
    if(desk.stage==="mail"){desk.pos++;const p=pending();
      if((desk.pos===5||desk.pos===n)&&p.length){const x=p.find(l=>l.eff==="lax")||p[0];desk.log.forEach(l=>{l.done=1;});desk.stage="late";desk.late={eff:x.eff,sub:d.mails[x.i].sub,at:desk.pos===n?"16:55":"13:30"};
        if(desk.pos!==n&&desk.late.at>d.mails[desk.pos].at)desk.late.at=d.mails[desk.pos].at;}}
    else{desk.stage="mail";desk.late=null;}
    desk.sent=null;desk.order=null;
  }
  function deskNext(){
    deskAdvance();const n=deskDay().mails.length;
    if(desk.stage==="mail"&&desk.pos>=n){const k=desk.log.filter(l=>l.eff==="ok").length,b=read("cdl-desk-best",{});b[desk.id]=Math.max(b[desk.id]||0,k);save("cdl-desk-best",b);try{localStorage.removeItem("cdl-desk");}catch(e){}streakBump();go("deskend");return;}
    deskSave();deskScreen();window.scrollTo({top:0});
  }
  function deskEnd(){
    if(!desk)return deskMenu();const d=deskDay(),k=desk.log.filter(l=>l.eff==="ok").length,n=desk.log.length,lax=desk.log.filter(l=>l.eff==="lax").length,st=desk.log.filter(l=>l.eff==="strict").length;
    const [t,s]=k===n?["A clean desk","Every reply met the rule. Nothing came back to you."]:desk.risk>=5?["Audit wants a meeting","Too many files went through that shouldn't have."]:desk.trust<=4?["Clients are unhappy","You kept the desk safe, but blocked things the rules allow."]:["A solid day","A few replies to look at again, listed below."];
    $("game").innerHTML=`<section class="panel report"><div class="eyebrow">17:00 · ${esc(d.t)}</div><h2>${t}</h2><p>${s} You got ${k} of ${n} replies right${lax?`, let ${lax} through that broke a rule`:""}${st?`${lax?" and":","} held up ${st} that the rules allow`:""}.</p>
      <div class="dms">${meter("Client trust",desk.trust,"tr")}${meter("Audit risk",desk.risk,"ri")}</div>
      <div class="row"><button class="btn" type="button" id="dmenu">Choose another day</button><button class="btn ghost" type="button" data-m="home">Home</button></div></section>
      <section class="panel review"><h2>Today's rules</h2>${filesHTML(desk.log.map(l=>({ref:l.ref,ok:l.eff==="ok"})).sort((a,b)=>a.ok-b.ok))}</section>`;
    $("dmenu").onclick=()=>{desk=null;go("deskmenu");};
  }

  /* ================= Trade Desk =================
     Tickets come from tickets.js. A rule you get wrong comes back later in the shift with new numbers. */
  let shift=null;const SHIFT=8,BACK=2;
  const deskKey=k=>Object.prototype.hasOwnProperty.call(TICKETS.DESKS,k)?k:"all";
  const tkLaw=k=>k.ref?((byRef(k.ref)||{}).law||[]):k.law,tkCite=k=>k.ref?(byRef(k.ref)||{}).cite||"":k.cite;
  /* every rule on the desk comes up once before any comes up again */
  function deal(d,n){
    const m=read("cdl-trade",{}),bags=m.bags||(m.bags={}),ids=TICKETS.ids(d);let bag=(bags[d]||[]).filter(x=>ids.includes(x));const out=[];
    while(out.length<n){if(!bag.length)bag=shuffle(ids.filter(x=>!out.includes(x)));const last=out.length&&TICKETS._.T.find(t=>t.id===out[out.length-1]).g;
      let j=d==="all"?bag.findIndex(x=>TICKETS._.T.find(t=>t.id===x).g!==last):0;if(j<0)j=0;out.push(bag.splice(j,1)[0]);}
    bags[d]=bag;save("cdl-trade",m);return out;
  }
  function tradeMenu(){
    const m=read("cdl-trade",{}),b=m.best||{},SUB={all:"A bit of everything",trade:"Orders, holdings and bid sizes",money:"Settlement, fees and last dates",tax:"Gains, dividends, STT and stamp duty"};
    $("game").innerHTML=`${back()}<h2 class="mh">Trade Desk</h2><p class="mlede">Eight tickets a shift. Names, amounts and dates are new every time, so remembered answers won't help.</p>
      <ul class="mcards">${Object.keys(TICKETS.DESKS).map(k=>`<li><button type="button" class="mcard" data-desk="${k}"><b>${esc(TICKETS.DESKS[k][0])}</b><span>${SUB[k]}</span><small>${b[k]!==undefined?"Best "+b[k]+" of "+SHIFT:TICKETS.ids(k).length+" kinds of ticket"}</small></button></li>`).join("")}</ul>
      <p class="note">${m.n?num(m.n)+" tickets worked so far. ":""}Every fund and company on a ticket is invented. The tax tickets are for practice, not tax advice. Career rank doesn't change here.</p>`;
    document.querySelectorAll("[data-desk]").forEach(x=>x.onclick=()=>shiftStart(x.dataset.desk));
  }
  const num=n=>Number(n).toLocaleString("en-IN");
  function shiftStart(d){d=deskKey(d);shift={d,q:deal(d,SHIFT).map(id=>({id})),i:0,log:[],back:0,over:false,k:null,sent:null,order:null};go("trade");}
  function tradeScreen(){
    if(!shift||shift.over)return tradeMenu();
    if(!shift.k){shift.k=TICKETS.build(shift.q[shift.i].id);shift.order=shuffle([0,1,2,3]);}
    const k=shift.k,sent=shift.sent,done=sent!==null,ok=sent===0,back2=shift.q[shift.i].again,no=shift.i+1;
    $("game").innerHTML=`<div class="strip">${shift.q.map((_,i)=>`<i class="${shift.log[i]?(shift.log[i].ok?"ok":"bad"):i===shift.i?"cur":""}"></i>`).join("")}</div>
      <article class="slip${done||calm()?"":" enter"}"><p class="sno1"><span>Ticket ${no} of ${shift.q.length}</span><span>${back2?"Same rule, new numbers":esc(TICKETS.DESKS[shift.d][0])}</span></p><h2>${esc(k.t)}</h2>
        <dl class="evidence">${k.facts.map(([a,b])=>`<dt>${esc(a)}</dt><dd>${esc(b)}</dd>`).join("")}</dl><p class="sq"><span>${esc(k.q).replace("income-tax",'<span class="nb">income-tax</span>')}</span></p>${done?`<div class="stamp ${ok?"ok":"bad"}">${ok?"Cleared":"Rejected"}</div>`:""}</article>
      <div class="opts">${shift.order.map((i,j)=>`<button class="opt${done?i===0?" right":i===sent?" wrong":" dim":""}" type="button" data-t="${i}" ${done?"disabled":""}><kbd>${j+1}</kbd><span>${esc(k.opts[i][0])}</span></button>`).join("")}</div>
      ${done?`<section class="debrief ${ok?"ok":"bad"}"><h3>${ok?"Right":"The answer: "+esc(k.opts[0][0])}</h3>${ok?"":`<p><b>${esc(k.opts[sent][1])}</b></p>`}
        <h4>How it works out</h4><ol class="work">${k.work.map(w=>`<li>${esc(w)}</li>`).join("")}</ol>${k.note?`<p class="note">${esc(k.note)}</p>`:""}
        <div class="law"><p class="sec">What the ${k.g==="tax"?"law":"regulation"} says</p>${tkLaw(k).map(([a,t])=>`<p class="lsrc">${esc(a)}</p><blockquote>${mark(t)}</blockquote>`).join("")}${k.fii?`<p class="note">${esc(k.fii)}</p>`:""}</div><span class="cite">Filed under: ${esc(tkCite(k))}</span></section>
        <div class="nextrow"><button class="btn" type="button" id="tnext">${shift.i+1<shift.q.length?"Next ticket":"End the shift"}</button></div>`:""}`;
    document.querySelectorAll("[data-t]").forEach(b=>b.onclick=()=>tradePick(+b.dataset.t));
    if($("tnext")){$("tnext").onclick=tradeNext;$("tnext").focus({preventScroll:true});}
  }
  function tradePick(i){
    if(!shift||shift.sent!==null||!shift.k)return;const ok=i===0,q=shift.q[shift.i];shift.sent=i;shift.log.push({id:q.id,ok,again:!!q.again,t:shift.k.t,a:shift.k.opts[0][0],q:shift.k.q,facts:shift.k.facts});
    if(!ok&&!q.again&&shift.back<BACK){shift.back++;shift.q.splice(Math.min(shift.q.length,shift.i+3),0,{id:q.id,again:true});}
    if(ok)SND.ok(0);else SND.bad();const m=read("cdl-trade",{});m.n=(m.n||0)+1;save("cdl-trade",m);
    tradeScreen();const d=document.querySelector(".debrief");if(d)d.scrollIntoView({block:"nearest",behavior:calm()?"auto":"smooth"});
  }
  function tradeNext(){
    shift.i++;shift.k=null;shift.sent=null;shift.order=null;
    if(shift.i>=shift.q.length){const n=shift.log.filter(x=>x.ok&&!x.again).length,m=read("cdl-trade",{}),b=m.best||(m.best={});shift.over=true;shift.newBest=b[shift.d]!==undefined&&n>b[shift.d];b[shift.d]=Math.max(b[shift.d]||0,n);save("cdl-trade",m);streakBump();go("tradeend");return;}
    tradeScreen();window.scrollTo({top:0});
  }
  function tradeEnd(){
    if(!shift)return tradeMenu();const n=shift.log.filter(x=>x.ok&&!x.again).length,ag=shift.log.filter(x=>x.again),fx=ag.filter(x=>x.ok).length;
    $("game").innerHTML=`<section class="panel report"><div class="eyebrow">Trade Desk · ${esc(TICKETS.DESKS[shift.d][0])}</div><h2>${n} of ${SHIFT} right first time</h2>
      <p>${ag.length?`${ag.length===1?"One rule":ag.length+" rules"} came back with new numbers, and you got ${ag.length===1?fx?"it right":"it wrong again":fx+" right"}. `:n===SHIFT?"A clean shift. ":""}${shift.newBest?"That is your best on this desk.":""}</p>
      <div class="row"><button class="btn" type="button" id="tagain">Another shift</button><button class="btn ghost" type="button" id="tmenu">Change desk</button><button class="btn ghost" type="button" data-m="home">Home</button></div></section>
      <section class="panel review"><h2>Your tickets</h2><ol class="revlist">${[...shift.log].sort((a,b)=>a.ok-b.ok).map((h,i)=>`<li class="revitem"><details><summary><span class="rnum">${i+1}</span><span class="rmark ${h.ok?"ok":"bad"}">${h.ok?"Right":"Missed"}</span><span class="rtitle">${esc(h.t)}</span><span class="rmeta">${h.again?"Same rule, new numbers":""}</span></summary>
        <div class="rbody"><p>${h.facts.map(([a,b])=>`<b>${esc(a)}:</b> ${esc(b)}`).join("<br>")}</p><p class="rq">${esc(h.q)}</p><p class="rwhy"><b>${esc(h.a)}</b></p></div></details></li>`).join("")}</ol></section>`;
    $("tagain").onclick=()=>shiftStart(shift.d);$("tmenu").onclick=()=>go("tickets");
  }

  /* ---- home page cards ---- */
  const ICON={trade:'<path d="M5 2h14v20l-2.3-1.6L14.4 22 12 20.4 9.6 22l-2.3-1.6L5 22zm3 5v2h8V7zm0 4v2h8v-2zm0 4v2h5v-2z"/>',stamp:'<path d="M9 3h6v5l2 5H7l2-5zM5 16h14v3H5z"/>',redact:'<path d="M4 5h16v2H4zM4 10h7v4H4zM13 11h7v2h-7zM4 17h12v2H4z"/>',desk:'<path d="M3 5h18v14H3zm2 3v9h14V8l-7 5z"/>'};
  const icon=k=>`<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="currentColor">${ICON[k]}</svg>`;
  function playCards(){
    const s=read("cdl-stamp",{}).best,r=read("cdl-redact",{}).best,k=deskLoad(),t=(read("cdl-trade",{}).best||{}).all;
    return `<section class="gmodes" aria-label="Quick games"><span class="lab">Quick games</span><div class="grow">${[["tickets","Trade Desk","Orders, settlements and tax",t!==undefined?"Best "+t+" of 8":""],["stamp","Stamp It","Yes or no? 60 seconds",s?"Best "+s:""],["redact","Redacted","Find the hidden number",r?"Best "+r+" of 10":""],["deskmenu","A Day on the Desk","Run the inbox, 9 to 5",k?"Continue":""]].map(([m,t,d,b])=>`<button class="gcard" type="button" data-mode="${m}">${icon(m==="deskmenu"?"desk":m==="tickets"?"trade":m)}<span><b>${t}</b><small>${d}${b?" · "+b:""}</small></span></button>`).join("")}</div></section>`;
  }
  function learnCards(){
    const n=D.changes.filter(soon).length,g=paths(),done=Object.values(g).reduce((a,x)=>a+Object.keys(x).length,0);
    return `<ul class="mcards">${[["paths","Learning paths","Seven short days on one subject",done?done+" day"+(done>1?"s":"")+" done":"3 paths"],["changes","What changed","Old rule, new rule, and files to practise",n?n+" coming up":"Up to date"],["wall","Numbers wall","Limits, fees and deadlines on cards",D.nums.length+" cards"],["map","Case map","See which topics you have covered","All areas"]].map(([m,t,d,b])=>`<li><button type="button" class="mcard" data-mode="${m}"><b>${t}</b><span>${d}</span><small>${b}</small></button></li>`).join("")}</ul>`;
  }

  const SCREENS={tickets:tradeMenu,trade:tradeScreen,tradeend:tradeEnd,stamp:stampScreen,stampend:stampEnd,redact:redactScreen,redactend:redactEnd,wall:wallScreen,changes:changesScreen,map:mapScreen,paths:pathsScreen,deskmenu:deskMenu,desk:deskScreen,deskend:deskEnd};
  const LINKS={trade:"tickets",stamp:"stamp",redacted:"redact",desk:"deskmenu",paths:"paths",changes:"changes",numbers:"wall",map:"map"};
  document.addEventListener("click",e=>{
    const t=e.target.closest&&e.target.closest("[data-mode],[data-m=home],[data-play],[data-file]");if(!t||typeof S==="undefined"||!S)return;
    if(t.dataset.mode){if(t.dataset.mode==="stamp")run=null;if(t.dataset.mode==="redact")red=null;open(t.dataset.mode);}
    else if(t.dataset.m==="home")home();
    else if(t.dataset.play)play("L:"+t.dataset.play);
    else openStudy(t.dataset.file,S.screen);
  });
  document.addEventListener("keydown",e=>{
    if(typeof S==="undefined"||!S||$("dlg")||e.ctrlKey||e.metaKey||e.altKey||e.repeat)return;
    if(S.screen==="stamp"&&run&&!run.over){if(e.key==="ArrowLeft"||e.key.toLowerCase()==="n"){e.preventDefault();stampPick("No");}else if(e.key==="ArrowRight"||e.key.toLowerCase()==="y"){e.preventDefault();stampPick("Yes");}}
    else if(/^[1-4]$/.test(e.key)){if(S.screen==="redact")redactPick(+e.key-1);else if(S.screen==="trade"){if(shift&&shift.order&&shift.sent===null)tradePick(shift.order[+e.key-1]);}else if(S.screen==="desk"&&desk&&desk.sent===null&&desk.order&&desk.order[+e.key-1]!==undefined)deskPick(desk.order[+e.key-1]);}
  });
  return {holder,dailySet,has:s=>Object.prototype.hasOwnProperty.call(SCREENS,s),render:s=>SCREENS[s](),open,leave,refsOf,backTo,finished,mark,playCards,learnCards,LINKS,go,
    _test:{verdict,stampPool,excerpt,numQuote,run:()=>run,red:()=>red,desk:()=>desk,shift:()=>shift,holds,end}};
})();
