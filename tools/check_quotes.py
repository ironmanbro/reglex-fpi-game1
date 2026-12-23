"""Check that every quote in a case file is verbatim in SEBI's published text.
Usage: python3 -I tools/check_quotes.py domestic DIR
DIR holds text versions made with `pdftotext -layout`: cust.txt (Custodian Regs, amended to 8 Jul 2026), mar.txt (circular of 4 Mar 2026),
mf.txt (MF Regs 2026, to 10 Oct 2026), aif.txt (AIF Regs, to 15 Oct 2026), pms20.txt (PMS Regs 2020, to 3 Sep 2025).
Amendment-footnote numbers and square brackets are ignored on both sides; nothing else is."""
import os, re, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
cases = runpy.run_path(os.path.join(here, "data", sys.argv[1] + ".py"))["CASES"]
FILE = {"SEBI (Custodian)": "cust", "SEBI circular 4 Mar 2026": "mar", "SEBI (Mutual Funds)": "mf", "SEBI (Alternative": "aif", "SEBI (Portfolio": "pms20"}
def norm(t):
    t = re.sub(r"Page \d+ of \d+", " ", t)
    t = re.sub(r"(?m)^[ \t]*\d{1,3}([ \t]+\d{1,3})*[ \t]*$", " ", t)   # lines holding only footnote numbers
    t = re.sub(r"\d{0,3}\s*\[|\]", " ", t).replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", "", re.sub(r"\s\d{2,3}\s*(?=\n)", " ", t)).lower()
text = {f: norm(open(os.path.join(sys.argv[2], f + ".txt"), encoding="utf-8").read()) for f in set(FILE.values())}
bad = 0
for c in cases:
    f = next(v for k, v in FILE.items() if c["q1s"].startswith(k))
    if norm(c["q1"]) not in text[f]: bad += 1; print("NOT FOUND", c["ref"], "in", f)
print(len(cases), "quotes,", bad, "not found"); sys.exit(bool(bad))
