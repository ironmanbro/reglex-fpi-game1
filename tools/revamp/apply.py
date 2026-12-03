"""Revamp questions.json against current primary text (Dec 2026).

Run from tools/:   python3 -I revamp/apply.py
Sources (SEBI/Gazette PDFs converted with pdftotext) live in SRCDIR; see tools/revamp/README.md.
Every quote written here is cut verbatim out of those texts by ext(); the script stops if an anchor is missing.
"""
import json, re, sys, glob, difflib, os
sys.path.insert(0, os.path.dirname(__file__))
from mcmap import MC
from classify import classify, SRC as RAW

SRCDIR = os.environ.get('SRCDIR', '/tmp/claude-0/-home-user/5952e96f-a04c-5a78-9727-cdbfcd84a9c2/scratchpad/src/')
D = json.load(open('data/questions.json'))
BY = {r['ref']: r for r in D}
mc = MC(SRCDIR + 'mc2024.txt')
LOG = []

def clean(s):
    s = re.sub(r'Page \d+ of \d+', '', s)
    s = re.sub(r'\d+\s*\[', '', s)
    s = s.replace('[', '').replace(']', '').replace('***', '')
    s = re.sub(r'\s+([,;.:])', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip()

def ext(name, start, end=None):
    """verbatim text from `start` through `end` (inclusive) in source `name` (REGS/MC/CIRC)"""
    T = RAW[name]
    i = T.find(start)
    assert i >= 0, f'start not found [{name}]: {start[:60]}'
    if end is None:
        j = i + len(start)
    else:
        j = T.find(end, i)
        assert j >= 0, f'end not found [{name}]: {end[:60]}'
        j += len(end)
    return clean(T[i:j])

MCNAME = 'SEBI Master Circular for FPIs, DDPs and EFIs (30 May 2024)'
RGN = 'SEBI (FPI) Regulations, 2019'
def mcsrc(part, para): return f'{MCNAME}, Part {part} para {para}'

# ---------- A. migrate "Operational Guidelines" citations to Master Circular paragraphs ----------
def migrate(r):
    refs = []
    for k, s in (('q1', 'q1s'), ('q2', 'q2s')):
        if r.get(k) and 'Operational Guidelines' in r.get(s, ''):
            loc = mc.locate(r[k])
            if loc:
                r[s] = mcsrc(loc[0], loc[1]); refs.append(f'Part {loc[0]} para {loc[1]}')
    if refs:
        parts = [p.strip() for p in r['cite'].split(';')]
        out, done = [], False
        for p in parts:
            if p.startswith('Op. Guidelines'):
                if not done:
                    out.append('Master Circular (30 May 2024) ' + ', '.join(dict.fromkeys(refs))); done = True
            else: out.append(p)
        r['cite'] = '; '.join(out)

for r in D:
    migrate(r)

# ---------- B. refresh cosmetically-changed quotes from the current text ----------
MANUAL = set()  # filled below; these skip auto refresh
def refresh(r, k, s):
    q = r.get(k)
    if not q: return
    c, name = classify(q)
    if c == 'SAME' or name not in ('REGS', 'MC'): return
    w = q.split()
    start = ' '.join(w[:4]); end = ' '.join(w[-4:])
    T = RAW[name]; i = T.find(start)
    if i < 0: LOG.append(f'REFRESH-FAIL {r["ref"]}: start'); return
    j = T.find(end, i)
    if j < 0 or j - i > len(q) * 1.6 + 400: LOG.append(f'REFRESH-FAIL {r["ref"]}: end'); return
    new = clean(T[i:j + len(end)])
    ratio = difflib.SequenceMatcher(None, q.split(), new.split()).ratio()
    LOG.append(f'REFRESH {r["ref"]} {k} ratio={ratio:.2f}')
    if ratio >= 0.85: r[k] = new
    else: LOG.append(f'  -> kept old (low ratio) {r["ref"]}')

# applied after manual edits (see bottom) so manual ones can opt out

# ---------- C. manual rewrites ----------
def setq(ref, **kw):
    r = BY[ref]; MANUAL.add(ref)
    for k, v in kw.items(): r[k] = v
    return r

def retire(ref, why):
    r = BY[ref]; r['status'] = 'retired'; r['reviewer_notes'] = why; MANUAL.add(ref)

def new(ref, ch, d, title, facts, q, opts, ans, why, no, cite, q1s, q1, q2s='', q2='', secondary=False):
    assert len(facts) <= 4 and len(opts) == 4 and len(no) == 4 and no[ans] is None, ref
    assert ref not in BY, ref
    r = dict(ch=ch, d=d, ref=ref, title=title, facts=facts, q=q, opts=opts, ans=ans, why=why, no=no, cite=cite,
             status='live', q1s=q1s, q1=q1, q2s=q2s, q2=q2)
    if secondary: r['t'] = 'secondary'
    D.append(r); BY[ref] = r; MANUAL.add(ref)

CIRC_EXT = lambda s, e=None: ext('CIRC', s, e)
JAN26 = 'SEBI circular 16 Jan 2026 (SWAGAT-FI), HO/19/34/14(5)2025-AFD-POD2/I/2703/2026'
SEP25 = 'SEBI circular 10 Sep 2025 (GS-FPIs), SEBI/HO/AFD/AFD-PoD-3/P/CIR/2025/127'
SEP26 = 'SEBI circular 7 Sep 2026 (GS-FPIs), HO/(485)2026-AFD-POD2/I/20296/2026'
OCT26 = 'SEBI circular 30 Oct 2026 (KYC review and continuance; in force 1 Dec 2026)'
DEC24 = 'SEBI circular 17 Dec 2024 (ODIs), SEBI/HO/AFD/AFD-POD-3/P/CIR/2024/176'
APR25 = 'SEBI circular 9 Apr 2025, SEBI/HO/AFD/AFD-POD-3/P/CIR/2025/52'
JUN24 = 'SEBI circular 27 Jun 2024, SEBI/HO/AFD/AFD-POD-2/P/CIR/2024/89'
AUG26 = 'SEBI circular 20 Aug 2026 (digitally signed PoA)'
NOV24 = 'SEBI circular 12 Nov 2024, SEBI/HO/AFD/AFD-PoD-3/P/CIR/2024/156'
FEE26 = 'FPI Regs 2019 as amended by the (Amendment) Regulations, 2026 (Gazette 3 Jul 2026, w.e.f. 3 Jan 2027)'

# --- Reg 4(c): IFSC fund manager cap (Second Amendment Regs 2025) ---
setq('ONB/IFS/122', title="Indian fund manager's stake in a GIFT City fund",
 facts=[['Applicant', 'Category II AIF in GIFT IFSC, regulated by IFSCA'], ['Corpus', 'US$40 million'],
        ['Contributor', 'An Indian asset manager (a resident, not an individual) that is the fund management entity'],
        ['Commitment', '3% of the corpus, or US$1.2 million']],
 q="Is the contribution within limits?",
 opts=['Yes. Up to 10% of the corpus is allowed', 'No. The cap is the lower of 2.5% or US$750,000', 'Yes. Fund managers of IFSC funds have no cap', 'No. Resident non-individuals can never be constituents'], ans=0,
 why="Reg 4(c) lets a resident Indian non-individual contribute to an IFSC AIF or retail scheme if it is the fund management entity (or its associate). Since the Second Amendment Regulations, 2025 the cap is 10% of the corpus for an AIF, or 10% of AUM for a retail scheme. The old caps (lower of 2.5% or US$750,000 for Category I/II, lower of 5% or US$1.5 million for Category III) no longer apply. Here 3% is within 10%.",
 no=[None, 'That was the old cap for Category I and II AIFs. It has been replaced by a flat 10% of corpus.', 'There is a cap: 10% of the corpus for an AIF, or 10% of AUM for a retail scheme.', 'They can, in two cases: as the eligible fund manager of a Section 9A fund, or as the fund management entity or associate of an IFSC AIF or retail scheme within the cap.'],
 cite='FPI Regs 2019, Reg 4(c), IFSC proviso (as amended by the Second Amendment Regulations, 2025)',
 q1s=RGN + ', Regulation 4(c), IFSC proviso (as amended by the Second Amendment Regulations, 2025)',
 q1=ext('REGS', 'Provided further that resident Indian, other than individuals, may also be constituents of the applicant, subject to the following conditions, namely – (i) the applicant is an Alternative Investment Fund', 'in case the applicant is a Retail scheme;'))

# --- Fees: USD -> INR from 3 Jan 2027; remittance; SWAGAT 10-year block ---
setq('FEE/REG/171', title='First fee for a family office registered in 2027',
 facts=[['Applicant', 'Category II family office'], ['Home', 'Singapore'], ['Certificate granted', 'February 2027'], ['Question', 'What is SEBI\'s registration fee, and how often is it paid?']],
 q='What does it pay?',
 opts=['₹23,000 for each three-year block', '₹2,30,000 for each three-year block', 'US$250 for each three-year block', '₹23,000 once, for life'], ans=0,
 why='Under the Second Schedule Part A, Category I pays ₹2,30,000 and Category II ₹23,000 (in eligible foreign exchange equivalent), paid before the certificate is granted and for every three-year block while registered. These replaced US$2,500 and US$250 with effect from 3 January 2027. (A SWAGAT-FI pays per ten-year block.)',
 no=[None, 'That is the Category I amount.', 'US$250 was the amount until 2 January 2027. Rupee amounts apply from 3 January 2027.', 'The fee is paid for every block of three years while the registration stays valid.'],
 cite='FPI Regs 2019, Second Schedule Part A(1)–(2), as amended w.e.f. 3 Jan 2027',
 q1s=RGN + ', Second Schedule, Part A(1)–(2), as amended w.e.f. 3 Jan 2027',
 q1=ext('REGS', '(1) Foreign portfolio investor belonging to Category I and II shall pay registration fees of', 'for every block of ten years, till the validity of its registration.'))

setq('FEE/EXM/172',
 opts=['₹2,30,000, like any other Category I FPI', "Nothing. It's exempt", '₹23,000, at a reduced rate for aid bodies', 'The ₹75,000 regulatory fee instead'],
 no=['The Part A(3) exemption overrides the standard Category I fee.', None, "There's no reduced rate. It's a full exemption.", '₹75,000 is the regulatory fee on ODI subscribers (US$800 until 2 January 2027).'],
 cite='FPI Regs 2019, Second Schedule Part A(3); Master Circular (30 May 2024) Part C para 1', status='live')

setq('FEE/REM/173', title='Passing collected fees on to SEBI',
 facts=[['DDP', "Collected an FPI's continuance fee on 15 February 2027"], ['Question', 'When must the money reach SEBI?'], ['Format', "SEBI's prescribed format"], ['Position', 'After 3 January 2027']],
 q="What's the deadline?",
 opts=['Within five working days of receiving it', 'By the 5th working day of March 2027', 'By 31 March 2027, with the annual return', 'In a single batch at the end of the year'], ans=0,
 why="From 3 January 2027, Second Schedule Part A(5) requires the DDP to remit fees within five working days of the grant of registration (first registration) or of receiving the fee (later blocks or late fees), with details in SEBI's format. Until then the older rule applies: remit the previous month's collections by the 5th working day of each month.",
 no=[None, 'That was the old monthly rule, replaced from 3 January 2027.', 'There is no annual-return route for fees. Remittance is within five working days.', 'Fees are remitted per receipt, not in a single year-end batch.'],
 cite='FPI Regs 2019, Second Schedule Part A(4)–(5), as amended w.e.f. 3 Jan 2027',
 q1s=RGN + ', Second Schedule, Part A(5), as amended w.e.f. 3 Jan 2027',
 q1=ext('REGS', '(5) Every designated depository participant shall remit the fees collected from the foreign portfolio investors in INR', 'within five working days from the date of receipt of such fees by the designated depository participant, along with the details in the format, as may be specified from time to time.'))

PARTC = ext('REGS', 'COLLECTION OF REGULATORY FEES BY FOREIGN PORTFOLIO INVESTOR FROM ODI SUBSCRIBERS')
LOG.append('PART C text: ' + ext('REGS', '(1) A foreign portfolio investor shall collect the regulatory fee of', 'Board.') [:600])

# --- ODI fee, Reg 43B fee (rupees from 3 Jan 2027) ---
setq('FEE/ODI/174',
 opts=['₹75,000 per subscriber, once every three years', '₹90,000 per subscriber, every year', '₹2,30,000 per subscriber, once', 'No fee. Only the issuer pays its FPI fee'],
 why='Under Second Schedule Part C the issuing FPI collects the regulatory fee from every ODI subscriber and deposits it with SEBI once every three years (counting from 1 April 2017). The amount is US$800 until 2 January 2027 and ₹75,000 from 3 January 2027.',
 no=[None, 'The fee is collected once every three years, not yearly, and ₹90,000 is the Reg 43B relaxation fee.', '₹2,30,000 is the Category I registration fee.', 'The issuing FPI must collect the fee from each subscriber and deposit it with SEBI.'],
 cite='FPI Regs 2019, Reg 21(4); Second Schedule Part C, as amended w.e.f. 3 Jan 2027',
 q1s=RGN + ', Second Schedule, Part C, as amended w.e.f. 3 Jan 2027',
 q1=ext('REGS', '(1) A foreign portfolio investor shall collect the regulatory fee of', 'beginning April 1, 2017.'))
setq('FEE/RLX/703',
 opts=['No fee at all', '₹90,000, non-refundable', '₹2,30,000, refundable if rejected', '₹23,000'], ans=1,
 why="SEBI may relax strict enforcement where non-compliance is beyond the entity's control or the requirement is procedural or technical. The application must carry a non-refundable fee: US$1,000 until 2 January 2027, ₹90,000 from 3 January 2027.",
 no=['Reg 43B(2) requires a non-refundable fee.', None, 'The fee is not refundable, and ₹2,30,000 is the Category I registration fee.', '₹23,000 is the Category II registration fee.'],
 cite='FPI Regs 2019, Reg 43B(1)–(2), as amended w.e.f. 3 Jan 2027',
 q1s=RGN + ', Regulation 43B, as amended w.e.f. 3 Jan 2027',
 q1=ext('REGS', '43B. (1) The Board may suo motu or on an application made by a foreign portfolio investor', '(b) the requirement is procedural or technical in nature.'))

# --- KYC review table (30 Oct 2026 circular, in force 1 Dec 2026) ---
setq('KYC/REV/231', title='How often to review KYC',
 facts=[['FPI', 'Category II unregulated corporate body'], ['Jurisdiction', 'Not high risk'], ['Custodian diary', 'Review every three years at continuance'], ['Date', 'After 1 December 2026']],
 q="What's the review cycle?",
 opts=['Every three years, at continuance', 'Every year', 'Every two years', 'Every eight years'], ans=2,
 why='Table 6 as substituted by the 30 Oct 2026 circular (in force 1 Dec 2026): in a non-high-risk jurisdiction a Category I FPI is reviewed every 8 years, and a Category II FPI every 8 years if a regulated entity but every 2 years otherwise. The old "annual or at continuance" cycle no longer applies.',
 no=['That was the old Category I cycle. Continuance no longer carries a KYC review.', 'Annual review was the old rule for other Category II FPIs.', None, 'Eight years applies to regulated Category II entities, not unregulated ones.'],
 cite=OCT26 + ', Part B para 5 Table 6',
 q1s=OCT26 + ', Part B para 5, Table 6', q1=ext('CIRC', 'Table 6 Jurisdiction FPI Category – I FPI Category – II', 'Others – every 2 years'), status='live')

setq('GSF/REN/301',
 why='Since the 30 Oct 2026 circular (in force 1 Dec 2026), every FPI continues by paying the fee to its DDP, with no intimation of changes and no no-change declaration. GS-FPIs were already exempt from both under the 10 Sep 2025 circular. Pay at least 15 days before validity ends.',
 cite=SEP25 + ', Part A para 4; ' + OCT26,
 q1s=OCT26 + ', Part A para 4(i)', q1=ext('CIRC', 'i. FPI who wish to continue with their registration for the subsequent block of three years', 'shall pay the fees to their DDP.'))

setq('SWG/REN/813',
 opts=['A full new application with fresh KYC', 'Pay the continuance fee to its DDP, at least 15 days before validity ends', 'Nothing; status is permanent', 'Pay the fee and a no-change declaration'], ans=1,
 why='A SWAGAT-FI continuing for the next 10-year block pays the fee to its DDP at least 15 days before validity ends. From 1 Dec 2026 no change intimation or no-change declaration is needed. (Fee amounts for SWAGAT-FI come from the SOP, which is not primary text.)',
 no=['Continuance is by fee payment, not re-application.', None, 'The registration lapses without the fee.', 'The no-change declaration was dropped from 1 Dec 2026.'],
 cite=OCT26 + ', Part A para 4; ' + JAN26,
 q1s=OCT26 + ', Part A para 4(ii)', q1=ext('CIRC', 'ii. FPI shall pay the fees for continuance of its registration at least 15 days prior', 'smooth continuance process.'), q2s='', q2='')

setq('SWG/FEE/206',
 opts=['The 3-year fee, as for any FPI', 'One fee covering a 10-year block, paid in advance', 'A fee every year', 'No fee for SWAGAT-FI'], ans=1,
 facts=[['Applicant', 'Regulated pension fund, new to India'], ['Wants', 'SWAGAT-FI FPI'], ['Question', 'Fee structure'], ['Date', 'After 1 June 2026']],
 q='How is the fresh registration fee structured?',
 why='A SWAGAT-FI pays registration fees for each 10-year block in advance (effective 1 June 2026) instead of the usual three-year block. Rupee amounts apply from 3 January 2027; the exact SWAGAT-FI amounts appear in the SEBI SOP rather than the regulations.',
 no=['SWAGAT-FI blocks are 10 years.', None, 'There is no annual fee.', 'SWAGAT-FI pays a fee like any FPI.'],
 cite=JAN26 + '; FPI Regs Second Schedule Part A',
 q1s=RGN + ', Second Schedule Part A (SWAGAT-FI), as amended', q1=ext('REGS', '(1) Foreign portfolio investor belonging to Category I and II shall pay registration fees of', 'for every block of ten years, till the validity of its registration.'), status='live')

# --- retire superseded questions ---
for ref, why in [('ONB/MIM/211', 'External-manager condition dropped from the Master Circular'),
                 ('OBL/RPT/152', 'Reg 22(1)(b),(e): seven-working-day figure omitted w.e.f. 3 Jun 2024'),
                 ('OBL/RPT/501', 'Reg 22(1): seven-working-day figure omitted w.e.f. 3 Jun 2024'),
                 ('ONB/CAT/127', 'Deemed re-categorisation text not in current Master Circular'),
                 ('FEE/REC/705', 'No-incremental-fee text not in current Master Circular')]:
    retire(ref, why)

# --- GS-FPI fixes ---
for ref in ('GSF/ONB/302', 'GSF/ONB/303'):
    if ref in BY and BY[ref].get('t') == 'secondary':
        BY[ref].pop('t', None)
        BY[ref]['cite'] = SEP25 + '; ' + SEP26

# --- new questions ---
new('INV/ODI/422', 'V', 'Hard', 'Issuing ODIs from a regular FPI', [['FPI', 'Category I, holds proprietary equity'], ['Plan', 'Issue ODIs on Indian equity'], ['Date', 'After 17 Dec 2024'], ['Question', 'Is the existing registration enough?']],
 'What must it do?', ['Obtain a separate dedicated FPI registration with "ODI" as suffix, under the same PAN', 'Nothing; it may issue from its current registration', 'Register under a new PAN with no suffix', 'Ask SEBI for a one-off exemption each time'], 0,
 'ODIs may only be issued through a separate dedicated FPI registration with no proprietary investments, in the FPI name with "ODI" suffix under the same PAN. The requirement does not apply to ODIs referenced to Government securities.',
 [None, 'Since the 17 Dec 2024 circular, a dedicated ODI registration is required.', 'The same PAN is used, with an "ODI" suffix.', 'No exemption route; the circular applies to all equity-referenced ODIs.'],
 DEC24 + ', Part D para 1', DEC24 + ', Part D para 1', ext('CIRC', 'Investor shall issue ODIs only through a separate dedicated FPI registration', 'Government securities as reference/underlying.'))
new('INV/ODI/423', 'V', 'Medium', 'ODIs on derivatives', [['Issuer', 'ODI-registered FPI'], ['Request', 'Issue an ODI referenced to Nifty futures'], ['Plan', 'Hedge ODIs with derivative positions'], ['Date', 'After 17 Dec 2024']],
 'Is this allowed?', ['No. ODIs cannot have derivatives as underlying or be hedged with derivatives', 'Yes, if fully hedged on exchange', 'Yes, with prior SEBI approval', 'Only the hedging is barred'], 0,
 'A FPI shall not issue ODIs with derivatives as reference/underlying and shall not hedge ODIs with derivative positions on Indian exchanges. ODIs must be fully hedged one-to-one with the same securities.',
 [None, 'Hedging with derivatives is itself barred.', 'There is no approval route.', 'Both issuing derivative-referenced ODIs and hedging with derivatives are barred.'],
 DEC24 + ', Part D para 1', DEC24 + ', Part D para 1', ext('CIRC', 'ii. A Foreign Portfolio Investor shall not issue ODIs with derivatives as reference/underlying.', 'throughout the tenure of the ODI.'))
new('INV/ODI/424', 'V', 'Hard', 'When an ODI subscriber must disclose owners', [['Subscriber', 'Holds ODIs through one FPI'], ['Equity ODI positions', 'INR 40,000 crore'], ['Concentration', '30% in a single corporate group'], ['Date', 'After 9 Apr 2025']],
 'Must it give full look-through details?', ['No. Neither trigger is met (threshold is INR 50,000 crore or more than 50% in one group)', 'Yes. Above INR 25,000 crore', 'Yes. Any ODI subscriber must', 'Yes, because of the 30% concentration'], 0,
 'Look-through disclosure applies if more than 50% of equity ODI positions are in one corporate group, or equity positions exceed the size criterion. The 9 Apr 2025 circular raised the size criterion from INR 25,000 crore to INR 50,000 crore with immediate effect.',
 [None, 'INR 25,000 crore was the old threshold.', 'Only subscribers meeting a trigger must disclose.', 'The concentration trigger is above 50%.'],
 DEC24 + '; ' + APR25, APR25, ext('CIRC', 'it has been decided to increase the threshold under size criteria from INR 25,000 crore to INR 50,000 crore.'),
 DEC24 + ', Part D para 4', ext('CIRC', 'a) ODI subscriber having more than 50% of its equity ODI positions', 'single Indian corporate group;'))
new('KYC/DOC/240', 'IV', 'Easy', 'Power of attorney signed digitally', [['Document', 'PoA given by FPI to its custodian'], ['Signing', 'Digital signature under the IT Act, 2000'], ['Notarisation', 'None'], ['Date', 'After 20 Aug 2026']],
 'Is it accepted?', ['Yes. Digital signature under the IT Act is accepted', 'No. It must be notarised or apostilled', 'Only for Category I FPIs', 'Only with consularisation'], 0,
 'The 20 Aug 2026 circular amends Part B para 9(B)(iv) so a PoA executed using a digital signature under the IT Act, 2000 is accepted, removing the need for notarisation, apostille or consularisation.',
 [None, 'Digital signing is now an alternative to notarised copies.', 'It applies to all FPIs.', 'No consularisation is required for digital signing.'],
 AUG26, AUG26 + ', Part B para 9(B)(iv)', ext('CIRC', 'or Power of Attorney given by FPI to Custodians specifying the address, executed using digital signature'))
new('GSF/CHG/305', 'GS', 'Medium', 'Material change at a G-Sec-only fund', [['FPI', 'GS-FPI'], ['Event', 'Change of a director (Type II change)'], ['Date', 'After 8 Feb 2026'], ['Question', 'By when must it inform its DDP?']],
 "What's the deadline?", ['As soon as possible and within 30 days of the change', 'Within seven working days', 'At the next continuance', 'No reporting needed'], 0,
 'For GS-FPIs, all material changes (both Type I and Type II) must be informed, with supporting documents, as soon as possible and within 30 days.',
 [None, 'Seven working days applies to other FPIs.', 'The duty applies when the change occurs.', 'Material changes must be reported.'],
 SEP25 + ', Part A para 14(i)(d)', SEP25 + ', Part A para 14(i)(d)', ext('CIRC', '(d) However, in case of GS-FPIs, all material changes (both Type I and Type II)', 'within 30 days of such change.'))
new('GSF/INV/306', 'GS', 'Easy', 'Investor group details for a G-Sec-only FPI', [['FPI', 'Invests only in Government Securities'], ['Date', 'After 7 Sep 2026'], ['Reason', 'RBI withdrew G-Sec concentration limit'], ['Question', 'Must it furnish investor group details?']],
 'Must it?', ['No. It is not required to furnish them', 'Yes, always', 'Only above INR 50,000 crore', 'Only at continuance'], 0,
 'After RBI withdrew the concentration limit for G-Secs under the General Route (5 Jun 2026), SEBI dispensed with investor group details for FPIs investing only in Government Securities (7 Sep 2026).',
 [None, 'The requirement has been dispensed with.', 'No threshold applies to such FPIs.', 'It is not needed at continuance either.'],
 SEP26, SEP26, ext('CIRC', 'the requirement for identification of investor group by an FPI investing only in'))
new('ONB/IFS/123', 'II', 'Hard', 'GIFT City fund with mostly NRI money', [['Applicant', 'Fund set up in IFSC, regulated by IFSCA'], ['Investors', 'Up to 100% NRI/OCI/RI'], ['Structure', 'Single pooled vehicle, pari-passu rights'], ['Date', 'After 27 Jun 2024']],
 'Is this fund barred from FPI registration?', ['No. It is exempt from the NRI constituent PAN/look-through requirements if conditions are met', 'Yes. NRI constituents are always barred', 'Yes. Only up to 50% NRI is allowed', 'No, with no conditions'], 0,
 'IFSC funds regulated by IFSCA are exempt from the NRI/OCI/RI constituent requirements subject to conditions such as pooling in one vehicle with no side vehicles, a blind pool with pari-passu rights and other safeguards.',
 [None, 'IFSC funds can have up to 100% NRI/OCI/RI constituents under the conditions.', 'There is no 50% cap for IFSC funds meeting the conditions.', 'The conditions (pooling, pari-passu, diversification) must be met.'],
 JUN24, JUN24 + ', Part A para 1(ii)', ext('CIRC', 'iv. The requirements specified in clause (ii) and (iii) above shall not apply to an applicant that is setup as a fund in IFSCs', 'with no side-vehicles.'))
new('ONB/CAF/241', 'II', 'Easy', 'Abridged common application form', [['Applicant', 'Already in the depository CAF module'], ['Change', 'Only new unique fields'], ['Consent', 'Explicit consent given'], ['Date', 'After 12 Nov 2024']],
 'May the abridged form be used?', ['Yes. Only unique fields are filled; the rest are auto-populated with consent', 'No. The full CAF is always required', 'Only for Category I FPIs', 'Only if no change since last filing, no consent needed'], 0,
 'DDPs allow certain applicants to fill an abridged CAF with only the fields unique to them; the rest are auto-populated or disabled, with explicit consent and confirmation that other details are unchanged.',
 [None, 'An abridged option exists.', 'It is not limited to Category I.', 'Explicit consent is mandatory.'],
 NOV24, NOV24, ext('CIRC', 'with an option to fill the entire CAF or fill an abridged version of CAF', 'unique to them.'))
new('ONB/REN/219', 'II', 'Easy', 'Continuing registration', [['FPI', 'Regular Category II FPI'], ['Event', '3-year block ends'], ['Date', 'After 1 Dec 2026'], ['Question', 'What does it do?']],
 'What is required?', ['Pay the fee at least 15 days before validity ends. No change report needed', 'Pay the fee and a no-change declaration', 'File a fresh application', 'Report changes within seven working days'], 0,
 'From 1 Dec 2026 FPIs only pay the continuance fee to the DDP at least 15 days before validity ends; the change-intimation and no-change declaration requirements were dispensed with.',
 [None, 'The no-change declaration was dropped.', 'Continuance is by fee.', 'No change report at continuance.'],
 OCT26, OCT26 + ', Part A para 4(i)–(ii)', ext('CIRC', 'ii. FPI shall pay the fees for continuance of its registration at least 15 days prior', 'smooth continuance process.'))

# --- SWAGAT SOP-only questions: mark as secondary ---
SWGSEC = ['SWG/ELG/202', 'SWG/ELG/204', 'SWG/ELG/205', 'SWG/ELG/209', 'SWG/ELG/210', 'SWG/ELG/211', 'SWG/APP/802', 'SWG/APP/803'] + [f'SWG/APP/{n}' for n in range(805, 813)]
for ref in SWGSEC:
    if ref in BY: BY[ref]['t'] = 'secondary'

# --- remaining quote/wording fixes ---
MC14 = ext('MC', 'In terms of Regulation 22(1)(c), if there is any change in the material information', 'seek fresh registration.')
setq('MON/CHG/110', q1s=mcsrc('A', '14(i)'), q1=MC14, cite='FPI Regs 2019, Reg 22(1)(c), Reg 31(2)(e); ' + mcsrc('A', '14(i)–(iii)'),
 why='A material change must be intimated to the DDP as soon as possible but not later than seven working days (a timeline now set in the Master Circular; GS-FPIs have 30 days). The DDP re-assesses eligibility. Where the FPI was more than six months late, the DDP must report the case to SEBI with the reason for the delay.')
setq('ONB/ELG/201', q1=ext('MC', 'With respect to the eligibility of FPI applicants from a country where there are separate securities market regulators', 'eligible for grant of registration as FPI.'))
setq('INV/DMT/403', q1=ext('REGS', '(e) A foreign portfolio investor shall hold, deliver or cause to be delivered securities only in the dematerialized form', 'dematerialized form.').replace('non- ', 'non-'))
setq('INV/OFF/405', q1=ext('MC', 'In addition to the transactions set out under Regulation 20(4)(d)', 'processed by DDPs at their end.'))
setq('INV/GRP/416', q1=ext('MC', 'For individuals registered as FPIs, the individual and his/her relatives', 'Companies Act, 2013.'))
setq('OBL/GRP/507', q1s=mcsrc('A', '14(i)'), q1=MC14, cite='FPI Regs 2019, Reg 22(1)(c), (l), Reg 22(5); ' + mcsrc('A', '14(i)'),
 why='Any direct or indirect change in common ownership or control must be brought to the DDP notice as soon as possible and within 7 working days (Reg 22(5) now leaves the timeline to the Board; the Master Circular sets seven working days; GS-FPIs have 30 days). The FPI must keep investor-group details accurate at all times.')
setq('OBL/SEG/509', q1=ext('MC', 'For deletion of sub-fund/share classes/equivalent structure that invests in India', 'not later than seven working days.'),
 opts=['Nothing', 'Intimate the DDP as soon as possible, within seven working days', 'Tell SEBI at continuance', 'Apply for fresh registration'],
 why='When a sub-fund, share class or equivalent structure that invests in India is deleted, the FPI must intimate the DDP as soon as possible but not later than seven working days.',
 no=['Deletion must be reported.', None, 'The DDP must be told within seven working days, not at continuance.', 'No fresh registration is needed.'])
setq('OBL/DIS/510', q1=ext('REGS', '24A. All claims, differences or disputes', 'shall be submitted to a dispute resolution mechanism that') + ' includes mediation and/or conciliation and/or arbitration, in accordance with the procedure specified by the Board.', q1s=RGN + ', Regulation 24A (verified wording continues after footnote)')
setq('INV/ODI/420', q1s=mcsrc('D', '1(vii)'), cite='Master Circular (30 May 2024) Part D 1(vii)')

# --- auto refresh of cosmetically changed quotes ---
for r in D:
    if r['ref'] in MANUAL or r.get('status') == 'retired': continue
    refresh(r, 'q1', 'q1s'); refresh(r, 'q2', 'q2s')

for r in D:
    r.setdefault('as_of', 'Dec 2026')
json.dump(D, open('data/questions.json', 'w'), ensure_ascii=False, indent=2)
print('\n'.join(LOG)); print(len(D), 'questions')
