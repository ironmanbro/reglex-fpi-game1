"""Shared helpers for case batches. Usage in batchN.py: from batch import *; add(...); finish()"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.argv = ['x']
exec(open(os.path.join(os.path.dirname(__file__), 'apply.py')).read().split('# ---------- A.')[0])
RGN = 'SEBI (FPI) Regulations, 2019'
MCN = 'SEBI Master Circular for FPIs, DDPs and EFIs (30 May 2024)'
def add(ref, ch, d, title, facts, q, correct, wrong, whynot, why, cite, q1s, q1, q2s='', q2=''):
    """correct: right option text; wrong: 3 wrong options; whynot: 3 reasons. Right option placed by hash of ref."""
    assert ref not in BY, ref
    assert len(wrong) == 3 and len(whynot) == 3 and len(facts) <= 4
    pos = sum(map(ord, ref)) % 4
    opts = list(wrong); opts.insert(pos, correct)
    no = list(whynot); no.insert(pos, None)
    assert len(q1) > 20
    r = dict(ch=ch, d=d, ref=ref, title=title, facts=facts, q=q, opts=opts, ans=pos, why=why, no=no, cite=cite,
             status='live', q1s=q1s, q1=q1, q2s=q2s, q2=q2, as_of='Dec 2026')
    D.append(r); BY[ref] = r
def finish():
    json.dump(D, open('data/questions.json', 'w'), ensure_ascii=False, indent=2)
    print(len(D), 'questions;', sum(1 for r in D if r['status'] == 'live'), 'live')
