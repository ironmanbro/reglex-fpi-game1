"""Rewrite the built-in fallback case list in index.html from tools/data/questions.json.
The game normally loads questions.csv; the fallback only shows if that file cannot load.
Run from the repo root or tools/:  python3 -I tools/sync_fallback.py   (then commit index.html)"""
import json, re, os, itertools
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(root, "tools/data/questions.json")))
live = [c for c in d if c["status"] == "live" and c.get("t") != "secondary" and c.get("q1")]
PER_RANK = 20
out = []
for rank in (1, 2, 3):
    by_ch = {}
    for c in sorted((c for c in live if c["d"] == rank), key=lambda c: c["ref"]):
        by_ch.setdefault(c["ch"], []).append(c)
    picked, seen = [], set()
    queues = [by_ch[ch] for ch in sorted(by_ch)]
    i = 0
    while len(picked) < PER_RANK and any(queues):      # round-robin over chapters, each topic once
        q = queues[i % len(queues)]; i += 1
        while q:
            c = q.pop(0); t = "/".join(c["ref"].split("/")[:2])
            if t not in seen:
                seen.add(t); picked.append(c); break
    out += picked
def conv(c):
    law = [[c.get("q1s", ""), c["q1"]]] + ([[c.get("q2s", ""), c["q2"]]] if c.get("q2") else [])
    return {"ref": c["ref"], "ch": c["ch"], "d": c["d"], "title": c["title"], "facts": c["facts"], "q": c["q"], "opts": c["opts"],
            "ans": c["ans"], "why": c["why"], "no": c["no"], "cite": c["cite"], "law": law, **({"key": c["key"]} if c.get("key") is not None else {})}
line = "let CASES=" + json.dumps([conv(c) for c in out], ensure_ascii=False, separators=(",", ":")) + ";"
p = os.path.join(root, "index.html")
s = open(p, encoding="utf-8").read()
s2, n = re.subn(r"^let CASES=.*$", lambda m: line, s, count=1, flags=re.M)
assert n == 1
open(p, "w", encoding="utf-8").write(s2)
print(len(out), "fallback cases,", len(line) // 1024, "KB")
