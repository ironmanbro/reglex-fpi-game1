import sys; sys.path.insert(0, "revamp")
from batch import *
K = lambda a, b=None: ext('CIRC', a, b)
G = 'SEBI circular 10 Sep 2025 (GS-FPIs; effective 8 Feb 2026), SEBI/HO/AFD/AFD-PoD-3/P/CIR/2025/127'
def g(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, c=G, ch='GS'):
    add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, f'{c}, {para}', f'{c}, {para}', q1)
g('GSF/TRN/310', 3, 'Regular FPI moves to G-Sec only', [['FPI','Existing regular FPI holding equity and G-Secs'],['Wish','Become a GS-FPI'],['DDP check','Required'],['Question','What must the DDP ensure?']],
 'What must the DDP ensure?', 'The FPI has divested all holdings except Government Securities, and the demat account is closed or fail-safe controls bar other assets', ['Only that fees are paid', 'That equity is held below 10%', 'Nothing; a declaration is enough'],
 ['Fees are not the test.', 'No equity may remain.', 'A declaration is needed, but the DDP must also check divestment.'],
 'On a transition request to GS-FPI, DDPs ensure the FPI has divested all holdings except Government Securities, and with depositories that the demat account is closed or has fail-safe controls.', 'Part A para 19(iii)',
 K('DDPs shall ensure the FPI has divested all its holdings, except the securities permitted for GS-FPIs, i.e., Government Securities.'))
g('GSF/TRN/311', 3, 'G-Sec fund becomes a regular FPI', [['GS-FPI','Wants to buy equity'],['Question','What must it give DDP?']],
 'What must it give?', 'A declaration, incremental information and documents as applicable to a regular FPI', ['Only a declaration', 'Nothing; it can buy now', 'A fresh registration after 6 months'],
 ['Incremental documents are also required.', 'Equity needs prior transition.', 'No waiting period is stated.'],
 'A GS-FPI transitioning to regular FPI makes a declaration to its DDP, provides incremental information and documents applicable to regular FPIs, and complies as a regular FPI from the effective date.', 'Part A para 19(iv)',
 K('shall provide incremental information and submit documents as are applicable to a regular FPI.'))
g('GSF/TRN/312', 2, 'New applicant says it is G-Sec only', [['Applicant','New FPI, only Government Securities'],['Question','How does it identify as a GS-FPI?']],
 'How?', 'By a declaration to its DDP at onboarding', ['By a letter to SEBI', 'By a request to RBI', 'After a year of G-Sec trading'],
 ['The DDP receives it.', 'RBI is not the channel.', 'No trading history is needed.'],
 'New FPI applicants willing to invest only in Government Securities identify themselves as GS-FPIs by declaration to their DDPs at onboarding.', 'Part A para 19(i)',
 K('New FPI applicants willing to invest only in Government Securities may identify themselves as GS-FPIs by making appropriate declaration to their DDPs at the time of on boarding.'))
g('GSF/CHG/313', 3, 'Change at a G-Sec-only FPI', [['GS-FPI','Material change (Type I or II)'],['Question','By when must it inform and give documents?']],
 'By when?', 'As soon as possible and within 30 days', ['Within 7 days', 'At next renewal', 'Within 180 days'],
 ['Longer than 7 days is allowed.', 'Not deferred until renewal.', 'Too long.'],
 'GS-FPIs inform all material changes (Type I and II) and provide documents as soon as possible and within 30 days.', 'Part A para 14(i)(d)',
 K('in case of GS-FPIs, all material changes (both Type I and Type II) shall be informed and supporting documents (if any) shall be provided by such FPIs as soon as possible and within 30 days of such change.'))
g('GSF/KYC/314', 3, 'KYC review cycle for G-Sec fund', [['FPI','GS-FPI'],['Question','What sets its custodian KYC review periodicity?']],
 'What sets it?', 'It follows the periodicity applicable to its bank accounts as prescribed by RBI', ['A fixed 2 years', 'A fixed 10 years', 'The exchange rules'],
 ['No fixed 2-year rule applies to GS-FPIs.', '10 years is for SWAGAT-FI.', 'Exchanges do not set it.'],
 'For GS-FPIs, KYC review periodicity is harmonised with that for their bank accounts as prescribed by RBI.', 'Part B para 5(ii)',
 K('In case of GS-FPIs, periodicity of KYC review by custodians shall be harmonized with the applicable periodicity of KYC review of their respective bank accounts, as prescribed by RBI.'))
g('GSF/EFF/315', 2, 'When GS-FPI relief started', [['Circular','10 Sep 2025'],['Question','From when did these provisions apply?']],
 'From when?', '8 February 2026', ['10 Sep 2025', '1 Dec 2026', '1 Jun 2026'],
 ['That is the circular date.', 'That is another circular’s date.', 'That is the SWAGAT date.'],
 'The provisions came into force with effect from 8 February 2026.', 'para 6', K('The provisions of this circular shall come into force with effect from February 08, 2026.'))
g('GSF/SOP/316', 2, 'Who writes the SOP', [['Circular','Needs a standard operating procedure'],['Question','Who formulates it?']],
 'Who?', 'CDSSF, in consultation with SEBI', ['Each DDP', 'Each depository', 'The FPI'],
 ['A common SOP is needed.', 'Depositories do not write it.', 'FPIs do not write it.'],
 'CDSSF, in consultation with SEBI, formulates the SOP for implementing the circular.', 'para 5',
 K('Custodians and Designated Depository Participants Standards Setting Forum (CDSSF), in consultation with SEBI, shall formulate a standard operating procedure'))
g('GSF/GRP/317', 3, 'Investor group no longer needed', [['FPI','Invests only in Government Securities'],['Date','After 7 Sep 2026'],['Reason','RBI withdrew the concentration limit for the General Route on 5 Jun 2026'],['Question','Must it furnish investor group details?']],
 'Must it?', 'No. FPIs investing only in G-Secs need not furnish investor group details', ['Yes always', 'Yes if it uses the General Route', 'Only if registered before 2026'],
 ['The requirement was removed.', 'The General Route limit is withdrawn.', 'Registration date is irrelevant.'],
 'Since RBI withdrew the concentration limit for G-Sec investment through the General Route, FPIs investing only in G-Secs need not furnish investor group details.', 'paras 3–4',
 K('FPIs investing only in Government Securities shall not be required to furnish investor group details.'),
 c='SEBI circular 7 Sep 2026 (GS-FPIs, investor group), HO/(485)2026-AFD-POD2/I/20296/2026')
g('GSF/NRI/318', 3, 'Residents in a G-Sec fund', [['GS-FPI','Has resident Indian contributors'],['Question','What condition applies to their money?']],
 'What condition applies?', 'It comes through LRS and into global funds with Indian exposure below 50%', ['No condition', 'Only above INR 1 crore', 'Only through banks abroad'],
 ['A condition applies.', 'There is no value test.', 'LRS is the route.'],
 'For GS-FPIs, resident Indian individual contributions must be made through the LRS notified by RBI and be in global funds whose Indian exposure is less than 50%.', 'Part A para 1(ii)(da)',
 K('contribution of resident Indian individuals shall be made through the LRS notified by RBI and shall be in global funds whose Indian exposure is less than 50%.'))
O = 'SEBI circular 16 May 2025 (extension of ODI disclosure timeline), SEBI/HO/AFD/AFD-POD-3/P/CIR/2025/71'
g('INV/ODX/510', 2, 'Extension of ODI disclosure start', [['Original date','5 months after 17 Dec 2024'],['Revised date','?'],['Question','To when was the timeline extended?']],
 'To when?', '17 November 2025', ['17 May 2025', '1 Jan 2026', '8 Feb 2026'],
 ['That is the circular date.', 'Not the extended date.', 'That is the GS-FPI start date.'],
 'The timeline in paras 4 and 5 of the 17 Dec 2024 circular was extended to 17 November 2025.', 'para 3',
 K('it has been decided to extend the above timeline, prescribed under Paragraphs 4 and 5 of the said circular, to November 17, 2025.'), c=O, ch='V')
g('INV/ODX/511', 3, 'What did the extension cover', [['ODI rules','Paras 2.2 to 2.7 of the Dec 2024 circular'],['Question','What do those paras cover?']],
 'What do they cover?', 'Additional disclosures by ODI subscribers and FPIs with segregated portfolios', ['Fee changes', 'KYC review', 'Net settlement'],
 ['No fee changes.', 'KYC review is separate.', 'Net settlement is separate.'],
 'The delayed provisions covered additional disclosures by ODI subscribers and FPIs with segregated portfolios.', 'para 1',
 K('provided for additional disclosures to be made by ODI subscribers and FPIs with segregated portfolios.'), c=O, ch='V')
P = 'SEBI circular 20 Aug 2026 (digitally signed PoA), HO/19/34/14(8)2026-AFD-POD2/I/19251/2026'
g('KYC/POA/320', 2, 'No notary for digital PoA', [['FPI','Executes PoA with a digital signature under the IT Act, 2000'],['Question','Is notarisation, apostille or consularisation still needed?']],
 'Is it needed?', 'No. It removes that need', ['Yes, notarisation', 'Yes, apostille', 'Yes, consularisation'],
 ['Digital signing replaces it.', 'Digital signing replaces it.', 'Digital signing replaces it.'],
 'A digitally signed PoA under the IT Act, 2000 eliminates notarisation, apostillisation or consularisation.', 'para 3',
 K('This eliminates the need for notarisation, apostillisation or consularisation of Power of Attorney'), c=P, ch='SW')
g('KYC/POA/321', 2, 'Date digital PoA took effect', [['Circular','20 Aug 2026'],['Question','From when does it apply?']],
 'From when?', 'From 20 August 2026', ['From 1 Jan 2027', 'From 1 Dec 2026', 'From 1 Jun 2027'],
 ['That is a later date.', 'That is the KYC date.', 'That is the ETCD date.'],
 'The circular came into force on 20 August 2026.', 'para 5', K('The provisions of this circular shall come into force with effect from August 20, 2026.'), c=P, ch='SW')
N = 'SEBI circular 29 Jul 2025 (NRI position limits in ETD), SEBI/HO/MIRSD/MIRSD-PoD/P/CIR/2025/109'
g('NRI/CPC/330', 3, 'NRI derivative trader without CP code', [['Client','NRI trading exchange traded derivatives'],['Question','How are its position limits monitored?']],
 'How?', 'Like client-level limits, and the NRI limit equals the client-level limit', ['Under a separate NRI cap', 'Not monitored', 'Only by the clearing member'],
 ['The limit is the same as the client level.', 'Limits still apply.', 'Exchange or CC monitors.'],
 'Exchange or clearing corporation monitors NRI position limits like client-level limits, and the NRI limits are the same as client-level limits.', 'para 2',
 K('the Exchange/Clearing Corporation shall monitor the NRI position limits in the manner similar to the client level position limits monitored by them.'), c=N, ch='VI')
g('NRI/CPC/331', 2, 'Leaving the CP code', [['NRI','Holds a CP code'],['Question','Within how many days of the circular could it ask to exit?']],
 'Within how many days?', 'Within 90 days of issuance, by email request', ['7 days', '30 days', '1 year'],
 ['Too short.', '30 days is for exchange guidelines.', 'Too long.'],
 'Members give existing NRI clients an option to exit CP code by email within 90 days from issuance.', 'para 3.4',
 K('advise their members to provide an option to existing NRI clients to exit from CP code on submission of request through email communication within 90 days from issuance of this circular.'), c=N, ch='VI')
finish()
