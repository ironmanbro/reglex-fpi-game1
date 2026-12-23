"""Build the static pages search engines can read: learn/*.html, sitemap.xml and robots.txt, from tools/data/questions.json.
Run from the repo root after changing cases:  python3 -I tools/build_learn.py"""
import html, json, os, re
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://reglex.ironmanbro.workers.dev"
AREAS = [  # chapter, slug, title, one-line summary
 ("CUS", "domestic-custody", "Domestic custody rules in India", "Custodian registration, net worth, client assets, records, SEBI's March 2026 guidelines, and custodians for mutual funds, AIFs and portfolio managers."),
 ("MF", "mutual-funds", "Mutual fund custody and operations rules", "Scheme accounts, settlement, borrowing limits, gold and silver ETFs, NAV and redemptions."),
 ("IPO", "ipo-rules", "IPO rules for institutional investors", "Who can bid, anchor investors, lock-ins, allotment and the T+3 listing timeline."),
 ("AIF", "aif-rules", "Alternative investment fund rules", "Minimum investment, tenure, investment limits, custodians, valuation and winding up."),
 ("FDI", "fdi-rules", "FDI rules for custody and operations teams", "What counts as FDI, pricing, payment, RBI reporting forms and switching an FPI holding to FDI."),
 ("FVC", "fvci-rules", "FVCI rules", "Registration through a depository participant, custodian duties, investment split, fees and records."),
 ("RTE", "fpi-fdi-or-fvci", "FPI, FDI or FVCI: which route?", "How to tell the foreign investment routes into India apart, with worked cases."),
 ("PMS", "pms-rules", "Portfolio management (PMS) rules from 1 April 2027", "SEBI's 2026 portfolio manager regulations: minimum investment, custodian, client accounts, fees, PRIM and reports. In force from 1 April 2027."),
 ("II", "fpi-registration", "FPI registration and categories", "Who can register as a foreign portfolio investor, Category I and II, KYC and beneficial owners."),
 ("III", "ddp-approval", "Approval of designated depository participants", "Who can be a DDP and how SEBI approves one."),
 ("IV", "fpi-investment-limits", "FPI investment conditions and limits", "What FPIs can buy, the 10% limit, investor groups and offshore derivative instruments."),
 ("V", "fpi-obligations", "FPI obligations", "What a registered FPI must report, maintain and disclose."),
 ("VI", "ddp-obligations", "DDP and custodian obligations for FPIs", "What a DDP or custodian must check, monitor and report for FPI clients."),
 ("FEE", "fpi-fees", "FPI registration fees", "Who pays, how much, and when."),
 ("SW", "swagat-fi", "SWAGAT-FI framework", "The simpler route for trusted foreign investors."),
 ("GS", "gs-fpi", "GS-FPI rules", "FPIs that invest only in Indian government securities."),
]
e = html.escape
CSS = """:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#0b0a08;color:#ece3d2;font:17px/1.6 Georgia,serif}
main{max-width:760px;margin:0 auto;padding:24px 18px 60px}a{color:#e0a63f}h1{font-size:30px;line-height:1.2;margin:18px 0 8px}h2{font-size:20px;line-height:1.3;margin:0 0 6px}
.k{color:#a3957f;font-size:15px}article{border-top:1px solid #352c22;padding:22px 0}ul,ol{padding-left:22px}dl{margin:8px 0;display:grid;grid-template-columns:minmax(90px,160px) 1fr;gap:4px 12px;font-size:16px}
dt{color:#a3957f}dd{margin:0}blockquote{margin:10px 0;padding:10px 14px;background:#e6d9bb;color:#2a2118;border-left:4px solid #a83a28}summary{cursor:pointer;color:#e0a63f;padding:10px 0}
summary:focus-visible,a:focus-visible{outline:2px solid #e0a63f;outline-offset:3px}.go{display:inline-block;background:#b23a28;color:#fff;padding:12px 20px;text-decoration:none;font-weight:700;border-radius:3px;margin:10px 0}"""
def page(path, title, desc, body):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Reglex</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icons/icon-192.png"><style>{CSS}</style></head><body><main>
<p class="k"><a href="/">Reglex</a>, the custody regulation game</p>
{body}
<p class="k">Every entity is fictional. Not legal advice. Rules as of December 2026.</p></main></body></html>
"""
cases = [c for c in json.load(open(os.path.join(root, "tools/data/questions.json"), encoding="utf-8")) if c["status"] == "live" and c.get("t") != "secondary" and c.get("q1")]
assert {c["ch"] for c in cases} <= {a[0] for a in AREAS}
def pick(ch, n=10):
    """easiest first, one per topic before repeating a topic"""
    pool, out, seen = sorted((c for c in cases if c["ch"] == ch), key=lambda c: (c["d"], c["ref"])), [], {}
    while pool and len(out) < n:
        c = min(pool, key=lambda c: (seen.get("/".join(c["ref"].split("/")[:2]), 0), c["d"], c["ref"]))
        pool.remove(c); out.append(c); t = "/".join(c["ref"].split("/")[:2]); seen[t] = seen.get(t, 0) + 1
    return out
def case(c):
    facts = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in c["facts"])
    opts = "".join(f"<li>{e(o)}</li>" for o in c["opts"])
    return f"""<article id="{e(c['ref'].replace('/', '-').lower())}"><h2>{e(c['title'])}</h2><dl>{facts}</dl><p><b>{e(c['q'])}</b></p><ol>{opts}</ol>
<details><summary>Show the answer and the rule</summary><p><b>{e(c['opts'][c['ans']])}</b></p><p>{e(c['why'])}</p><blockquote>{e(c['q1'])}</blockquote><p class="k">{e(c['q1s'])}</p></details></article>"""
os.makedirs(os.path.join(root, "learn"), exist_ok=True)
urls, cards = ["/", "/learn/"], ""
for ch, slug, title, desc in AREAS:
    total, chosen, path = sum(c["ch"] == ch for c in cases), pick(ch), f"/learn/{slug}"  # Cloudflare serves the page without .html and redirects the .html address
    urls.append(path); cards += f'<li><a href="{slug}.html">{e(title)}</a><br><span class="k">{e(desc)}</span></li>'
    body = f"""<h1>{e(title)}</h1><p>{e(desc)} Below are {len(chosen)} of the {total} cases in the game on this area. Decide first, then open the answer to see the rule quoted.</p>
<a class="go" href="/?area={ch}">Play this area</a>{''.join(map(case, chosen))}<a class="go" href="/?area={ch}">Play this area</a><p><a href="/learn/">All areas</a></p>"""
    open(os.path.join(root, "learn", slug + ".html"), "w", encoding="utf-8").write(page(path, title, desc, body))
desc = "Worked cases on India's custody and FPI regulations, each with the exact SEBI rule quoted."
open(os.path.join(root, "learn", "index.html"), "w", encoding="utf-8").write(page("/learn/", "Learn India's custody and FPI rules by case", desc,
    f'<h1>Learn India\'s custody and FPI rules by case</h1><p>{e(desc)} Free, with no sign-up.</p><a class="go" href="/">Play today\'s 5 files</a><ul>{cards}</ul>'))
open(os.path.join(root, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(root, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /admin\n\nSitemap: {SITE}/sitemap.xml\n")
print(len(AREAS), "area pages")
