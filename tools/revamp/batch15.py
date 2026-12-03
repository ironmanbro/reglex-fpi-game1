import sys; sys.path.insert(0, "revamp")
from batch import *
K = lambda a, b=None: ext('CIRC', a, b)
C = 'SEBI circular 27 Nov 2026 (non-cash settled commodity derivatives; effective 1 Jun 2027), HO/47/16/13(17)2026-MRD-POD1/I/26650/2026'
def N(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1):
    add(ref, 'VI', d, title, facts, q, ok, wrong, whyn, why, f'{C}, {para}', f'{C}, {para}', q1)
N('CMD/ETC/710', 2, 'Which commodity contracts', [['FPI','Wants to trade physically settled futures'],['Commodity','Non-agricultural'],['Question','Which contracts are barred for FPIs?']],
 'What stays barred?', 'Options in goods; FPIs may take other non-agricultural contracts and indices', ['All non-agricultural futures', 'Only index contracts', 'Nothing is barred'],
 ['Futures are permitted under the revised para.', 'Indices are also permitted.', 'Options in goods are excluded.'],
 'FPIs may participate in non-agricultural commodity derivative contracts (except options in goods) and indices of non-agricultural commodities, with conditions for non-cash settled ones.', 'para 2.1 (4.2.2.(i))',
 K('FPIs are allowed to participate in non-agricultural commodity derivative contracts (except in option in goods)'))
N('CMD/ETC/711', 3, 'Who is the designated trading member', [['FPI','Has several trading members'],['Question','How many designated TM/TCMs may it appoint?']],
 'How many?', 'One, across all exchanges and commodities, or one per exchange, or one per commodity or group within an exchange', ['One per contract', 'Any number', 'None needed'],
 ['The circular does not allow one per contract.', 'The FPI may trade through many members but have a single designated one in the chosen structure.', 'A designated TM/TCM is required.'],
 'The FPI may trade through multiple trading members but has only one designated TM/TCM under one of three structures.', 'para 2.3 (4.2.3(i)(c))',
 K('there shall be only one designated TM/TCM, as specified below:'))
N('CMD/ETC/712', 3, 'Agreement before first trade', [['FPI','Plans its first deliverable commodity trade'],['Question','When may the exchange allow trading?']],
 'When?', 'Only after the clearing member confirms the agreement to the clearing corporation', ['Any time', 'After KYC alone', 'After the first margin call'],
 ['An agreement is needed first.', 'KYC alone is not enough.', 'Margin calls come after.'],
 'The exchange allows trading for the FPI client only upon confirmation of the agreement by the clearing member to the clearing corporation.', 'para 2.3 (4.2.3(i)(b))',
 K('The Exchange shall allow trading for the FPI client only upon confirmation of such agreement by the CM to the CC.'))
N('CMD/ETC/713', 3, 'Informing the designated member of devolution', [['Open position','Not squared off'],['Today','Day T-2'],['Question','Who must inform the designated TM and by when?']],
 'Who and by when?', 'The FPI’s clearing member, by end of day on T-2', ['The FPI, on T-1', 'The exchange, on T', 'The clearing member, after devolvement'],
 ['The duty is on the clearing member.', 'Not the exchange, and not on T.', 'It must be before the devolvement.'],
 'The clearing member informs the designated TM by end of day T-2 of open positions liable to devolve, so margins can be arranged.', 'para 2.3 (4.2.3(iii)(b))',
 K('the Clearing Member of FPI shall, by end-of-day on T-2, inform the designated TM of the FPI\'s open position that is liable to devolve under the Safeguard Mechanism.'))
N('CMD/ETC/714', 3, 'Price at devolvement', [['FPI','Failed to square off by T-1'],['Question','At what price is the position devolved?']],
 'At what price?', 'The Closing Price or Daily Settlement Price declared that day', ['The previous day’s price', 'A negotiated price', 'The tender period price'],
 ['Not the previous day.', 'Price is set by the exchange.', 'Devolvement happens before tender.'],
 'Devolvement is executed at the Closing Price or Daily Settlement Price declared by the exchange on that day and treated as a Normal Market trade.', 'para 2.3 (4.2.3(iii)(c))',
 K('the devolvement of the open position of the FPI shall be executed at the Closing Price/Daily Settlement Price, as declared by the Exchange on the day of devolvement of the position.'))
N('CMD/ETC/715', 3, 'After devolvement', [['FPI','Position devolved to designated TM'],['Question','What rights does the FPI keep over that position?']],
 'What rights?', 'None. The position is closed for the FPI, and all rights and obligations vest in the designated TM/TCM', ['It keeps delivery rights', 'It keeps price risk', 'It keeps margin duty'],
 ['It ceases to have right or exposure.', 'All exposure moves to the TM/TCM.', 'The FPI has no further obligation.'],
 'On devolvement, the FPI ceases to have any right, title, obligation or exposure, including in the tender and delivery process.', 'para 2.3 (4.2.3(iii)(d))',
 K('the FPI\'s open position in the contract shall be treated as closed, and the FPI shall cease to have any further right, title, obligation, or exposure in respect of such position'))
N('CMD/ETC/716', 3, 'Clearing member blocks new positions', [['Day','T-3'],['FPI','Tries to add to near-month deliverable futures'],['Question','What must the clearing member do?']],
 'What must it do?', 'Not accept or clear any trade that increases the FPI’s open position', ['Accept the trade', 'Accept if margin is paid', 'Accept up to half'],
 ['It is barred from T-3.', 'Margin does not change the bar.', 'There is no partial allowance.'],
 'From T-3, the clearing member does not accept or clear any trade that increases an FPI’s open position in the near-month deliverable futures contract.', 'para 2.3 (4.2.3(iii)(e))',
 K('From T-3 day, the clearing member shall not accept or clear any trade that results in an increase of an FPI\'s open position'))
N('CMD/ETC/717', 3, 'Is devolvement an OTC deal', [['FPI','Devolved position to designated TM'],['Question','How is the devolvement treated?']],
 'How is it treated?', 'As a trade with applicable statutory levies, not as an OTC derivative or off-market transfer', ['As an OTC derivative', 'As an off-market transfer', 'As a gift'],
 ['It is not OTC.', 'Off-market transfer rules do not apply.', 'It is a trade.'],
 'Devolvement under the special arrangement is not treated as OTC, and transfer-between-client-code rules do not apply; it is considered a trade with applicable statutory levies.', 'para 2.1 (4.2.2.(i)(d))',
 K('shall not be treated as OTC derivatives'))
N('CMD/ETC/718', 3, 'Time to cut position limits', [['Designated TM','Proprietary account breaches position limit because of devolved FPI positions'],['Question','How long to reduce?']],
 'How long?', 'Up to two trading days, without penal action', ['Same day', 'Five trading days', 'Thirty days'],
 ['Two days are allowed.', 'Longer than allowed.', 'Longer than allowed.'],
 'The TM/TCM gets up to two trading days from devolvement to bring positions within limits, and the position is not a violation during that period.', 'para 2.3 (4.2.3(v))',
 K('the TM/TCM shall be permitted a period up to two trading days from the date of devolvement to reduce such position to within the prescribed limits'))
N('CMD/ETC/719', 3, 'Risk Absorption Charge', [['FPI','Failed to square off by T-1'],['Agreement','Includes a pre-agreed charge'],['Question','What must be true of the charge?']],
 'What must be true?', 'Its quantum and computation must be disclosed to and agreed by the FPI at onboarding', ['Set by the exchange later', 'Not disclosed', 'Only from the FPI’s next trade'],
 ['It is pre-agreed.', 'Disclosure is mandatory.', 'It is set at onboarding.'],
 'The Risk Absorption Charge, if included, is disclosed to and agreed by the FPI at onboarding and is without prejudice to any exchange penalty.', 'para 2.3 (4.2.3(vi)(a))',
 K('The quantum and manner of computation of the said charge shall be disclosed to, and agreed by, the FPI at the time of onboarding'))
N('CMD/ETC/720', 2, 'When it starts', [['Circular date','27 Nov 2026'],['Question','When do the changes come into effect?']],
 'When?', '1 June 2027', ['1 Dec 2026', '1 Jan 2027', 'Immediately'],
 ['Too early.', 'Too early.', 'The circular names a later date.'],
 'The circular comes into effect from 1 June 2027.', 'para 3', K('The circular shall come into effect from June 01, 2027.'))
finish()
