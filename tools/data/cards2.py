"""Second card format, for the product-head cases. Cards that rest on the same clause share one source line, so twins stay side by side.

%=REF                              reuse the quote, source and citation of a case already in questions.json
%alias clause :: verbatim quote    a new quote; aliases are in SRC below
@difficulty|key fact (0-based, or -)|kind|title
F label = value ; label = value
Q question
+ right answer
- wrong answer :: why it is wrong        (three of these)
W explanation
kind: T one fact changed, C close call, N numbers, E find the error, R choose the route"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
KIND = {"T": "twin", "C": "close", "N": "numbers", "E": "error", "R": "route"}
SRC = {"fimd": ("RBI Master Direction on Foreign Investment in India, ", "RBI Foreign Investment MD, "),
       "f395": ("FEMA 395, ", "FEMA 395, "),
       "fvci": ("SEBI (Foreign Venture Capital Investors) Regulations, 2000, ", "FVCI Regs 2000, "),
       "fpireg": ("SEBI (Foreign Portfolio Investors) Regulations, 2019, ", "FPI Regs 2019, "),
       "aifmc": ("SEBI Master Circular for AIFs, 3 Jun 2026 (updated 5 Nov 2026), ", "AIF Master Circular, "),
       "mfmc": ("SEBI Master Circular for Mutual Funds, 20 Mar 2026, ", "MF Master Circular, "),
       "pmsmc": ("SEBI Master Circular for Portfolio Managers, 16 Jul 2025, ", "PMS Master Circular, "),
       "pms26": ("SEBI (Portfolio Managers) Regulations, 2026 (in force from 1 April 2027), ", "PMS Regs 2026, "),
       "swsop": ("SWAGAT-FI SOP, 27 May 2026, ", "SWAGAT SOP 27 May 2026, "),
       "icdr": ("SEBI (Issue of Capital and Disclosure Requirements) Regulations, 2018, ", "ICDR Regs 2018, ")}
def parse(text, ch, prefix, start, slot="BDACCADBADBC"):
    old = {c["ref"]: c for c in json.load(open(os.path.join(here, "questions.json"), encoding="utf-8"))}
    out, src, cur = [], None, None
    def close():
        if cur is None: return
        n = len(out); assert len(cur["w"]) == 3 and cur["r"] and cur["why"] and cur["q"] and cur["f"], cur["title"]
        opts = [o for o, _ in cur["w"]]; no = [x for _, x in cur["w"]]
        a = "ABCD".index(slot[n % len(slot)]); opts.insert(a, cur["r"]); no.insert(a, None)
        x = dict(d=cur["d"], ref=f"{prefix}/{start + n}", title=cur["title"], facts=cur["f"], q=cur["q"], opts=opts, ans=a, why=cur["why"], no=no,
                 cite=cur["s"][1], ch=ch, status="live", q1s=cur["s"][0], q1=cur["s"][2], q2s="", q2="", as_of="Dec 2026", kind=KIND[cur["kind"]])
        if cur["key"] is not None: x["key"] = cur["key"]; assert x["key"] < len(x["facts"]), x["title"]
        out.append(x)
    for l in text.strip().splitlines():
        l = l.strip()
        if not l: continue
        t, b = l[0], l[1:].strip()
        if t == "%":
            close(); cur = None
            if b.startswith("="): c = old[b[1:].strip()]; src = (c["q1s"], c["cite"], c["q1"])
            else:
                al, rest = b.split(" ", 1); cl, qt = [y.strip() for y in rest.split("::", 1)]
                src = (SRC[al][0] + cl, SRC[al][1] + cl.replace("Regulation", "Reg"), qt)
        elif t == "@":
            close(); d, k, kd, title = [y.strip() for y in b.split("|", 3)]
            cur = dict(d=int(d), key=None if k == "-" else int(k), kind=kd, title=title, s=src, w=[], r=None, why=None, q=None, f=None)
        elif t == "F": cur["f"] = [[y.strip() for y in p.split("=", 1)] for p in b.split(" ; ")]; assert all(len(p) == 2 for p in cur["f"]), b
        elif t == "Q": cur["q"] = b
        elif t == "+": cur["r"] = b
        elif t == "-": o, w = [y.strip() for y in b.split("::")]; cur["w"].append((o, w))
        elif t == "W": cur["why"] = b
        else: raise ValueError(l)
    close(); return out
