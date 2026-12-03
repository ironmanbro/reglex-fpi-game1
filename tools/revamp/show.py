import json,sys,re
S='/tmp/claude-0/-home-user/5952e96f-a04c-5a78-9727-cdbfcd84a9c2/scratchpad/src/'
d={r['ref']+('#'+str(i) if False else ''):r for i,r in enumerate(json.load(open('data/questions.json')))}
L="ABCD"
def flat(p): return re.sub(r'\s+',' ',open(S+p).read())
mc=flat('mc2024.txt'); regs=flat('regs_cons.txt')
for ref in sys.argv[1:]:
    r=d[ref]
    print(f"##### {ref} ch={r['ch']} d={r['d']} | {r['title']}")
    print("FACTS:",'; '.join(f"{a}: {b}" for a,b in r['facts']))
    print("Q:",r['q'])
    for i,o in enumerate(r['opts']): print(f" {L[i]}{'*' if i==r['ans'] else ' '} {o}")
    print("WHY:",r['why'][:600]); print("CITE:",r['cite'])
    q=re.sub(r'\s+',' ',r['q1']); src=regs if 'FPI) Regulations' in r['q1s'] else mc
    w=q.split(); k=src.find(' '.join(w[:4]))
    print("CURRENT TEXT:",src[k:k+900] if k>=0 else "<not found>"); print()
