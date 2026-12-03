import sys; sys.path.insert(0, "revamp")
from batch import *
K = lambda a, b=None: ext('CIRC', a, b)
C = 'SEBI circular 24 Apr 2026 (net settlement of funds, cash market), HO/(1)2026-AFD-POD2/I/10157/2026'
def N(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1):
    add(ref, 'VI', d, title, facts, q, ok, wrong, whyn, why, f'{C}, para {para}', f'{C}, para {para}', q1)
N('SET/NET/700', 2, 'What counts as outright', [['FPI trade','Bought shares of Stock X today, no sale of X'],['Cycle','Same settlement cycle'],['Question','Is X an outright transaction?'],['Rule','Para 3']],
 'Is X outright?', 'Yes. Outright means only a purchase or only a sale in that security in the cycle', ['No, outright needs a purchase and a sale', 'No, only sales are outright', 'Only if the trade is above INR 1 crore'],
 ['That describes a non-outright security.', 'Outright covers a pure purchase too.', 'There is no value test.'],
 'An outright transaction is either a purchase or a sale, but not both, in a security in a settlement cycle by an FPI.', '3',
 K('‘outright transactions’ shall mean either a purchase or a sale transaction, but not both, in a security in a settlement cycle undertaken by an FPI.'))
N('SET/NET/701', 3, 'Security bought and sold same day', [['FPI','Buys and sells Stock B in the same cycle'],['Stock A','Outright buy'],['Stock C','Outright sell'],['Question','How is B settled?']],
 'How is B settled?', 'Gross, as now. It is left out of netting', ['Netted with A and C', 'Netted only with C', 'Not settled until next cycle'],
 ['Securities with both sides are excluded from netting.', 'B is excluded; no netting with any security.', 'Settlement timing does not change.'],
 'Securities having both purchase and sale in a settlement cycle are excluded from netting and settled on gross basis.', '4(a)',
 K('Transactions in securities having both purchase and sale transactions in a settlement cycle shall be excluded from netting.'))
N('SET/NET/702', 3, 'Excess outright sale', [['Outright sales','INR 3,000'],['Outright purchases','INR 1,000'],['Non-outright purchase obligation','INR 500'],['Question','Can the INR 2,000 excess sale cover the INR 500?']],
 'Can it cover it?', 'No. Excess outright sale cannot be adjusted against non-outright purchase obligations', ['Yes in full', 'Yes up to INR 1,000', 'Yes if the custodian agrees'],
 ['The framework bars this adjustment.', 'No partial adjustment is allowed.', 'Custodian consent does not change the rule.'],
 'If outright sale exceeds outright purchase, the excess outright sale is not adjusted towards non-outright purchase obligations.', '4(b)',
 K('if value of outright sale exceeds the value of outright purchase, the excess outright sale shall not be adjusted towards non-outright purchase obligations.'))
N('SET/NET/703', 3, 'Shortfall in outright sales', [['Outright sales','INR 1,000'],['Outright purchases','INR 2,500'],['Non-outright purchase obligation','INR 700'],['Question','What must the FPI fund?']],
 'What must it fund?', 'The INR 1,500 residual plus the INR 700 non-outright purchase obligation', ['Only INR 1,500', 'Only INR 700', 'INR 2,500 in full'],
 ['The non-outright obligation is funded too.', 'The residual must also be funded.', 'The outright sale offsets part of the purchases.'],
 'If outright sale is less than outright purchase, the residual amount along with non-outright purchase obligations is funded by the FPI.', '4(b)',
 K('the residual amount along with non-outright purchase obligations shall be funded by the FPI.'))
N('SET/NET/704', 2, 'Securities still move gross', [['FPI','Wants netting of funds'],['Question','How do securities settle between FPI and custodian?']],
 'How do they settle?', 'Still on gross basis; only funds are netted', ['Net basis', 'Not settled', 'Settled at the exchange only'],
 ['The circular nets funds, not securities.', 'Securities must still be delivered.', 'Settlement stays between FPI and custodian.'],
 'Settlement of securities continues on gross basis between FPI and custodian.', '5',
 K('settlement of securities shall continue to be carried out on gross basis between FPI and custodian.'))
N('SET/NET/705', 2, 'Tax on netted trades', [['FPI','Net settles outright trades'],['Question','On what basis do STT and stamp duty apply?']],
 'On what basis?', 'Delivery basis, as before', ['On the net amount', 'Waived', 'Intraday basis'],
 ['Tax is not charged on net funds.', 'Netting gives no waiver.', 'Delivery trades are not intraday.'],
 'Securities Transaction Tax and stamp duty continue to be charged on delivery basis.', '5',
 K('Securities Transaction Tax (STT) and stamp duty shall continue to be charged on delivery basis.'))
N('SET/NET/706', 2, 'Why netting was allowed', [['Market concern','Extra liquidity, forex slippage, operational burden'],['Peak days','Index rebalancing'],['Question','What aim does the circular state?']],
 'What is the stated aim?', 'Better operational efficiency and lower cost of funding for FPIs', ['Cutting FPI limits', 'Raising STT', 'Allowing FPI day trading'],
 ['It is a relief measure.', 'It does not touch tax rates.', 'Institutions still cannot square off intraday.'],
 'The framework is to enhance operational efficiency and reduce funding cost for FPIs.', '3',
 K('with an objective to enhance operational efficiency and reduce cost of funding for FPIs'))
N('SET/NET/707', 3, 'Who sets the standards', [['Circular','Needs implementation standards'],['Question','Who formulates them?']],
 'Who does it?', 'The Custodians and Designated Depository Participants Standards Setting Forum after consulting stakeholders', ['Each FPI separately', 'The RBI alone', 'The stock exchanges only'],
 ['No single FPI sets them.', 'The circular names a forum.', 'The forum consults the stakeholders.'],
 'CDSSF formulates the implementation standards after consulting relevant stakeholders.', '7',
 K('The implementation standards shall be formulated by the Custodians and Designated Depository Participants Standards Setting Forum (CDSSF), after consulting the relevant stakeholders.'))
N('SET/NET/708', 2, 'Deadline for netting', [['Circular date','24 April 2026'],['Question','By when must it be implemented?']],
 'By when?', 'On or before 31 December 2026', ['1 April 2026', '30 June 2026', '31 March 2027'],
 ['That is before the circular date.', 'Earlier than the deadline.', 'Later than the deadline.'],
 'The provisions are to be implemented on or before 31 December 2026.', '9',
 K('The provisions of this circular shall be implemented on or before December 31, 2026.'))
N('SET/NET/709', 2, 'Why FPIs settle gross today', [['Rule','Institutional investors cannot day trade'],['Effect','FPI trades grossed at custodian level'],['Question','How does the custodian settle with the clearing corporation?']],
 'How?', 'On a net basis', ['Gross', 'Cash only', 'Not at all'],
 ['Custodians already net with the CC.', 'Mode is not cash only.', 'Settlement does occur.'],
 'Transactions are grossed at custodian level, but custodians settle their deliveries net with the clearing corporations.', '1',
 K('The custodians, however, settle their deliveries on a net basis with the Clearing Corporations (CCs).'))
finish()
