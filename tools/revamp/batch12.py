import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def X(ch, part):
    def f(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, q2s='', q2=''):
        add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part {part}' + (f' para {para}' if para else ''), f'{MCN}, Part {part}' + (f' para {para}' if para else ''), q1, q2s, q2)
    return f
E_ = X('II', 'E'); F_ = X('VI', 'F')
E_('ONB/EFI/470', 2, 'Is an IFSC investor SEBI-regulated?', [['Investor', 'Eligible Foreign Investor operating in GIFT IFSC'], ['Question', 'Is it treated as regulated by SEBI?'], ['Rule', 'Part E'], ['Date', 'Today']],
 'Is it SEBI-regulated?', 'No. EFIs operating in an IFSC are not treated as entities regulated by SEBI', ['Yes always', 'Yes if it is also an FPI', 'Yes for commodity trades'], ['They are not so treated.', 'Even if an FPI, as an EFI it is not.', 'Not for commodities either.'],
 'EFIs operating in IFSC are not treated as entities regulated by SEBI; SEBI-registered FPIs may operate in IFSC without additional documentation or prior approval.', '',
 M('EFIs operating in International Financial Services Centre (IFSC) shall not be treated as entities regulated by SEBI.'))
E_('ONB/EFI/471', 2, 'An FPI wants to trade in GIFT City', [['FPI', 'SEBI-registered'], ['Plan', 'Operate in the IFSC as well'], ['Question', 'What approval is needed?'], ['Rule', 'Part E']],
 'What approval?', 'None additional. It may operate without extra documentation or a prior approval process', ['SEBI prior approval', 'RBI approval', 'A fresh registration'], ['No additional approval.', 'RBI is not required.', 'No fresh registration.'],
 'SEBI-registered FPIs proposing to operate in IFSC are permitted without additional documentation or prior approval.', '',
 M('Further, SEBI registered FPIs, proposing to operate in IFSC, shall be permitted, without undergoing any additional documentation and/or prior approval process.'))
E_('ONB/EFI/472', 1, 'EFI must be non-resident', [['Investor', 'A person resident in India'], ['Plan', 'Invest in IFSC as an EFI'], ['Question', 'Eligible?'], ['Rule', 'Part E(i)']],
 'Is it eligible?', 'No. An EFI must not be resident in India', ['Yes', 'Yes if Indian citizen abroad', 'Yes for small amounts'], ['Residence matters.', 'Citizenship is not the test.', 'No amount test.'],
 'An EFI must not be resident in India, not resident in a country named in FATF public statements for AML/CFT deficiencies, and not prohibited from dealing in the Indian securities market.', 'E(i)',
 M('a) the investor is not resident in India'))
E_('ONB/EFI/473', 3, 'FATF blacklisted country', [['Investor', 'Resident in a country subject to FATF counter-measures'], ['Question', 'Eligible as an EFI?'], ['Rule', 'Part E(i)(b)'], ['Date', 'Today']],
 'Eligible?', 'No. Residents of FATF-identified high-risk or insufficiently progressing jurisdictions are not eligible', ['Yes', 'Yes with enhanced KYC', 'Yes if SEBI is informed'], ['They are excluded.', 'Enhanced KYC does not cure it.', 'Informing SEBI does not cure it.'],
 'An EFI must not be resident in a country identified in the FATF public statement as a jurisdiction with strategic AML/CFT deficiencies subject to counter-measures, or one not making sufficient progress.', 'E(i)',
 M('b) the investor is not resident in a country identified in the public statement of FATF as: I. a jurisdiction having a strategic Anti-Money Laundering or Combating the Financing of Terrorism deficiencies to which counter measures apply;'))
E_('ONB/EFI/474', 3, 'Banned from Indian markets', [['Investor', 'Barred by SEBI from dealing in the Indian securities market'], ['Question', 'Eligible as an EFI?'], ['Rule', 'Part E(i)(c)'], ['Date', 'Today']],
 'Eligible?', 'No. An EFI must not be prohibited from dealing in the securities market in India', ['Yes, IFSC is separate', 'Yes after 90 days', 'Yes with approval'], ['The bar applies.', 'No waiting period.', 'No approval route.'],
 'The investor must not be prohibited from dealing in securities market in India.', 'E(i)',
 M('c) the investor is not prohibited from dealing in securities market in India.'))
E_('KYC/EFI/475', 3, 'Trading member does the checks', [['EFI', 'Not an FPI'], ['Intermediary', 'Trading member of an IFSC stock exchange'], ['Question', 'Whose due diligence may it use?'], ['Rule', 'Part E(ii)(a)']],
 'Whose due diligence may it use?', 'Its own, or that of a bank permitted by RBI to operate in IFSC', ['Only SEBI’s', 'Only the DDP’s', 'Nobody’s'], ['Own or bank’s.', 'Not only SEBI’s.', 'It needs some due diligence.'],
 'For an EFI not registered as an FPI, an IFSC trading member may do due diligence itself or rely on that of an RBI-permitted bank in IFSC at account opening.', 'E(ii)',
 M('a trading member of the recognized stock exchange in IFSC, may carry out the due diligence on its own or it may rely upon the due diligence carried out by a bank, which is permitted by RBI to operate in IFSC, during the account opening process of EFI.'))
E_('KYC/EFI/476', 3, 'KYC level for an EFI without an IFSC bank account', [['EFI', 'Not an FPI; no bank account in IFSC'], ['Question', 'Which KYC applies, and is PAN needed?'], ['Rule', 'Part E(ii)(b)'], ['Date', 'Today']],
 'What applies?', 'Category II FPI KYC; PAN is not applicable', ['Category I KYC with PAN', 'No KYC', 'Category II KYC with PAN'], ['Category II applies.', 'KYC is required.', 'PAN is not applicable.'],
 'Such EFIs follow KYC as applicable to Category II FPIs, but PAN does not apply for KYC of EFIs in IFSC.', 'E(ii)',
 M('In case of EFIs that are not registered with SEBI as FPI and also not having bank account in IFSC, KYC as applicable to Category II FPI as per the new FPI categorization shall be made applicable.', 'However, PAN shall not be applicable for KYC of EFIs in IFSC.') if False else M('KYC as applicable to Category II FPI as per the new FPI categorization shall be made applicable. However, PAN shall not be applicable for KYC of EFIs in IFSC.'))
E_('KYC/EFI/477', 2, 'Reusing an FPI’s onboarding', [['FPI', 'Registered; now participates in IFSC'], ['Question', 'Whose due diligence counts?'], ['Rule', 'Part E(ii)(c)'], ['Date', 'Today']],
 'Whose?', 'That carried out by the SEBI-registered intermediary at account opening and registration', ['None, redo all', 'The IFSC authority’s only', 'The FPI’s own'], ['It is considered.', 'No redo is required.', 'Intermediary’s checks count.'],
 'For FPIs participating in IFSC, due diligence carried out by the SEBI registered intermediary at account opening and registration is considered.', 'E(ii)',
 M('In case of participation of FPI in IFSC, due diligence carried out by SEBI registered Intermediary during the time of account opening and registration shall be considered.'))
E_('ONB/EFI/478', 2, 'Keeping the two markets apart', [['FPI', 'Operates in India and the IFSC'], ['Question', 'What must it ensure?'], ['Rule', 'Part E(iii)'], ['Date', 'Today']],
 'What must it ensure?', 'Clear segregation of funds and securities, and keep its custodian informed of IFSC participation', ['Nothing', 'One combined account', 'Pooling for efficiency'], ['Segregation is required.', 'Accounts stay separate.', 'Pooling is not allowed.'],
 'FPIs operating both in the Indian market and the IFSC ensure clear segregation of funds and securities and keep their custodians informed; custodians monitor compliance.', 'E(iii)',
 M('FPIs, who presently operate in Indian securities market and propose to operate in IFSC also, shall be required to ensure clear segregation of funds and securities.'))
E_('INV/CMD/479', 3, 'Commodity derivatives in the IFSC', [['EFI', 'Wants to trade agricultural commodity derivatives on an IFSC exchange'], ['Question', 'Allowed?'], ['Rule', 'Part E(iv)'], ['Date', 'Today']],
 'Is it allowed?', 'No. Only non-agricultural commodity derivatives, cash settled on overseas prices, denominated in foreign currency', ['Yes any commodity', 'Yes physically settled', 'Yes in rupees'], ['Non-agricultural only.', 'Cash settled only.', 'Foreign currency only.'],
 'EFIs and FPIs may participate in IFSC commodity derivatives limited to non-agricultural commodities, cash settled on overseas settlement prices, denominated in foreign currency.', 'E(iv)',
 M('a) The participation would be limited to the derivatives contracts in non- agricultural commodities only, b) Contracts would be cash settled on the settlement price determined on overseas exchanges, and c) All the transactions shall be denominated in foreign currency only.'))
F_('DDO/CHR/480', 1, 'The investor charter on the website', [['DDP', 'Has a charter in its drawer'], ['Question', 'What must it do with it?'], ['Rule', 'Part F'], ['Date', 'Today']],
 'What must it do?', 'Bring it to clients’ notice and display it prominently on its website', ['Keep it internal', 'Send it to SEBI only', 'Publish it yearly'], ['It must be public.', 'Not SEBI only.', 'Continuous display.'],
 'DDPs bring the Investor Charter to clients’ notice and prominently display it on their websites.', 'F',
 M('All the registered DDPs shall take necessary steps to bring the Investor Charter, as provided in “Annexure-H”, to the notice of their clients and ensure that the Investor Charter is prominently displayed on their respective website for ease of accessibility of investors.'))
F_('DDO/CMP/481', 2, 'Complaint data', [['DDP', 'Received complaints in the month'], ['Question', 'By when must it disclose complaint data on its website?'], ['Rule', 'Part F'], ['Date', 'Today']],
 'By when?', 'By the 7th of the succeeding month', ['By the 10th', 'By month-end', 'Quarterly'], ['The 7th, not the 10th.', 'The 7th, not month-end.', 'Monthly.'],
 'DDPs disclose monthly data on complaints received and redressal on their websites latest by the 7th of the succeeding month in the Annexure-I format.', 'F',
 M('Additionally, all DDPs shall disclose on their respective websites, the monthly data on complaints received and redressal thereof, latest by 7th of succeeding month'))
F_('DDO/NIL/482', 2, 'Nothing to report', [['DDP', 'Granted no registration or continuance last month'], ['Question', 'Does it still file the fee report?'], ['Rule', 'Annexure D'], ['Date', 'Today']],
 'Does it still file?', 'Yes. It must send a “Nil” report', ['No report is needed', 'Only a verbal note', 'Only quarterly'], ['A nil report is required.', 'Written report required.', 'Monthly.'],
 'If a DDP has not granted any registration or continuance in the previous month, it is still required to send a “Nil” report.', 'Annexure D',
 M('If a DDP has not granted any registration/continuance of registration during the previous month, then it is required to send a "Nil" report.'))
F_('KYC/BO/483', 3, 'Walking up the chain', [['FPI ABC', 'A trust, 75% held by XYZ Ltd'], ['XYZ', 'Controlled by PQR fund'], ['Individuals', 'Mr ST holds 35% and Mr UV 15% of PQR'], ['Question', 'Who is identified as BO at the 25% threshold?']],
 'Who is the BO?', 'Mr ST', ['Mr UV', 'Both', 'XYZ Ltd'], ['UV is at 15%.', 'UV is below threshold.', 'XYZ is an entity, not a natural person.'],
 'In the Annexure E illustration, XYZ and PQR are identified through look-through, and Mr ST at 35% is the BO whereas Mr UV at 15% is not.', 'Annexure E',
 M('Mr. ST is holding 35% in PQR fund and Mr. UV is holding 15% in PQR fund - So, Mr. ST needs to be identified as BO.'))
finish()
