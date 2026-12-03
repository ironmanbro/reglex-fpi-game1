import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def A(ref, d, title, facts, q, ok, wrong, whyn, why, part, para, q1, q2s='', q2=''):
    add(ref, 'II', d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part {part} para {para}', f'{MCN}, Part {part} para {para}', q1, q2s, q2)
A('ONB/RCL/310', 3, 'Blocked for 180 days', [['FPI', 'Reclassification pending; fresh purchases blocked'], ['Holding', 'Still holds securities after 180 days'], ['Question', 'What happens next?'], ['Rule', 'Part A 13']],
 'What happens next?', 'It is referred to SEBI for further action', ['The DDP cancels the registration', 'Nothing; holdings may stay', 'The custodian sells the securities'],
 ['The Master Circular refers such FPIs to SEBI.', 'Holding on past 180 days is not tolerated.', 'The custodian does not force a sale.'],
 'The FPI may sell securities it has bought; if it still holds securities 180 days after blocking, it is referred to SEBI for further action.', 'A', '13',
 M('If such FPI continues to hold securities 180 days after blocking, such FPI shall be referred to SEBI for any further action.'))
A('MON/JUR/311', 3, 'Changing jurisdiction', [['FPI', 'Moves its seat from one country to another'], ['DDP', 'Asked to update the jurisdiction'], ['Question', 'Can the DDP process it?'], ['Rule', 'Part A 14(ii)']],
 'Can the DDP process the change?', 'No. The FPI may apply for a new FPI registration', ['Yes, with a fee', 'Yes, within 30 days', 'Yes, if SEBI agrees'],
 ['A jurisdiction change is not processed.', 'No 30-day route.', 'SEBI agreement is not the route.'],
 'The DDP re-assesses material changes but shall not process any request for change in jurisdiction; the FPI may apply for new registration.', 'A', '14(ii)',
 M('However, DDP shall not process any request for change in jurisdiction of the FPI and in such cases, FPI may apply for new FPI registration.'))
A('MON/DLY/312', 3, 'Which late changes get a quick email', [['DDP', 'Learns of a late change of senior managing official'], ['Question', 'Does the 2-working-day email to SEBI apply?'], ['Excluded', 'Name, SMO, BO not changing investor grouping'], ['Rule', 'Part A 14(iii)']],
 'Does the quick email apply?', 'No. Changes in name, senior managing official or beneficial owner not changing grouping are excluded', ['Yes, all late changes', 'Yes, but within 10 days', 'Only if the delay exceeds 12 months'],
 ['SMO changes are excluded.', 'The timeline is two working days.', 'The test is the type of change.'],
 'DDPs report delays in certain material changes, excluding name change, change in senior managing official and BO change not leading to change in investor grouping, within 2 working days by email.', 'A', '14(iii)',
 M('DDPs shall continue to submit delay in intimation of certain material changes (excluding change in Name, Change in Senior Managing Official and Change in Beneficial owner not leading to change in Investor Grouping)'))
A('MON/JUR/313', 2, 'A country drops off the list', [['FPI', 'Registered when its country was compliant'], ['Event', 'Country ceases to be a member of the IOSCO MMoU'], ['Question', 'What may the FPI do?'], ['Rule', 'Part A 15']],
 'What may it do?', 'Sell or hold existing securities, but not make fresh purchases until the jurisdiction complies', ['Nothing; it must liquidate at once', 'Continue to buy for 90 days', 'Buy freely'],
 ['It may sell or hold.', 'Fresh buying is blocked.', 'Buying is restricted.'],
 'If a compliant jurisdiction becomes non-compliant, the custodian blocks fresh purchases until compliance, but the FPI may sell or continue to hold securities already bought. The DDP informs SEBI.', 'A', '15(i)',
 M('then concerned Custodian shall not allow such FPIs to make fresh purchases till the time the jurisdiction/FPI is compliant with the Regulations.', 'already purchased by it.'))
A('MON/SAN/314', 3, 'On the UN sanctions list', [['FPI', 'An underlying investor with 30% of the corpus appears on the UNSC Sanctions List'], ['Question', 'What must the custodian do?'], ['Timeline', 'Notify SEBI'], ['Rule', 'Part A 15']],
 'What must the custodian do?', 'Stop any further buy or sell in the account and notify SEBI as soon as possible but not later than two working days', ['Block only buys', 'Notify SEBI within 30 days', 'Wait for SEBI instructions'],
 ['Both buy and sell are blocked.', 'The time limit is two working days.', 'No waiting for instructions.'],
 'If the FPI or underlying investors with 25% or more of the corpus, or identified on control, come under the UNSC Sanctions List, the custodian stops buying and selling and notifies SEBI within two working days.', 'A', '15',
 M('Further, in case the FPI itself or its underlying investors contributing twenty-five percent or more in the corpus of the FPI or identified on the basis of control, come under the Sanctions List notified by the United Nations Security Council', 'custodian'),
 f'{MCN}, Part A para 15', M('shall not allow any further buy/sell in the account of such FPI and shall as soon as possible but not later than two working days notify such instances to SEBI.'))
A('MON/OTH/315', 1, 'A new compliance officer', [['FPI', 'Changes its Compliance Officer'], ['Contact', 'Also a new address'], ['Question', 'What does the DDP do?'], ['Rule', 'Part A 16']],
 'What does the DDP do?', 'Takes note and updates the records', ['Re-register the FPI', 'Cancel the certificate', 'Refer to SEBI'],
 ['Minor changes need only record updates.', 'No cancellation.', 'No referral.'],
 'DDPs take note of other changes such as Compliance Officer, contact details and address, and update the records.', 'A', '16',
 M('DDP shall take note of the other changes such as change in Compliance Officer, change in contact details and address and update the records accordingly.'))
A('KYC/CAT/320', 2, 'High-risk country Category I', [['FPI', 'Category I from a high-risk jurisdiction, not under Reg 5(a)(i)'], ['Question', 'Which KYC documentation applies?'], ['Rule', 'Part B para 1 note ii'], ['Date', 'Today']],
 'Which KYC set applies?', 'The documentation for Category II FPIs', ['Category I documentation', 'A reduced set', 'None until the first trade'],
 ['The note raises it to Category II.', 'It is not reduced.', 'KYC is needed before trading.'],
 'For Category I FPIs from a high-risk jurisdiction (other than those under Reg 5(a)(i)), KYC documentation equivalent to Category II applies.', 'B', '1',
 M('For FPI Category - I coming from high-risk jurisdiction (other than those registered under Regulation 5(a)(i), the KYC documentation equivalent to FPI Category II shall apply.'))
A('KYC/CAT/321', 2, 'Category II treated like Category I', [['FPI', 'Category II registered under Reg 5(b)(i)'], ['Question', 'Which KYC set?'], ['Extra', 'BO format'], ['Rule', 'Part B para 1 note iii']],
 'Which KYC set applies?', 'Category I documentation, with BO details in the specified format', ['Category II documentation', 'Half of Category I', 'None'],
 ['Reg 5(b)(i) FPIs are lifted to Category I documentation.', 'No half set exists.', 'KYC is required.'],
 'A Category II FPI registered under Reg 5(b)(i) provides KYC documentation equivalent to Category I, but BO details must be in the specified format.', 'B', '1',
 M('FPI Category – II registered under Regulation 5(b)(i), shall provide KYC documentation equivalent to FPI Category - I. However, BO details need to be provided in specified format.'))
A('KYC/REL/322', 3, 'Relying on the group’s KYC', [['Local custodian', 'Wants to rely on the global custodian’s KYC'], ['Global custodian', 'Regulated, from a FATF member country'], ['Documents', 'Non-PAN KYC'], ['Question', 'May it rely?']],
 'May the local custodian rely?', 'Yes, for non-PAN KYC documents, with an undertaking, while still collecting constitution documents and BO declarations and uploading evidence of reliance on the KRA', ['No, never', 'Yes, including PAN', 'Yes, with no further steps'],
 ['Reliance is permitted for non-PAN KYC.', 'PAN is excluded.', 'Further steps remain.'],
 'For non-PAN KYC documents a local custodian can rely on KYC carried out by a regulated entity of the same financial group from a FATF member country, with an undertaking; it must still collect constitution documents and BO declarations and upload evidence of reliance on the KRA.', 'B', '1',
 M('For non-PAN related KYC documents (including KYC form), a local custodian can rely on KYC carried out by another entity of the same financial group', 'home jurisdiction standards.'))
A('KYC/DOC/323', 1, 'A prospectus instead of a charter', [['FPI', 'Fund with no formal constitutive document'], ['Offered', 'Prospectus'], ['Question', 'Acceptable?'], ['Rule', 'Part B para 1 note v']],
 'Is the prospectus acceptable?', 'Yes. A prospectus or information memorandum is acceptable instead of an official constitutional document', ['No, only MoA', 'Only if notarised', 'Only for Category I'],
 ['The note allows it.', 'Notarisation is not stated.', 'It applies to both categories.'],
 'A prospectus and Information Memorandum are acceptable in lieu of an official constitutional document.', 'B', '1',
 M('Prospectus and Information Memorandum are acceptable in lieu of an official constitutional document.'))
A('KYC/FAT/324', 1, 'FATCA at account opening', [['FPI', 'Opening a demat account'], ['Document', 'FATCA/CRS form'], ['Question', 'When is it needed?'], ['Rule', 'Part B para 1 note vi']],
 'When is it needed?', 'At the time of account opening', ['After the first year', 'At continuance', 'Never for FPIs'],
 ['It is needed upfront.', 'Not deferred to continuance.', 'It is required.'],
 'Valid FATCA/CRS documentation must be submitted at the time of account opening.', 'B', '1',
 M('Valid FATCA / CRS documentations is required to be submitted at the time of account opening.'))
A('KYC/PAN/325', 2, 'PAN for signatories', [['FPI', 'Fund with foreign authorised signatories'], ['Request', 'Intermediary asks for PAN of each signatory and UBO'], ['Question', 'Is PAN mandatory for them?'], ['Rule', 'Part B para 1 note vii']],
 'Is PAN mandatory?', 'No. PAN is not mandatory for UBOs, senior management and authorised signatories', ['Yes, for all', 'Yes, for UBOs only', 'Yes, for signatories only'],
 ['They are excluded.', 'UBOs are excluded too.', 'Signatories are excluded too.'],
 'PAN is not mandatory for UBO, senior management and authorised signatories of the FPI.', 'B', '1',
 M('PAN is not mandatory for UBO, senior management and authorized signatories of FPI.'))
A('KYC/PAN/326', 1, 'Certifying the PAN card', [['FPI', 'Submits a PAN copy'], ['Intermediary', 'Wants it certified'], ['Question', 'Is certification needed?'], ['Rule', 'Part B para 1 note vii']],
 'Is certification needed?', 'No. No certification of the PAN document is required from the FPI', ['Yes, notarised', 'Yes, apostilled', 'Yes, by the custodian'],
 ['No certification is needed.', 'Apostille is not needed.', 'No custodian certification is needed.'],
 'The intermediary can verify PAN online on the Income Tax department website, and no certification of the PAN document is required from the FPI.', 'B', '1',
 M('To clarify no certification of PAN document required from FPI.'))
A('KYC/PAN/327', 2, 'UN agency and PAN', [['Entity', 'Multilateral agency exempt from Indian tax'], ['Question', 'Is PAN mandatory?'], ['Source', 'KYC note viii'], ['Date', 'Today']],
 'Is PAN mandatory?', 'No. PAN is not mandatory for UN entities and multilateral agencies exempt from paying taxes or filing returns in India', ['Yes', 'Yes, unless it has no investments', 'Only for UN entities'],
 ['The note exempts them.', 'Investment level is not the test.', 'Multilateral agencies are also exempt.'],
 'PAN is not mandatory for UN entities or multilateral agencies exempt from paying taxes or filing tax returns in India.', 'B', '1',
 M('PAN is not mandatory for UN entities/multilateral agencies exempt from paying taxes/filing tax returns in India.'))
A('KYC/BRL/328', 3, 'No paper, no Board Resolution', [['FPI', 'Investment manager from a FATF member country'], ['Interaction', 'No exchange of physically signed documents with the local broker'], ['Question', 'Is Board Resolution and ASL needed?'], ['Rule', 'Part B para 1 note ix']],
 'Are they needed?', 'No. They are not required if there is no exchange of physically signed documents or agreements', ['Yes always', 'Yes for Category II', 'Yes for each trade'],
 ['The note drops them.', 'Category is not the test.', 'No per-trade requirement.'],
 'The Board Resolution and authorised signatory list are not required if there is no exchange of physically signed documents or agreements between the local broker and the FPI or its authorised representative investment manager regulated in a FATF member country.', 'B', '1',
 M('Board Resolution and the authorized signatory list (ASL) is also not required if there is no exchange of physically signed documents'))
A('KYC/FRM/329', 1, 'One form is enough', [['FPI', 'KYC Form Part I and II details are all in the main form'], ['Question', 'Is a separate KYC form needed?'], ['Rule', 'Part B para 1 note xi'], ['Date', 'Today']],
 'Is a separate form needed?', 'No. If all information is in the form itself, no separate KYC Form is required', ['Yes always', 'Yes for Category II', 'Yes for continuance'],
 ['No separate form is needed.', 'Category is not the test.', 'It is not needed at continuance either.'],
 'If all information required in the KYC Form (Part I and II) is provided in the form itself, no separate KYC Form is required.', 'B', '1',
 M('If all information required in KYC Form (Part I and II) is provided in Form itself, no separate KYC Form (Part I and II) will be required to be submitted.'))
A('KYC/BNK/330', 1, 'Sharing KYC with the bank', [['Intermediary', 'Holds an FPI’s KYC'], ['Bank', 'Needs it for the FPI bank account'], ['Question', 'May the intermediary share?'], ['Rule', 'Part B para 2']],
 'May it share?', 'Yes, based on appropriate authorisation', ['No, KYC is confidential', 'Yes, without any authorisation', 'Only with SEBI'],
 ['Sharing is advised.', 'Authorisation is needed.', 'Banks are covered.'],
 'Intermediaries are advised to share the relevant KYC documents with the concerned banks based on appropriate authorisation.', 'B', '2',
 M('Intermediaries are advised to share the relevant KYC documents with the banks concerned based on appropriate authorization.'))
A('KYC/CUS/331', 2, 'Demat accounts at both depositories', [['FPI', 'Holds demat accounts at NSDL and CDSL'], ['Plan', 'Appoint a different custodian for each'], ['Question', 'Allowed?'], ['Rule', 'Part B para 3']],
 'Is it allowed?', 'No. It may appoint only one custodian', ['Yes, one per depository', 'Yes, with SEBI approval', 'Yes, for Category II'],
 ['Only one custodian is allowed.', 'No approval route.', 'Category is not the test.'],
 'If an FPI holds separate depository accounts in both NSDL and CDSL, it may appoint only one custodian.', 'B', '3',
 M('In case, a FPI holds separate depository accounts in both NSDL and CDSL, it is allowed to appoint only one custodian.'))
A('KYC/BO/332', 1, 'Who is a beneficial owner', [['Term', 'Beneficial Owner'], ['Source', 'Rule 9 of the PMLA Rules'], ['Question', 'What is a BO?'], ['Rule', 'Part B para 4']],
 'What is a beneficial owner?', 'A natural person who ultimately owns or controls an FPI', ['Any shareholder', 'The fund manager', 'The custodian'],
 ['A BO is a natural person.', 'A manager is not necessarily a BO.', 'A custodian is not a BO.'],
 'Beneficial Owners are the natural persons who ultimately own or control an FPI, identified per Rule 9 of the PMLA Rules.', 'B', '4',
 M('Beneficial Owners (BOs) are the natural persons who ultimately own or control an FPI'))
A('KYC/BO/333', 1, 'No BO details for Category I', [['FPI', 'Category I under Reg 5(a)(i)'], ['Question', 'Must it provide BO details?'], ['Rule', 'Part B para 4(ii)'], ['Date', 'Today']],
 'Must it?', 'No. Category I FPIs registered under Reg 5(a)(i) are exempt', ['Yes', 'Only above 10%', 'Only on request'],
 ['They are exempt.', 'No 10% test for them.', 'They are exempt, not on request.'],
 'Category I FPIs registered under Regulation 5(a)(i) are exempt from providing BO details.', 'B', '4',
 M('Category I FPI registered under Regulation 5(a)(i) are exempt from providing BO details.'))
A('KYC/BO/334', 2, 'Lower threshold for risky countries', [['FPI', 'Category II from a high-risk jurisdiction'], ['Question', 'What materiality threshold may intermediaries apply?'], ['Rule', 'Part B para 4(iii)'], ['Date', 'Today']],
 'What threshold may apply?', 'A lower materiality threshold of 10%', ['25%', '50%', 'No threshold'],
 ['Lower than 25%.', 'Lower than 50%.', 'A threshold applies.'],
 'For FPIs from high-risk jurisdictions (other than Category I under Reg 5(a)(i)), intermediaries may apply a lower materiality threshold of 10% to identify BOs.', 'B', '4',
 M('the intermediaries may apply lower materiality threshold of 10% for identification of BO.'))
A('KYC/BO/335', 3, 'The intermediate owner that is itself a Category I FPI', [['FPI', 'Owned by an entity eligible as a Category I FPI under Reg 5(a)(i)'], ['Question', 'Must look-through continue?'], ['Rule', 'Part B para 4(iv)'], ['Date', 'Today']],
 'Must it continue?', 'No. No further BO identification is needed for such an intermediate owner', ['Yes, to the natural person', 'Yes, once more', 'Only for Category II'],
 ['The look-through stops.', 'Not even once more.', 'Category is not the test.'],
 'If the intermediate shareholder or owner entity is eligible for registration as Category I under Reg 5(a)(i), no further identification and verification of its beneficial owner is needed.', 'B', '4',
 M('In case the intermediate shareholder/ owner entity is eligible for registration as Category I FPI under Regulation 5(a)(i), there is no need for further identification'))
A('KYC/SMO/336', 2, 'Senior managing official', [['Term', 'SMO'], ['Question', 'Who is an SMO?'], ['Use', 'BO identification'], ['Rule', 'Part B para 4(v)']],
 'Who is an SMO?', 'An individual designated by the FPI who holds a senior management position and makes key decisions', ['Any employee', 'The custodian officer', 'The largest investor'],
 ['An SMO holds a senior position.', 'Not the custodian’s staff.', 'Investor size is not the test.'],
 'The senior managing official is an individual designated by the FPI who holds a senior management position and makes key decisions relating to the FPI.', 'B', '4',
 M('The term senior managing official (SMO), for identification as BO, means individual(s) as designated by the FPI'))
A('KYC/BO/337', 3, 'Foreign company exemption', [['Applicant', 'Foreign company'], ['Claim', 'Exemption from BO rules under Rule 9(3)(f) of the PMLA Rules'], ['Question', 'Entitled?'], ['Rule', 'Part B para 4(vi)']],
 'Is it entitled?', 'No. No foreign company is entitled to that exemption', ['Yes if listed', 'Yes if Category I', 'Yes if under 10%'],
 ['Listed foreign companies are not exempt either.', 'Category is not the test.', 'No threshold exemption.'],
 'No foreign company is entitled to exemption under Rule 9(3)(f) of the PMLA Rules.', 'B', '4',
 M('No foreign company shall be entitled to exemption under Rule 9(3)(f) of PMLA Rules.'))
A('KYC/BO/338', 3, 'The nominee owner', [['FPI', 'Owned through a nominee shareholder'], ['Question', 'Can the nominee be reported as BO?'], ['Rule', 'Part B para 4(vii)'], ['Date', 'Today']],
 'Can the nominee be the BO?', 'No. The BO should not be a nominee of another person; the real BO must be identified', ['Yes, nominees may be BOs', 'Yes, if registered', 'Only if a lawyer'],
 ['A nominee is not the real BO.', 'Registration is not the test.', 'A lawyer nominee is not a BO either.'],
 'The BO should not be a nominee of another person and the real BO should be identified.', 'B', '4',
 M('It is clarified that BO should not be a nominee of another person and real BO should be identified.'))
A('KYC/BO/339', 3, 'Partnership structures', [['FPI', 'General Partner / Limited Partnership fund'], ['Question', 'How are BOs identified?'], ['Rule', 'Part B para 4'], ['Date', 'Today']],
 'How are BOs identified?', 'On an ownership or entitlement basis and on a control basis', ['On ownership only', 'On control only', 'Not required'],
 ['Both bases apply.', 'Control also counts.', 'It is required.'],
 'BOs of FPIs with a General Partner / Limited Partnership structure are identified on both ownership or entitlement basis and control basis.', 'B', '4',
 M('BOs of FPIs having General Partner/Limited Partnership structure shall be identified on ownership or entitlement basis and control basis.'))
A('KYC/DAT/340', 2, 'Protecting BO data', [['Body', 'KYC Registration Agency'], ['Data', 'BO and SMO personal information'], ['Question', 'What must it do?'], ['Rule', 'Part B para 6']],
 'What must the KRA do?', 'Secure the personal information of the BO including the SMO', ['Publish it', 'Share freely', 'Delete it yearly'],
 ['It must be secured.', 'Not freely shared.', 'No yearly deletion is stated.'],
 'KRAs secure personal information about the beneficial owner, including the SMO, and make it available to intermediaries only on a need-to-know basis.', 'B', '6',
 M('The KYC Registration Agencies (KRAs) shall secure personal information provided with regard to beneficial owner including SMO of FPI.'))
finish()
