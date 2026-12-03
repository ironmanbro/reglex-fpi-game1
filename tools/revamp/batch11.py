import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def X(ch, part):
    def f(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, q2s='', q2=''):
        add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part {part} para {para}', f'{MCN}, Part {part} para {para}', q1, q2s, q2)
    return f
C = X('IV', 'C'); D_ = X('V', 'D')
C('INV/REI/440', 2, 'Stake in a Category III AIF', [['FPI', 'Wants a 30% stake in a Category III AIF'], ['Question', 'Allowed?'], ['Rule', 'Part C para 15(ii)'], ['Date', 'Today']],
 'Is it allowed?', 'No. An FPI shall not hold more than 25% of a Category III AIF', ['Yes up to 49%', 'Yes up to 10%', 'Yes at any level'], ['The cap is 25%.', 'The cap is 25%, not 10%.', 'A cap applies.'],
 'An FPI shall not hold more than twenty-five percent stake in a Category III AIF.', '15',
 M('A FPI shall not hold more than twenty five percent stake in a category III AIF.'))
C('INV/REI/441', 1, 'REIT units in the data', [['FPI', 'Invests in REIT units'], ['Question', 'Under which category is the investment captured?'], ['Rule', 'Part C para 15(iii)'], ['Date', 'Today']],
 'Under which category?', '“Hybrid Security”', ['Equity', 'Debt', 'Derivatives'], ['Not equity.', 'Not debt.', 'Not derivatives.'],
 'Investments in REITs and InvITs are captured under the category “Hybrid Security” for FPI investment data.', '15',
 M('Investments in REITs and InvITs shall be captured under the category “Hybrid Security” for the purpose of capturing and disseminating FPI investment data.'))
C('INV/DFL/442', 3, 'Buying defaulted bonds', [['FPI', 'Wants to buy NCDs in default on principal'], ['Question', 'Allowed?'], ['Rule', 'Part C para 16(i)'], ['Date', 'Today']],
 'Is it allowed?', 'Yes. FPIs may acquire NCDs or bonds under default, fully or partly, in principal repayment', ['No, never', 'Only below default of 10%', 'Only with SEBI approval'], ['Allowed.', 'No percentage test.', 'No approval needed.'],
 'FPIs are permitted to acquire NCDs or bonds under default, fully or partly, in repayment of principal on maturity or principal instalment of an amortising bond.', '16',
 M('FPIs are permitted to acquire NCDs/bonds, which are under default, either fully or partly, in the repayment of principal on maturity or principal instalment in the case of an amortising bond.'))
C('INV/DFL/443', 3, 'Offer terms for defaulted bonds', [['FPI', 'Wants to buy defaulted bonds from holders'], ['Question', 'What must it disclose?'], ['To', 'Debenture Trustees'], ['Rule', 'Part C para 16(iii)']],
 'What must it disclose?', 'The terms of its offer to existing holders it proposes to acquire from', ['Nothing', 'Only its name', 'Its tax status'], ['Disclosure is required.', 'Terms, not just a name.', 'Tax status is not the test.'],
 'The FPI discloses to the Debenture Trustees the terms of its offer to the existing debenture holders or beneficial owners from whom it proposes to acquire.', '16',
 M('The FPIs shall disclose to the Debenture Trustees, the terms of their offer to the existing debenture holders/beneficial owners of such NCDs/bonds under default'))
C('INV/DFL/444', 2, 'Defaulted bonds and the debt limit', [['FPI', 'Bought defaulted bonds'], ['Question', 'Against which limit are they reckoned?'], ['Rule', 'Part C para 16(iv)'], ['Date', 'Today']],
 'Against which limit?', 'The prevalent corporate debt limit', ['None', 'The equity limit', 'The G-Sec limit'], ['They are counted.', 'Not equity.', 'Not G-Sec.'],
 'All FPI investments in such bonds are reckoned against the prevalent corporate debt limit.', '16',
 M('All investments by FPIs in such bonds shall be reckoned against the prevalent corporate debt limit.'))
C('INV/FDI/445', 3, 'Choosing FDI over divestment', [['FPI group', 'Reaches 10% of a company'], ['Choice', 'Treat the whole investment as FDI'], ['Question', 'What follows?'], ['Rule', 'Part C para 17']],
 'What follows?', 'No further portfolio investment in that company under the Regulations; the custodian reports the choice to SEBI, depositories and the issuer', ['Nothing changes', 'The FPI may continue to buy as an FPI', 'The FPI loses its registration'], ['The group is barred from further portfolio investment.', 'It may not continue as an FPI there.', 'The registration stays.'],
 'If the FPI and group opt to treat their entire investment in a company as FDI under Regulation 22(3), they make no further portfolio investment there; they inform custodians, who report to SEBI, depositories and the issuer.', '17',
 M('If such FPI and its investor group opt to treat their entire investment into a company as FDI under Regulation 22(3), such FPI including its investor group shall not make further portfolio investment in that company under the Regulations.'))
C('INV/FDI/446', 3, 'Selling FDI-marked shares', [['FPI group', 'Reclassified its holding as FDI'], ['Question', 'How may it sell the shares?'], ['Reporting', 'LEC reporting by the custodian'], ['Rule', 'Part C para 17']],
 'How may it sell?', 'Only through the route by which they were acquired', ['Any route', 'Only off-market', 'Only to the issuer'], ['The same route is required.', 'Not any route.', 'Not only the issuer.'],
 'Such an FPI and its group can sell the securities only through the route in which they were acquired, with appropriate (LEC) reporting by the custodian.', '17',
 M('However, FPI and its investor group will be able to sell these securities only through the route as they were acquired'))
C('INV/WRO/447', 3, 'Writing off stuck securities', [['FPI', 'Registration invalid; cannot sell its shares'], ['Question', 'What may it do?'], ['Rule', 'Part C para 18'], ['Date', 'Today']],
 'What may it do?', 'Write off the securities, only if its registration is not valid or it intends to surrender', ['Write off at will', 'Donate them', 'Sell them off-market always'], ['Only in those cases.', 'No donation route.', 'Not always possible.'],
 'Where an FPI cannot sell shares and debt securities, it may write them off, only for FPIs whose registration is not valid or who intend to surrender.', '18',
 M('Where an FPI is not able to sell shares and debt securities for any reason, they can write-off such securities as per below process'))
C('INV/WRO/448', 3, 'What the FPI gives up on write-off', [['FPI', 'Writes off its securities'], ['Question', 'What undertaking is needed?'], ['Rule', 'Part C para 18(i)'], ['Date', 'Today']],
 'What undertaking?', 'That it gives away all its rights as beneficial owner of the securities', ['That it will repurchase', 'That it will sue', 'None'], ['It surrenders rights.', 'No repurchase promise.', 'An undertaking is needed.'],
 'The custodian obtains authorisation, and the FPI also gives an undertaking that it is giving away all its rights as beneficial owner of the securities.', '18',
 M('The FPI should also provide undertaking that it is giving away all its rights as the beneficial owner of the security(ies).'))
C('INV/WRO/449', 3, 'Dividends after write-off', [['Custodian', 'Receives monetary corporate benefits'], ['Question', 'Where do they go?'], ['Deadline', '30 days'], ['Rule', 'Part C para 18(v)']],
 'Where do they go?', 'To SEBI’s Investor Protection and Education Fund within 30 days of receipt', ['To the FPI', 'To the issuer', 'To the DDP'], ['Not to the FPI.', 'Not back to the issuer.', 'Not to the DDP.'],
 'Monetary corporate benefits received by the custodian are credited to the Investors Protection and Education Fund of SEBI not later than 30 days from receipt.', '18',
 M('Monetary corporate benefits if received by the custodians shall be credited to the Investors Protection and Education Fund of SEBI not later than 30 days from the date of receipt of the same.'))
C('INV/WRO/450', 2, 'Frozen demat after write-off', [['Custodian', 'Cannot extinguish electronic securities'], ['Question', 'What must it do?'], ['Rule', 'Part C para 18(iii)'], ['Date', 'Today']],
 'What must it do?', 'Freeze the depository account with the reason “Write off securities as per client request” and inform the depositories', ['Delete the account', 'Sell the securities', 'Do nothing'], ['It freezes, not deletes.', 'No sale.', 'Action is needed.'],
 'Because electronic securities cannot be extinguished, the custodian freezes the depository account with the reason “Write off securities as per client request” and informs the depositories.', '18',
 M('custodian shall freeze depository account with reason being ‘Write off securities as per client request’ in the depository system and intimate such action to Depositories.'))
D_('INV/ODI/460', 3, 'Index ODIs and the 20% rule', [['ODI', 'Issued on a global index'], ['Indian weight', '15% of the index'], ['Hedged', 'Onshore in India'], ['Question', 'Is it an ODI?']],
 'Is it an ODI?', 'No. Where the Indian underlying is under 20% of a non-proprietary index, it is not regarded as an ODI even if hedged onshore', ['Yes always', 'Yes if hedged', 'Yes above 10%'], ['The 20% threshold applies.', 'Hedging does not change it.', 'The test is 20%, not 10%.'],
 'For non-proprietary indices such as MSCI World, trades where the Indian underlying is less than 20% of the index are not ODIs even if hedged onshore.', '1(iv)',
 M('In determining whether a derivative instrument issued is an ODI or not, the threshold for trades with non-proprietary indices (e.g. MSCI World or MSCI EM Asia) as underlying shall be taken as 20%'))
D_('INV/ODI/461', 2, 'Synthetic shorts', [['Issuer', 'FPI'], ['Product', 'ODI giving the client a short on an Indian stock'], ['Question', 'Allowed?'], ['Rule', 'Part D para 1(v)']],
 'Is it allowed?', 'No. Synthetic short activities remain prohibited for FPIs', ['Yes if hedged', 'Yes for Category I', 'Yes for 30 days'], ['Hedging does not cure it.', 'Category is not the test.', 'No time-limited exception.'],
 'Synthetic short activities, where ODIs have the effect of a short sale in Indian securities, continue to be prohibited for FPIs.', '1(v)',
 M('Synthetic short activities, where ODI are issued which has the effect of short sale in the Indian securities, continue to be prohibited for FPIs.'))
D_('INV/ODI/462', 3, 'Subscriber and its manager', [['ODI issuer', 'Subscriber acts through an investment manager from a FATF member country'], ['Question', 'What must the issuer ensure?'], ['Rule', 'Part D para 1(vi)'], ['Date', 'Today']],
 'What must it ensure?', 'That it has collected documents or information enough to satisfy itself about the subscriber and manager relationship', ['Nothing', 'That the manager is a bank', 'That SEBI has approved'], ['Documentation is required.', 'Not necessarily a bank.', 'No approval needed.'],
 'The ODI issuer must collect documents or information sufficient to satisfy itself about the relationship between the subscriber and its investment manager from a FATF member country.', '1(vi)',
 M('ODI issuer shall ensure that it has collected documents/ information enough to satisfy itself with regard to the relationship between the ODI subscriber and its Investment Manager'))
D_('KYC/ODI/463', 2, 'ODI KYC records', [['ODI issuing FPI', 'Holds subscriber KYC'], ['Question', 'What must it do?'], ['Rule', 'Part D para 2(ii)'], ['Date', 'Today']],
 'What must it do?', 'Maintain the KYC documents at all times and make them available to SEBI on demand', ['Delete them after a year', 'Send them to SEBI monthly', 'Keep them only with the custodian'], ['It keeps them.', 'On demand, not monthly.', 'The issuer keeps them.'],
 'ODI issuing FPIs maintain KYC documents on ODI subscribers at all times and make them available to SEBI on demand.', '2',
 M('The ODI issuing FPIs shall maintain with them at all times the KYC documents regarding ODI subscribers and should be made available to SEBI on demand.'))
D_('KYC/ODI/464', 3, 'High-risk ODI subscribers', [['ODI subscriber', 'High-risk'], ['Question', 'How often is KYC reviewed?'], ['Others', 'Every three years'], ['Rule', 'Part D para 2(v)']],
 'How often?', 'Yearly', ['Every three years', 'Every five years', 'Every eight years'], ['That is for other subscribers.', 'Too long.', 'Too long.'],
 'KYC review of ODI subscribers follows risk criteria set by the issuer: yearly for high-risk subscribers and once every three years for others.', '2',
 M('a) In case of high risk ODI subscribers, on yearly basis'), f'{MCN}, Part D para 2', M('b) In case of all other ODI subscribers, once every three years.'))
D_('KYC/ODI/465', 2, 'Suspicious ODI activity', [['ODI issuer', 'Notices suspicious subscriber activity'], ['Question', 'Where is a report filed?'], ['Rule', 'Part D para 2(vi)'], ['Date', 'Today']],
 'Where?', 'With the Indian Financial Intelligence Unit', ['With the stock exchange', 'With RBI', 'With the depository'], ['FIU-IND receives it.', 'Not RBI.', 'Not the depository.'],
 'ODI issuing FPIs file suspicious transaction reports, if any, with the Indian Financial Intelligence Unit in relation to ODIs issued by them.', '2',
 M('ODI issuing FPIs shall file suspicious transaction reports, if any, with the Indian Financial Intelligence Unit, in relation to the ODIs issued by it.'))
D_('OBL/ODI/466', 2, 'Reporting ODI transfers', [['ODI issuer', 'Files monthly ODI reports'], ['Question', 'What must the monthly report now include?'], ['Rule', 'Part D para 3(i)'], ['Date', 'Today']],
 'What must it include?', 'All intermediate transfers during the month', ['Only the final holder', 'Only new issuances', 'Nothing more'], ['Intermediate transfers are included.', 'Not only the final holder.', 'More is required.'],
 'Monthly ODI reports must also include all the intermediate transfers during the month.', '3',
 M('The Board decided that in the monthly reports on ODIs all the intermediate transfers during the month would also be required to be reported.'))
D_('OBL/ODI/467', 2, 'Reconfirming ODI positions', [['ODI issuer', 'Holds outstanding ODI positions'], ['Question', 'How often must it reconfirm positions?'], ['Rule', 'Part D para 3(ii)'], ['Date', 'Today']],
 'How often?', 'On a semi-annual basis', ['Monthly', 'Annually', 'Never'], ['Not monthly.', 'Not annually.', 'It is required.'],
 'ODI issuers reconfirm ODI positions semi-annually and report any divergence from monthly data to SEBI.', '3',
 M('ODI Issuers shall be required to carry out reconfirmation of the ODI positions on a semiannual basis.'))
D_('OBL/ODI/468', 3, 'CEO certificate on ODI controls', [['ODI issuer', 'Calendar year just ended'], ['Question', 'Who signs the periodic evaluation certificate, and by when?'], ['Rule', 'Part D para 3(iii)'], ['Date', 'Today']],
 'Who and when?', 'The Chief Executive Officer or equivalent, within one month of the end of every calendar year', ['The compliance officer, within a year', 'The custodian, within a month', 'The CEO, within three months'], ['The CEO signs.', 'The CEO signs.', 'The window is one month.'],
 'ODI issuers review controls, systems and procedures periodically; a certificate is submitted annually to SEBI by the CEO or equivalent within one month from the close of every calendar year.', '3',
 M('A certificate in this regard should be submitted on an annual basis to SEBI by the Chief Executive Officer or equivalent of the ODI Issuer.', 'within one month from the close of every calendar year.'))
D_('OBL/ODI/469', 2, 'Monthly ODI reports', [['ODI issuer', 'Report for December'], ['Question', 'By when?'], ['Rule', 'Part D para 3(iv)'], ['Date', 'Today']],
 'By when?', 'By the 10th of the following month', ['By the end of the month', 'By the 25th', 'Within a quarter'], ['The deadline is the 10th.', 'The deadline is the 10th.', 'Monthly, not quarterly.'],
 'Reports must be submitted by the 10th of every month for the previous month in the format specified by SEBI.', '3',
 M('Following reports need to be submitted by the 10th of every month for the previous month in the format specified by SEBI'))
finish()
