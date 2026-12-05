#!/usr/bin/env python3 -I
"""Measure how often the correct option is the longest. Usage: check_option_length.py [--max 0.35] [--worst N]"""
import json,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(HERE,'data','questions.json'),encoding='utf-8'))
live=[c for c in d if c.get('status','live')=='live']
def stats(c):
    L=[len(o) for o in c['opts']];a=c['ans'];o=[l for i,l in enumerate(L) if i!=a]
    return L[a]/(sum(o)/len(o)), L[a]>max(o), L[a]-max(o)
rows=[(stats(c),c) for c in live]
longest=sum(1 for s,c in rows if s[1])/len(rows)
mean=sum(s[0] for s,c in rows)/len(rows)
print(f"live {len(rows)}  correct-is-longest {longest:.1%}  mean ratio {mean:.2f}")
a=sys.argv
if '--worst' in a:
    n=int(a[a.index('--worst')+1])
    for s,c in sorted(rows,key=lambda r:-r[0][0])[:n]:print(f"{s[0]:.2f}",c['ref'])
if '--max' in a and longest>float(a[a.index('--max')+1]):
    print("FAIL: too many cards where the correct option is longest");sys.exit(1)
