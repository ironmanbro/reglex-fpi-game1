"""Turns a plain-text card list into case records, so long batches stay readable. Used by the *_more.py files.

@REF | difficulty | key fact (0-based, or -) | title
F label = value ; label = value
Q question
+ right answer
- wrong answer :: why it is wrong        (three of these)
W explanation
S clause :: verbatim quote"""
def parse(text, ch, source, short, slot):
    out = []
    for block in text.strip().split("\n@"):
        L = [l.rstrip() for l in block.lstrip("@").splitlines() if l.strip()]
        ref, d, key, title = [x.strip() for x in L[0].split("|", 3)]
        g = lambda k: [l[2:].strip() for l in L[1:] if l.startswith(k + " ")]
        (f,), (q,), (right,), wrong, (why,), (src,) = g("F"), g("Q"), g("+"), g("-"), g("W"), g("S")
        assert len(wrong) == 3 and len(L) == 9, ref
        opts, no = map(list, zip(*[[y.strip() for y in w.split("::")] for w in wrong]))
        a = "ABCD".index(slot[len(out) % len(slot)]); opts.insert(a, right); no.insert(a, None)
        clause, quote = [x.strip() for x in src.split("::", 1)]
        x = dict(d=int(d), ref=ref, title=title, facts=[[y.strip() for y in p.split("=", 1)] for p in f.split(" ; ")], q=q, opts=opts, ans=a,
                 why=why, no=no, cite=short + clause.replace("Regulation", "Reg"), ch=ch, status="live", q1s=source + clause, q1=quote, q2s="", q2="", as_of="Dec 2026")
        if key != "-": x["key"] = int(key); assert x["key"] < len(x["facts"]), ref
        out.append(x)
    return out
