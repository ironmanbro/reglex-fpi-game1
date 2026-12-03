"""Locate a quote inside the Master Circular text and return (part, para) from its headings."""
import re
def norm(s): return re.sub(r'[^a-z0-9]+','',s.lower())
class MC:
    def __init__(self,path):
        self.lines=open(path,encoding='utf-8').read().split('\n')
        toc=[];part=None
        for l in self.lines[75:145]:
            m=re.match(r'\s*PART ([ABCD])\b',l)
            if m: part=m.group(1); continue
            m=re.match(r'\s+(\d{1,2})\.\s+(.+?)\s*\.{3,}|\s+(\d{1,2})\.\s+(.+?)\s*$',l)
            if part and m:
                n=m.group(1) or m.group(3); t=(m.group(2) or m.group(4)).strip(' .')
                toc.append((part,int(n),t))
        heads=[];i0=145;pi=None
        for i in range(i0,len(self.lines)):
            l=self.lines[i]
            m=re.match(r'\s*PART ([ABCD])\b',l)
            if m: pi=m.group(1); heads.append((i,pi,0,'PART')); continue
            m=re.match(r'\s{0,3}(\d{1,2})\.\s+(\S.*)',l)
            if m and pi:
                n=int(m.group(1)); t=norm(m.group(2))[:18]
                for (p,tn,tt) in toc:
                    if p==pi and tn==n and norm(tt)[:18]==t: heads.append((i,pi,n,tt)); break
        self.heads=heads
        txt=[];self.off=[]
        for i,l in enumerate(self.lines):
            for ch in l: pass
        # char-offset map on normalized stream
        self.stream='';self.map=[]
        for i,l in enumerate(self.lines):
            n=norm(l); self.stream+=n; self.map+= [i]*len(n)
    def locate(self,quote):
        n=norm(quote)
        k=self.stream.find(n)
        if k<0: k=self.stream.find(n[:60])
        if k<0: return None
        line=self.map[k]
        cur=None
        for (i,p,n_,t) in self.heads:
            if i<=line and n_>0: cur=(p,n_,t)
        return cur
