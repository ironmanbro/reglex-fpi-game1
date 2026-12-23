"""Merge a case file (tools/data/<name>.py with CASES) into tools/data/questions.json. Existing refs are replaced.
Run from the repo root:  python3 -I tools/add_cases.py domestic   then rebuild with build_question_bank.py"""
import json, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(here, "data", "questions.json")
raw = open(path, encoding="utf-8").read(); d = json.loads(raw)
new = runpy.run_path(os.path.join(here, "data", sys.argv[1] + ".py"))["CASES"]
refs = [c["ref"] for c in new]
assert len(refs) == len(set(refs)), "duplicate ref"
for c in new:
    assert len(c["opts"]) == 4 == len(set(c["opts"])) and len(c["no"]) == 4 and c["no"][c["ans"]] is None and all(c["no"][i] for i in range(4) if i != c["ans"]), c["ref"]
    assert 1 <= c["d"] <= 3 and len(c["facts"]) <= 4 and c["q1"] and c["q1s"], c["ref"]
d = [c for c in d if c["ref"] not in set(refs)] + new
indent = 1 if raw.startswith("[\n ") else None
open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=indent))
print(len(new), "merged,", len(d), "total")
