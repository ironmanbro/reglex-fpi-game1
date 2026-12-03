import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def C(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, q2s='', q2=''):
    add(ref, 'IV', d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part C para {para}', f'{MCN}, Part C para {para}', q1, q2s, q2)
C('INV/OFF/420', 3, 'Moving the portfolio into GIFT City', [['FPI', 'Offshore fund relocating to an IFSC'], ['Plan', 'One-time off-market transfer of securities to the resultant fund'], ['Question', 'Who may approve it?'], ['Rule', 'Part C para 3(i)']],
 'Who may approve?', 'The DDP, after appropriate due diligence', ['SEBI only', 'RBI only', 'The depository'], ['The DDP approves.', 'RBI is not the approver.', 'The depository is not the approver.'],
 'On relocation to an IFSC, the original fund or its wholly owned SPV may approach its DDP, which after due diligence may approve a one-time off-market transfer of securities to the resultant fund.', '3',
 M('In case of relocation of FPIs to IFSC, FPIs (‘original fund’ or its wholly owned special purpose vehicle) may approach its DDP for approval of a one-time ‘off- market’ transfer of its securities to the ‘resultant fund’.'))
C('INV/OFF/421', 2, 'Tax and off-market approvals', [['DDP', 'Approves an off-market transfer'], ['Question', 'Does the approval settle tax?'], ['Rule', 'Part C para 3(ii)'], ['Date', 'Today']],
 'Does the approval affect tax?', 'No. Approval is without prejudice to the provisions of taxation', ['Yes, tax is waived', 'Yes, tax is deferred', 'Yes, tax is settled'], ['Tax stays unaffected.', 'No deferral.', 'No settlement.'],
 'Any such approval of off-market transactions of assets by DDPs is without prejudice to the provisions of taxation.', '3',
 M('Any such approval of off market transactions of assets by DDPs will be without prejudice to provisions of taxation.'))
C('INV/OFF/422', 3, 'Selling illiquid shares off-market', [['FPI', 'Holds delisted shares'], ['Plan', 'Sell them off-market'], ['Question', 'Which pricing rules apply?'], ['Rule', 'Part C para 3(iii)']],
 'Which pricing rules apply?', 'The pricing guidelines under the FEMA Rules', ['SEBI’s price band', 'Any agreed price', 'The last traded price'], ['FEMA pricing applies.', 'Price is not free.', 'Not the last price.'],
 'FPIs may sell off-market unlisted, illiquid, suspended and delisted shares in accordance with the pricing guidelines under the FEMA Rules.', '3',
 M('FPIs are permitted to sell off-market unlisted, illiquid, suspended, and delisted shares in accordance with the pricing guidelines for such sale as per FEMA Rules.'))
C('INV/TBL/423', 1, 'Shares not yet listed', [['FPI', 'Applies in an IPO'], ['Question', 'May it acquire “to be listed” shares?'], ['Also', 'FPO, rights, private placement, mergers'], ['Rule', 'Part C para 4']],
 'May it?', 'Yes. FPIs may acquire to-be-listed shares through IPO, FPO, rights issue, private placement or involuntary corporate actions', ['No, only listed shares', 'Only IPOs', 'Only with SEBI approval'], ['They are permitted.', 'Other routes also work.', 'No approval is required.'],
 'FPIs may acquire “to be listed” shares pursuant to an IPO, FPO, rights issue, private placement or involuntary corporate actions such as mergers or demergers.', '4',
 M('FPIs shall be permitted to acquire “to be listed” shares pursuant to initial public offer (IPO), follow-on public offer (FPO), rights issue, private placement or shares received through involuntary corporate actions'))
C('INV/SHT/424', 2, 'Short selling', [['FPI', 'Wants to short sell shares'], ['Route', 'No SLB framework'], ['Question', 'Allowed?'], ['Rule', 'Part C para 5']],
 'Is it allowed?', 'No. Short selling is allowed only under SLB or another framework specified by SEBI', ['Yes freely', 'Yes with a bank guarantee', 'Yes in index stocks'], ['Not free.', 'A guarantee is not the route.', 'Index stocks are not an exception.'],
 'FPIs may not short sell in the Indian market except under Securities Lending & Borrowing or another framework specified by SEBI.', '5',
 M('FPIs are not allowed to short sell in Indian market except as allowed under Securities Lending & Borrowing (SLB) or any other framework specified by the Board.'))
C('INV/SHT/425', 3, 'Selling before settlement', [['FPI', 'Bought shares today'], ['Plan', 'Sell them the same day'], ['Question', 'Allowed?'], ['Rule', 'Part C para 5']],
 'Is it allowed?', 'No. Sales against open purchases are not permitted; it can sell only after settlement', ['Yes, same day', 'Yes, next day', 'Yes, with a fee'], ['Not same day.', 'Not before settlement.', 'No fee changes it.'],
 'Sales against open purchases are not permitted; FPIs can sell such securities only after their settlement.', '5',
 M('Further, sales against open purchases are not permitted for FPIs and FPIs can sell such securities only after their settlement.'))
C('INV/IPO/426', 3, 'Checking the ten per cent in an IPO', [['Issue', 'Primary market issue'], ['Who checks', 'Registrar and Transfer Agent'], ['Question', 'Which identifier is used for a single FPI?'], ['Rule', 'Part C para 6(ii)']],
 'Which identifier?', 'The PAN issued by the Income Tax Department', ['The LEI', 'The CP code', 'The CAF number'], ['PAN is used.', 'LEI is not the check.', 'CP code is not the check.'],
 'At finalisation of the basis of allotment, RTAs use PAN to check compliance for a single FPI and obtain validation from depositories for FPI investor groups.', '6',
 M('To ensure compliance of the above, at the time of finalization of basis of allotment during primary market issuances', 'for checking compliance for a single FPI.'))
C('INV/IPO/427', 3, 'Several bids under one PAN', [['FPI', 'MIM structure with one PAN'], ['Bids', 'Different client IDs'], ['Question', 'Are they multiple bids?'], ['Rule', 'Part C para 6(iii)']],
 'Are they multiple bids?', 'Not necessarily. They may not be treated as multiple bids', ['Yes, rejected', 'Yes, the lowest wins', 'Only one is accepted'], ['They are not multiple bids.', 'Not rejected.', 'All are valid.'],
 'Bids by FPIs under a MIM structure with the same PAN but different beneficiary account numbers, client IDs and DP IDs may not be treated as multiple bids.', '6',
 M('Bids by FPIs submitted under MIM structure with the same PAN but with different beneficiary account numbers, Client IDs and DP IDs may not be treated as multiple bids.'))
C('INV/RGT/428', 2, 'Price of a rights entitlement', [['FPI', 'Sells its rights entitlements'], ['Price', 'Far below market'], ['Question', 'Is that allowed?'], ['Rule', 'Part C para 7']],
 'Is it allowed?', 'No. Transfers must be at market price or fair value, as applicable', ['Yes any price', 'Yes if disclosed', 'Yes if below 10%'], ['Price is restricted.', 'Disclosure does not fix price.', 'No 10% test.'],
 'The FPI shall ensure that transfer of rights entitlements is at market price or fair value, as applicable.', '7',
 M('FPI shall ensure that the transfer of rights entitlements shall be at market price or fair value, as applicable.'))
C('INV/MRG/429', 2, 'Margin for an institutional FPI', [['FPI', 'Category I institution'], ['Question', 'How are its cash-market trades margined?'], ['Rule', 'Part C para 8(i)'], ['Date', 'Today']],
 'How are they margined?', 'On a T+1 basis as specified by SEBI', ['Upfront', 'On T+3', 'No margin'], ['Upfront is for Category II individuals, family offices and corporates.', 'T+1 applies.', 'Margining applies.'],
 'Trades of FPIs are margined on a T+1 basis as specified by SEBI.', '8',
 M('The trades of FPIs shall be margined on a T+1 basis as specified by SEBI.'))
C('INV/MRG/430', 3, 'Margin for a family office FPI', [['FPI', 'Category II family office'], ['Question', 'How are its cash-market trades margined?'], ['Rule', 'Part C para 8(i)(b)'], ['Date', 'Today']],
 'How are they margined?', 'On an upfront basis as for non-institutional trades', ['On a T+1 basis', 'On T+3', 'No margin'], ['T+1 is for institutional FPIs.', 'Not T+3.', 'Margining applies.'],
 'Trades of Category II FPIs that are corporate bodies, individuals or family offices are margined upfront under the extant framework for non-institutional trades.', '8',
 M('However, the trades of Category II FPIs who are corporate bodies, Individuals or Family offices shall be margined on an upfront basis as per the extant margining framework for the non-institutional trades.'))
C('INV/ALC/431', 2, 'Splitting a trade among related FPIs', [['Entity', 'Trades for several related FPIs'], ['Plan', 'Allocate the trade among them after execution'], ['Question', 'What must it first do?'], ['Rule', 'Part C para 8(ii)']],
 'What must it do first?', 'Inform the stock brokers of the FPIs on whose behalf trades will be done', ['Nothing', 'Tell SEBI', 'Tell the depository after trading'], ['Prior intimation is needed.', 'SEBI is not the first step.', 'Not after the fact.'],
 'Entities trading on behalf of FPIs inform the stock brokers of the FPIs on whose behalf trades will be undertaken; brokers inform exchanges; exchanges permit allocation only among those related FPIs.', '8',
 M('Entities who trade on behalf of FPIs shall inform the stock brokers of the details of FPIs on whose behalf the trades would be undertaken.'))
C('INV/ALC/432', 3, 'Allocating to an unrelated FPI', [['Trade', 'Executed for related FPIs'], ['Plan', 'Allocate part to an unrelated FPI'], ['Question', 'Can the exchange system permit it?'], ['Rule', 'Part C para 8(ii)(c)']],
 'Can it be permitted?', 'No. Allocation is permitted only among such related FPIs', ['Yes any FPI', 'Yes with broker consent', 'Yes within the day'], ['Only related FPIs.', 'Broker consent is not enough.', 'Same-day is not the test.'],
 'Stock exchanges put in place a mechanism ensuring that allocation of trade is permitted only among such related FPIs.', '8',
 M('Stock exchanges shall put-in place suitable mechanism to ensure that allocation of trade is permitted only among such related FPIs.'))
C('INV/DBT/433', 3, 'A bond that does not list', [['FPI', 'Bought a to-be-listed corporate bond'], ['Listing', 'Does not happen within 30 days'], ['Question', 'What must it do?'], ['Rule', 'Part C para 9(iii)']],
 'What must it do?', 'Immediately dispose of it to a domestic investor or the issuer', ['Hold it', 'Wait 90 days', 'Report at continuance'], ['Disposal is required.', 'No 90-day wait.', 'Not at continuance.'],
 'FPIs may invest in to-be-listed corporate debt without end-use restriction, but if listing does not happen within 30 days or the end-use restriction is not met, they must immediately dispose to a domestic investor or the issuer.', '9',
 M('However, if the listing does not happen within 30 days or the issue is not meeting end use restriction, FPI shall immediately dispose such investment to either domestic investor or issuer'))
C('INV/DBT/434', 2, 'Debt mutual funds', [['FPI', 'Invests in a debt-oriented mutual fund scheme'], ['Question', 'How is it counted?'], ['Rule', 'Part C para 9(v)'], ['Date', 'Today']],
 'How is it counted?', 'As investment in corporate debt', ['As equity', 'Not counted', 'As government securities'], ['Not equity.', 'It is counted.', 'Not G-Sec.'],
 'Investments by FPIs in debt-oriented mutual fund schemes are reckoned as investments in corporate debt.', '9',
 M('The investments by FPIs in debt oriented mutual fund schemes shall be reckoned as investments in corporate debt.'))
C('INV/DBT/435', 1, 'Government bonds and RBI', [['FPI', 'Invests in Central and State government securities'], ['Question', 'Whose directions guide it?'], ['Rule', 'Part C para 9(i)'], ['Date', 'Today']],
 'Whose directions guide it?', 'RBI, from time to time', ['SEBI only', 'The exchange', 'The depository'], ['RBI guides.', 'Not only SEBI.', 'Not the exchange.'],
 'For government securities and exchange-traded currency and interest rate derivatives, FPIs are guided by directions issued by RBI from time to time.', '9',
 M('With respect to FPIs investments into government (Central and State) securities, exchange traded currency and interest rate derivatives, FPIs shall be guided by directions issued by RBI from time to time.'))
finish()
