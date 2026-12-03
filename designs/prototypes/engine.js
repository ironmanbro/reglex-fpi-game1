const {useState,useEffect,useRef,useMemo,useCallback}=React;
const TIERS={1:"Rookie",2:"Detective",3:"Inspector"};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const pin6=()=>String(Math.floor(100000+Math.random()*900000));
function useGame(){
  const [g,setG]=useState({screen:"landing",mode:"solo",tier:2,cases:[],perms:[],i:0,picked:null,hist:[],score:0,streak:0});
  const begin=(tier,mode="solo")=>{const cases=shuffle(DATA.filter(c=>c.d===tier)).slice(0,4);setG({screen:"play",mode,tier,cases,perms:cases.map(()=>shuffle([0,1,2,3])),i:0,picked:null,hist:[],score:0,streak:0});};
  const cur=g.cases[g.i]?{c:g.cases[g.i],perm:g.perms[g.i]}:null;
  /* j = position on screen, or -1 for escalate / time out */
  const pick=j=>setG(s=>{if(s.picked!==null)return s;const c=s.cases[s.i],k=j<0?-1:s.perms[s.i][j],ok=k===c.ans;
    const pts=ok?100*c.d+Math.min(100,25*s.streak):0;
    return {...s,picked:k,score:s.score+pts,streak:ok?s.streak+1:0,hist:[...s.hist,{c,perm:s.perms[s.i],picked:k,ok,pts,timeout:j<0}]};});
  const next=()=>setG(s=>s.i+1>=s.cases.length?{...s,screen:"results"}:{...s,i:s.i+1,picked:null});
  const go=screen=>setG(s=>({...s,screen}));
  return {g,cur,begin,pick,next,go};
}
/* simulated desk mates for the multiplayer mock-ups: no server, scores are invented */
const BOTS=["K. Rao","M. Iyer","S. Kapoor","A. Menon","J. Dsouza"];
function useBots(active,mine){
  const [b,setB]=useState(()=>BOTS.map((n,i)=>({n,s:0,d:0,id:i})));
  useEffect(()=>{if(!active)return;const t=setInterval(()=>setB(x=>x.map(p=>{const d=Math.random()<.65?[100,200,300][Math.floor(Math.random()*3)]:0;return {...p,s:p.s+d,d};})),1800);return()=>clearInterval(t);},[active]);
  const rows=[...b.map(p=>({n:p.n,s:p.s,d:p.d,me:false})),{n:"YOU",s:mine,d:0,me:true}].sort((a,c)=>c.s-a.s);
  return rows;
}
const hlOf=c=>(c.q1||"");
const gridOf=hist=>hist.map(h=>h.timeout?"⬛":h.ok?"🟩":"🟥").join("");
