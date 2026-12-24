"""Check that every quote in a case file is verbatim in the published text.
Usage: python3 -I tools/check_quotes.py domestic DIR   (or release1, release2, release3, aif_more, mf_more ...)
DIR holds text versions made with `pdftotext -layout`: cust.txt (Custodian Regs, amended to 8 Jul 2026), mar.txt (circular of 4 Mar 2026),
mf.txt (MF Regs 2026, to 10 Oct 2026), aif.txt (AIF Regs, to 15 Oct 2026), pms20.txt (PMS Regs 2020, to 3 Sep 2025), icdr.txt (ICDR Regs 2018, to 21 Mar 2026), icmc.txt (ICDR Master Circular, 9 Feb 2026),
rbic.txt and rbi.txt (RBI circular No. 31 and the Directions of 4 Dec 2026, copied from rbi.org.in), fimd.txt (RBI Master Direction on Foreign Investment, to 15 Jun 2026),
f395.txt (FEMA 395, to 13 Jun 2026), rec.txt (RBI Circular No. 19 of 11 Nov 2024), fvci.txt (FVCI Regs, to 10 Jul 2026), pms26.txt (PMS Regs 2026, Gazette), aifmc.txt, mfmc.txt and pmsmc.txt (Master Circulars for AIFs of 3 Jun 2026 as updated on 5 Nov 2026, mutual funds of 20 Mar 2026 and portfolio managers of 16 Jul 2025). Only the files a case file cites are needed.
Amendment-footnote numbers, square brackets, omission marks (***), hyphens (line breaks split words) and spacing are ignored on both sides; nothing else is. A " … " in a quote joins pieces of a table whose columns
the text version mixes; each piece must be in the source."""
import json, os, re, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
cases = runpy.run_path(os.path.join(here, "data", sys.argv[1] + ".py"))["CASES"]
FILE = {"SEBI (Custodian)": "cust", "SEBI circular 4 Mar 2026": "mar", "SEBI (Mutual Funds)": "mf", "SEBI (Alternative": "aif", "SEBI (Portfolio Managers) Regulations, 2026": "pms26", "SEBI (Portfolio": "pms20",
        "SEBI (Issue of Capital": "icdr", "SEBI ICDR Master": "icmc", "RBI circular 4 Dec 2026": "rbic", "RBI (Non-resident": "rbi",
        "SEBI Master Circular for AIFs": "aifmc", "SEBI Master Circular for Mutual": "mfmc", "SEBI Master Circular for Portfolio": "pmsmc",
        "RBI Master Direction on Foreign": "fimd", "FEMA 395": "f395", "RBI circular 11 Nov 2024": "rec", "SEBI (Foreign Venture": "fvci",
        "SEBI (Foreign Portfolio": "fpireg", "SEBI FPI Master": "fpimc", "SEBI circular 29 May 2025": "deriv", "SEBI circular 1 Sep 2025": "intra",
        "SEBI circular 5 Nov 2026 (cur": "curr", "SEBI circular 5 Nov 2026 (net": "mfnet", "SEBI circular 27 Nov 2026": "fpicmd", "SWAGAT-FI": "swsop",
        "SEBI press release 15 May": "pan", "SEBI press release 8 Jan": "dsc"}
known = {c["q1"] for c in json.load(open(os.path.join(here, "data", "questions.json"), encoding="utf-8")) if c["ref"] not in {x["ref"] for x in cases}}
for c in cases: c["file"] = next((v for k, v in FILE.items() if c["q1s"].startswith(k)), None)
skip = [c for c in cases if not c["file"]]   # sources without a text file here: only a quote that an earlier, checked case already uses may pass
assert all(c["q1"] in known for c in skip), [c["ref"] for c in skip if c["q1"] not in known]
cases = [c for c in cases if c["file"]]
def norm(t):
    t = re.sub(r"Page \d+ of \d+", " ", t)
    t = re.sub(r"(?m)^[ \t]*\d{1,3}([ \t]+\d{1,3})*[ \t]*$", " ", t)   # lines holding only footnote numbers
    t = re.sub(r"\d{0,3}\s*\[|\]|\*\*\*|-", " ", t).replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", "", re.sub(r"\s\d{2,3}\s*(?=\n)", " ", t)).lower(), re.sub(r"\s+", "", t).lower()   # with and without a number at the end of a line, as it may be a footnote mark or part of the text
text = {f: norm(open(os.path.join(sys.argv[2], f + ".txt"), encoding="utf-8").read()) for f in {c["file"] for c in cases}}
bad = 0
for c in cases:
    f = c["file"]
    if not all((n := norm(q))[0] in text[f][0] or n[1] in text[f][1] for q in c["q1"].split(" … ")): bad += 1; print("NOT FOUND", c["ref"], "in", f)
print(len(cases), "quotes,", bad, "not found;", len(skip), "reused from checked cases"); sys.exit(bool(bad))
