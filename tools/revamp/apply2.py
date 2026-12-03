"""Pass 2: fix difficulty type, add case-file rows built from the verified circulars. Run after apply.py."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.argv = ['x']
exec(open(os.path.join(os.path.dirname(__file__), 'apply.py')).read().split('# ---------- A.')[0])  # helpers: clean, ext, RAW, D, BY
MCN = 'SEBI Master Circular for FPIs, DDPs and EFIs (30 May 2024)'
JUN24 = 'SEBI circular 27 Jun 2024, SEBI/HO/AFD/AFD-POD-2/P/CIR/2024/89'
OCT26 = 'SEBI circular 30 Oct 2026 (KYC review and continuance; in force 1 Dec 2026)'
CMD = 'SEBI circular 27 Nov 2026 (non-cash settled commodity derivatives), HO/47/16/13(17)2026-MRD-POD1/I/26650/2026, effective 1 Jun 2027'
NET = 'SEBI circular 24 Apr 2026 (net settlement of funds, FPI cash market)'
DEC24 = 'SEBI circular 17 Dec 2024 (ODIs), SEBI/HO/AFD/AFD-POD-3/P/CIR/2024/176'
RGN = 'SEBI (FPI) Regulations, 2019'
M = {'Easy': 1, 'Medium': 2, 'Hard': 3}
for r in D:
    if isinstance(r['d'], str): r['d'] = M[r['d']]

def add(ref, ch, d, title, facts, q, opts, ans, why, no, cite, q1s, q1):
    assert ref not in BY and len(opts) == 4 and no[ans] is None and len(facts) <= 4
    r = dict(ch=ch, d=d, ref=ref, title=title, facts=facts, q=q, opts=opts, ans=ans, why=why, no=no, cite=cite,
             status='live', q1s=q1s, q1=q1, q2s='', q2='', as_of='Dec 2026')
    D.append(r); BY[ref] = r

IFS = ' (Case file: GIFT City fund, mostly NRI money)'
add('ONB/IFS/124', 'II', 3, 'GIFT City fund buys too much of one company',
 [['Applicant', 'IFSC fund, regulated by IFSCA, with NRI/OCI/RI investors'], ['Corpus', 'US$100 million'], ['Position', 'US$30 million in one listed Indian company'], ['Date', 'At registration']],
 'Does the fund keep its exemption?',
 ['Yes. Any listed holding is fine for an IFSC fund', 'No. At most 20% of the corpus may sit in one listed entity, and it has three months to fix it at registration', 'No. The limit is 10% and there is no cure period', 'Yes, because the limit counts only unlisted companies'], 1,
 'The IFSC exemption from NRI/OCI/RI constituent requirements needs diversification of investments: at most 20% of the corpus in the equity of one Indian listed entity. An applicant that misses it at registration has three months to comply. Here 30% breaches the 20% limit.',
 ['The 20% single-company limit applies to every fund using the exemption.', None, 'The limit is 20%, and the cure period is three months from registration.', 'The limit applies to equity of an Indian listed entity.'],
 JUN24 + ', IFSC conditions', JUN24 + ', Part A para 1(ii)',
 ext('CIRC', 'III. Diversification of investments: At every point of time, up to a maximum of 20% of the corpus of the FPI can be invested in the equity shares of an Indian listed entity.'))
add('ONB/IFS/125', 'II', 3, 'GIFT City fund with a concentrated investor base',
 [['Applicant', 'IFSC fund with NRI/OCI/RI investors'], ['Investors', '12 investors'], ['Largest holder', '30% of the corpus'], ['Date', 'At registration']],
 'Does it meet the diversification-of-investors condition?',
 ['Yes. Twelve investors is enough', 'No. It needs at least 20 investors, none above 25% of the corpus', 'Yes, if the largest investor is an NRI', 'No. It needs at least 50 investors'], 1,
 'The IFSC exemption needs at least 20 investors, each contributing no more than 25% of the corpus. With 12 investors and a 30% holder, both limbs fail. An applicant must comply within three months of registration.',
 ['The minimum is 20 investors.', None, 'The 25% cap applies to every investor.', 'The minimum is 20, not 50.'],
 JUN24 + ', IFSC conditions', JUN24 + ', Part A para 1(ii)',
 ext('CIRC', 'IV. Diversification of investors: The investors in the FPI are diversified at every point of time with the FPI having a minimum of 20 investors with each investor contributing not more than 25% to the corpus of the FPI.'))
add('KYC/REV/232', 'II', 3, 'KYC review for a high-risk-jurisdiction Category I FPI',
 [['FPI', 'Category I, registered under Reg 5(a)(i)'], ['Jurisdiction', 'High risk'], ['Date', 'After 1 December 2026'], ['Question', 'How often is KYC reviewed?']],
 'What is the review period?',
 ['Every 2 years', 'Every 8 years', 'Every year', 'At each continuance, every 3 years'], 1,
 'Under Table 6 (substituted by the 30 Oct 2026 circular), a Category I FPI registered under Reg 5(a)(i) in a high-risk jurisdiction is reviewed every 8 years. Other Category I FPIs in high-risk jurisdictions are reviewed every 2 years.',
 ['Two years applies to other Category I FPIs in high-risk jurisdictions.', None, 'The annual cycle was removed.', 'Review is no longer tied to continuance.'],
 OCT26 + ', Part B para 5 Table 6', OCT26 + ', Part B para 5, Table 6',
 ext('CIRC', 'Table 6 Jurisdiction FPI Category – I FPI Category – II', 'Others – every 2 years'))
add('FEE/REG/175', 'FEE', 1, 'Registration fee for a Category I fund in 2027',
 [['Applicant', 'Category I pension fund'], ['Certificate granted', 'March 2027'], ['Block', 'Three years'], ['Question', 'What is the registration fee?']],
 'How much?',
 ['₹2,30,000 for each three-year block', '₹23,000 for each three-year block', 'US$2,500 for each three-year block', '₹90,000 for each three-year block'], 0,
 'From 3 January 2027 a Category I FPI pays ₹2,30,000 for each three-year block (US$2,500 earlier). ₹23,000 is Category II, and ₹90,000 is the Reg 43B relaxation application fee.',
 [None, 'That is the Category II amount.', 'US$ amounts applied only until 2 January 2027.', 'That is the fee for applying for relaxation under Reg 43B.'],
 'FPI Regs 2019, Second Schedule Part A(1)–(2), as amended w.e.f. 3 Jan 2027', RGN + ', Second Schedule, Part A(1)–(2), as amended w.e.f. 3 Jan 2027',
 ext('REGS', '(1) Foreign portfolio investor belonging to Category I and II shall pay registration fees of', 'for every block of ten years, till the validity of its registration.'))
add('FEE/LAT/176', 'FEE', 2, 'Paying the fee late',
 [['FPI', 'Category II'], ['Fee due', 'Block expired in February 2027'], ['Paid', 'Eleven days late, within 30 days'], ['Question', 'What late fee applies per day?']],
 'What is the per-day late fee?',
 ['₹4,500', '₹500', '₹90,000', 'No late fee within 30 days'], 1,
 'Registration fee is treated as paid in time if paid with the late fee within 30 days of the expiry. The late fee from 3 January 2027 is ₹4,500 a day for Category I and ₹500 a day for Category II (earlier US$50 and US$5).',
 ['₹4,500 a day is the Category I rate.', None, '₹90,000 is the Reg 43B relaxation fee.', 'The 30 days is the window to pay fee plus late fee, not a free period.'],
 'FPI Regs 2019, Second Schedule Part A(4), as amended w.e.f. 3 Jan 2027', RGN + ', Second Schedule, Part A(4), as amended w.e.f. 3 Jan 2027',
 ext('REGS', 'Provided that a foreign portfolio investor shall, wherever applicable, pay the late fee of', 'for Category-II foreign portfolio investors.'))
add('INV/CMD/430', 'IV', 1, 'First step before trading physically settled commodity futures',
 [['FPI', 'Wants to trade non-agricultural physically settled futures'], ['Effective', '1 June 2027'], ['Broker setup', 'Separate trading and clearing members'], ['Question', 'What must be signed first?']],
 'What is required before trading?',
 ['Nothing; FPIs trade like any client', 'A tripartite agreement with the Clearing Member and Trading Member', 'A bipartite agreement with SEBI', 'A fresh FPI registration'], 1,
 'The FPI must sign a tripartite agreement with the Clearing Member and Trading Member (or a bipartite one with a Trading cum Clearing Member). The TM/TCM becomes the designated TM/TCM for devolvement. The Clearing Member informs the exchange and clearing corporation before the FPI trades.',
 ['An agreement is mandatory before trading.', None, 'The agreement is with the members, not SEBI.', 'No new registration; only the agreement is needed.'],
 CMD, CMD + ', para 4.2.3(i)',
 ext('CIRC', '(a) An FPI shall enter into a tripartite agreement with the Clearing Member (CM) and Trading Member(TM), or a bipartite agreement with the Trading Cum Clearing Member(TCM)', 'designated TM/TCM.'))
add('INV/CMD/431', 'IV', 2, 'Open position on the day before tender',
 [['FPI', 'Holds an expiring non-cash settled commodity future'], ['Position', 'Not squared off or rolled over'], ['Day', 'The day before the tender period starts (T-1)'], ['Question', 'What happens?']],
 'What happens to the position?',
 ['It goes to physical delivery in the FPI name', 'It devolves on the designated TM/TCM after market close on T-1', 'SEBI cancels the FPI registration', 'The exchange extends the contract for the FPI'], 1,
 'Open (residual) positions at the end of the day preceding the tender period devolve on the designated TM/TCM, automatically after market hours on T-1 and before the clearing corporation starts end-of-day activity.',
 ['FPIs cannot take delivery. The position devolves.', None, 'Devolvement is not a registration action.', 'No extension exists.'],
 CMD, CMD + ', para 4.2.3 and Master Circular Part C',
 ext('CIRC', '(c) Any open (residual) positions of the FPI at the end of the day preceding the start of the tender period shall devolve upon the designated TM/TCM'))
add('INV/CMD/432', 'IV', 2, 'Adding to a position close to tender',
 [['FPI', 'Trades non-agricultural commodity futures'], ['Timing', 'Two trading days before the tender period'], ['Order', 'Buy more of the expiring futures'], ['Question', 'Is it allowed?']],
 'Can the FPI add?',
 ['Yes, until T-1', 'No. Three trading days before tender, no fresh positions that increase the FPI position are allowed', 'Yes, with prior exchange approval', 'No. FPIs may not hold commodity futures at all'], 1,
 'Three trading days before the tender period starts, no fresh position that increases the FPI existing position in the expiring contract is allowed. Positions arising from devolvement of options on futures on expiry are not treated as fresh positions.',
 ['The bar starts three trading days before.', None, 'No approval route exists.', 'FPIs may participate until the tender period starts.'],
 CMD, CMD + ', Master Circular Part C',
 ext('CIRC', '(b) Three trading days prior to the commencement of the tender/staggered delivery period, no fresh positions', 'shall not be treated as fresh positions for this purpose.'))
add('INV/NET/433', 'IV', 1, 'Settling cash market trades on a net basis',
 [['FPI', 'Buys and sells the same shares in one day'], ['Question', 'Can funds be settled on a net basis?'], ['Transactions', 'Outright cash-market transactions'], ['Date', '2026 circular']],
 'What did SEBI permit?',
 ['Nothing changed; settlement stays gross', 'Net settlement of funds for outright cash-market transactions', 'Intraday square-off for FPIs', 'Net settlement for all derivatives'], 1,
 'SEBI permitted net settlement of funds for outright transactions by FPIs in the cash market to cut liquidity and funding costs. Day trading (intraday square-off) is still not allowed for institutional investors.',
 ['The circular permits net settlement of funds.', None, 'No intraday square-off is allowed for institutions.', 'The circular covers cash-market outright transactions only.'],
 NET, NET,
 ext('CIRC', 'it is decided to permit net settlement of funds for outright transactions undertaken by FPIs in cash market.'))
add('INV/ODI/425', 'IV', 2, 'Hedging an ODI',
 [['Issuer', 'FPI with an ODI-suffix registration'], ['ODI', 'On Indian equity shares'], ['Plan', 'Hedge with index futures'], ['Date', 'After 17 Dec 2024']],
 'How must the ODI be hedged?',
 ['With index futures on the exchange', 'One-to-one with the same securities, throughout the ODI tenure', 'Not at all', 'Half with securities, half with futures'], 1,
 'ODIs may only have securities (other than derivatives) as underlying and must be fully hedged with the same securities, one-to-one, for the whole tenure. Hedging ODIs with derivative positions on Indian exchanges is not allowed.',
 ['Derivative hedges are barred.', None, 'ODIs must be fully hedged.', 'Hedging must be fully with securities.'],
 DEC24 + ', Part D para 1', DEC24 + ', Part D para 1',
 ext('CIRC', 'Accordingly, ODIs shall only have securities (other than derivatives) as underlying', 'throughout the tenure of the ODI.'))

json.dump(D, open('data/questions.json', 'w'), ensure_ascii=False, indent=2)
print(len(D), 'questions;', sum(1 for r in D if r['status'] == 'live'), 'live')
