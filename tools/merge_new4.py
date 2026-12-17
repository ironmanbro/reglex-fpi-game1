import json,re,sys,runpy
mod=sys.argv[1] if len(sys.argv)>1 else "data/new4_fdi_fvci.py"
ns=runpy.run_path(mod); Q=ns["Q"]
def norm(s): return re.sub(r"\s+"," ",re.sub(r"\[\d+\]|\*","",s)).replace("’","'").replace("‘","'").replace("“","\"").replace("”","\"").strip()
src={k:norm(open(f"/tmp/ax/src/{f}").read()) for k,f in [("fdi","fdi.txt"),("pn2","pn2.txt"),("fvc","fvc.txt"),("rbidir","rbidir.txt"),("rbipr","rbipr.txt"),("fe5","fe5.txt")]}
src={k:re.sub(r"Consolidated FDI Policy 2020 Department for Promotion of Industry and Internal Trade \d+ ","",v) for k,v in src.items()}
bad=0
for q in Q:
    s=src[q.pop("src")]
    if norm(q["q1"]) not in s: print("QUOTE MISS",q["ref"],q["q1"][:60]); bad+=1
    assert q["no"][q["ans"]] is None and len(q["opts"])==4 and len(q["no"])==4 and len(q["facts"])<=4,q["ref"]
if bad: sys.exit(1)
d=json.load(open("data/questions.json")); have={x["ref"] for x in d}
dup=[q["ref"] for q in Q if q["ref"] in have]
assert not dup,dup
d+=Q; json.dump(d,open("data/questions.json","w"),ensure_ascii=False,indent=1); print("added",len(Q),"total",len(d))
