import json,re,glob,sys
sys.path.insert(0,'revamp')
S='/tmp/claude-0/-home-user/5952e96f-a04c-5a78-9727-cdbfcd84a9c2/scratchpad/src/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
SRC={'REGS':flat(S+'regs_cons.txt'),'MC':flat(S+'mc2024.txt'),
     'CIRC':' '.join(flat(f) for f in glob.glob(S+'circ/*.txt'))+' '+flat(S+'swagat_a.txt')}
def words(s): 
    s=re.sub(r'Page \d+ of \d+','',s); s=re.sub(r'\d+\s*\[|\]|\*\*\*','',s)
    return re.sub(r'[^a-z]+',' ',s.lower()).split()
def nums(s):
    s=re.sub(r'Page \d+ of \d+','',s)
    return re.findall(r'\d[\d,\.]*\d|\d',re.sub(r'(\d+)\s*\[','[',s))
def classify(q):
    ow=words(q)
    if len(ow)<4: return 'short',None
    best=None
    for name,txt in SRC.items():
        T=txt
        key=' '.join(q.split()[:4]); i=T.find(key)
        while i>=0:
            seg=T[i:i+len(q)+400]; sw=words(seg)
            # does old word sequence appear contiguous in seg words (allowing inserted footnote noise)?
            if ' '.join(ow) in ' '.join(sw):
                # numeric check on matching text
                on=[x for x in nums(q) if len(x)>1]
                sn=nums(seg[:len(q)+40])
                miss=[x for x in on if x not in sn]
                return ('SAME' if not miss else 'NUMDIFF:'+','.join(miss)),name
            best=best or (name)
            i=T.find(key,i+1)
    return 'CHANGED' ,best
if __name__=='__main__':
    d=json.load(open('data/questions.json'))
    out={}
    for r in d:
        for k in ('q1','q2'):
            q=r.get(k)
            if q: 
                c,n=classify(q); out.setdefault(c.split(':')[0],[]).append((r['ref'],k,c,n))
    for k,v in out.items(): print(k,len(v))
    for k in ('CHANGED','NUMDIFF','short'):
        for x in out.get(k,[]): print(k,x)
