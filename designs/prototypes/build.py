import json,re
d=json.load(open('../../tools/data/questions.json'))
pick=[];seen=set()
for dd in (1,2,3):
    n=0
    for c in d:
        if c['status']!='live' or c['d']!=dd or not c.get('q1') or c.get('t')=='secondary': continue
        t='/'.join(c['ref'].split('/')[:2])
        if t in seen: continue
        seen.add(t);n+=1
        pick.append({k:c[k] for k in ('ref','title','ch','d','facts','q','opts','ans','why','no','cite','q1','q1s')})
        if n==4: break
data='const DATA='+json.dumps(pick,ensure_ascii=False)+';'
eng=open('engine.js').read()
for name in ('dossier','terminal','editorial'):
    t=open(name+'.src.html').read()
    open(name+'.html','w').write(t.replace('/*DATA*/',data).replace('/*ENGINE*/',eng))
print(len(pick),'cases')
