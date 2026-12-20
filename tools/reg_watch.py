#!/usr/bin/env python3
"""Regulation watch: lists new SEBI circulars and RBI notifications that may touch FPI, FDI or FVCI rules,
and says whether the game's bank already cites their date. Plain HTTP only, no login, no CAPTCHA bypass.

  python3 tools/reg_watch.py            # report items not seen before, then remember them
  python3 tools/reg_watch.py --all      # report every relevant item currently listed
  python3 tools/reg_watch.py --no-save  # report without updating tools/data/regwatch_seen.json

Sources read (public listing pages): SEBI circulars; RBI notifications.
NOT covered (need a manual look, see CHECKLIST below): DPIIT press notes (page is JavaScript-rendered),
SEBI regulations and master-circular listings (loaded by POST), Gazette notifications, SEBI board decisions.
"""
import html, json, os, re, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
SEEN = os.path.join(HERE, "data", "regwatch_seen.json")
BANK = os.path.join(HERE, "data", "questions.json")
SOURCES = [
 ("SEBI circular", "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=1&ssid=7&smid=0"),
 ("RBI notification", "https://www.rbi.org.in/scripts/NotificationUser.aspx"),
]
KEYS = re.compile(r"foreign portfolio|\bFPIs?\b|foreign investor|foreign venture|\bFVCI|non-resident|person resident outside|\bPROI|"
  r"\bNRIs?\b|\bOCIs?\b|foreign exchange management|\bFEMA\b|debt instruments|non-debt|SWAGAT|offshore derivative|\bODIs?\b|"
  r"depositor|custodian|KYC|net settlement|commodity derivatives|FATCA|beneficial owner|investor group|disclosure framework", re.I)
CHECKLIST = ["DPIIT press notes: https://www.dpiit.gov.in (FDI policy > Press Notes)",
 "SEBI regulations and master circulars: https://www.sebi.gov.in/legal/regulations.html and /legal/master-circulars.html",
 "SEBI board meeting outcomes and press releases (e.g. the 22 Dec 2026 board meeting on FPI disclosures)",
 "Gazette of India: NDI Rules amendments (Ministry of Finance), FPI/FVCI amendment regulations",
 "RBI Master Directions and A.P. (DIR) circulars not on the notifications page"]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "reglex-reg-watch"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")

def rows(page, kind):
    cur, out = "", []
    for m in re.finditer(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1)))).strip()
        if re.fullmatch(r"[A-Z][a-z]{2} \d\d, 20\d\d", t): cur = t; continue
        h = re.search(r"href=[\"']([^\"']+)", m.group(1))
        d = re.match(r"([A-Z][a-z]{2} \d\d, 20\d\d)\s+(.*)", t)
        if kind == "SEBI circular" and d: cur, t = d.group(1), d.group(2)
        if cur and len(t) > 12 and h:
            out.append({"kind": kind, "date": cur, "title": re.sub(r"\s*\d+ kb$", "", t)[:200], "url": h.group(1)})
    return out

def bank_cites():
    return " ".join((x.get("cite", "") + " " + x.get("q1s", "")) for x in json.load(open(BANK)))

def short(date):  # "Dec 04, 2026" -> "4 Dec 2026"
    m = re.match(r"([A-Z][a-z]{2}) (\d\d), (20\d\d)", date); return f"{int(m.group(2))} {m.group(1)} {m.group(3)}" if m else date

def main():
    show_all, save = "--all" in sys.argv, "--no-save" not in sys.argv
    seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
    cites, found, errs = bank_cites(), [], []
    for kind, url in SOURCES:
        try: found += rows(get(url), kind)
        except Exception as e: errs.append(f"{kind}: {e}")
    rel = [r for r in found if KEYS.search(r["title"])]
    new = [r for r in rel if show_all or r["url"] not in seen]
    print(f"# Regulation watch: {len(found)} listed, {len(rel)} look relevant, {len(new)} to review\n")
    for r in new:
        c = "date cited in bank" if short(r["date"]) in cites else "NOT cited in bank"
        print(f"- {r['date']} | {r['kind']} | {r['title']}\n  {c} | {r['url']}")
    if errs: print("\nCould not read:", *errs, sep="\n- ")
    print("\nCheck by hand (not automated):", *CHECKLIST, sep="\n- ")
    if save and not errs:
        json.dump(sorted(seen | {r["url"] for r in rel}), open(SEEN, "w"), indent=0)
main()
