import sys; sys.path.insert(0, "revamp")
from batch import *
R = lambda a, b=None: ext('REGS', a, b)
G = 'FPI Regs 2019, Reg 22'
add('OBL/PAN/520', 'V', 1, 'The fund without a tax number',
 [['FPI', 'Cobalt Fund, newly registered'], ['PAN', 'Not yet applied for'], ['Plan', 'Start buying shares this week'], ['Question', 'What does the regulation require?']],
 'What must it do?', 'Obtain a Permanent Account Number from the Income Tax Department',
 ['Nothing; the DDP gives one automatically', 'Use the PAN of its custodian bank', 'Wait for SEBI to issue a PAN'],
 ['Reg 22(1)(f) puts the duty on the FPI.', 'A custodian PAN cannot stand in.', 'The Income Tax Department issues PAN, not SEBI.'],
 'An FPI must obtain a PAN from the Income Tax Department. The duty is the FPI, not its custodian or SEBI.', G + '(1)(f)', RGN + ', Regulation 22(1)(f)', R('(f) obtain a Permanent Account Number from the Income Tax Department;'))
add('OBL/FIT/521', 'V', 2, 'A director with a bad record',
 [['FPI', 'Delta Opportunities Fund'], ['Issue', 'Key director was barred by a regulator years ago'], ['Question', 'Which duty is at risk?'], ['Standard', 'Schedule II test']],
 'Which obligation is in doubt?', 'The duty to remain a fit and proper person under Schedule II of the Intermediaries Regulations, 2008',
 ['The duty to hold a PAN', 'The duty to keep securities free of encumbrances', 'The duty to engage a DDP'],
 ['A bar is not about the PAN.', 'Encumbrances relate to securities, not people.', 'Engaging a DDP is a different duty.'],
 'Reg 22(1)(h) requires the FPI to be a fit and proper person on the criteria in Schedule II of the SEBI (Intermediaries) Regulations, 2008.', G + '(1)(h)', RGN + ', Regulation 22(1)(h)', R('(h) be a fit and proper person based on the criteria specified in Schedule II of the Securities and Exchange Board of India (Intermediaries) Regulations, 2008;'))
add('OBL/KYC/522', 'V', 2, 'Who checks the fund investors?',
 [['FPI', 'Open-ended fund from Luxembourg'], ['Question', 'Who runs KYC on the fund’s own investors?'], ['Rule', 'Home-jurisdiction rules'], ['DDP role', 'Checks the FPI itself']],
 'Who is responsible for KYC on the fund investors?', 'The FPI, under the rules applicable to it in the jurisdiction where it is organised',
 ['The DDP, for every investor', 'SEBI directly', 'The depository'],
 ['The DDP does KYC on the FPI, not the FPI’s investors.', 'SEBI does not do investor KYC.', 'Depositories do not do investor KYC.'],
 'The FPI must undertake necessary KYC on its shareholders or investors in line with the rules of the jurisdiction where it is organised.', G + '(1)(i)', RGN + ', Regulation 22(1)(i)', R('(i) undertake necessary KYC on its shareholders/investors in accordance with the rules applicable to it in the jurisdiction where it is organised;'))
add('OBL/ENC/523', 'V', 2, 'Pledging the portfolio',
 [['FPI', 'Granite Fund'], ['Plan', 'Pledge shares to a lender for a private loan'], ['Other', 'No legal requirement for the pledge'], ['Question', 'Allowed?']],
 'Is the pledge allowed?', 'No. Securities must be free of encumbrances; only encumbrances created to meet statutory or regulatory requirements are excluded',
 ['Yes. Any pledge is allowed with DDP consent', 'Yes, if less than half the portfolio is pledged', 'Yes, if disclosed in the annual return'],
 ['Reg 22(1)(k) bars encumbrances.', 'There is no half-portfolio allowance.', 'Disclosure does not cure a barred pledge.'],
 'Securities held by FPIs must be free from all encumbrances, but an encumbrance created to meet a statutory or regulatory requirement is not counted.', G + '(1)(k)', RGN + ', Regulation 22(1)(k) and Explanation', R('(k) ensure that securities held by foreign portfolio investors are free from all encumbrances. Explanation – An encumbrance created to meet any statutory and regulatory requirements shall not be considered under this clause.'))
add('OBL/ENC/524', 'V', 3, 'Margin for the clearing corporation',
 [['FPI', 'Granite Fund'], ['Event', 'Posts securities as margin to meet an exchange requirement'], ['Reason', 'Regulatory margin on derivatives'], ['Question', 'Does that breach the encumbrance rule?']],
 'Is it a breach?', 'No. An encumbrance created to meet a statutory or regulatory requirement does not count',
 ['Yes, every encumbrance is a breach', 'Yes, unless SEBI approves each margin call', 'No, because margin is not a form of encumbrance'],
 ['The Explanation carves out regulatory encumbrances.', 'No per-call approval is mentioned.', 'Margin pledge is an encumbrance; it is excluded by the Explanation.'],
 'The Explanation to Reg 22(1)(k) provides that an encumbrance created to meet statutory or regulatory requirements is not considered under the clause.', G + '(1)(k) Explanation', RGN + ', Regulation 22(1)(k) Explanation', R('Explanation – An encumbrance created to meet any statutory and regulatory requirements shall not be considered under this clause.'))
add('OBL/INF/525', 'V', 1, 'A government request lands',
 [['FPI', 'Willow Fund'], ['Request', 'An Indian government agency asks for records of its India activity'], ['Plan', 'Wait to see if the DDP objects'], ['Question', 'Must it respond?']],
 'What must the FPI do?', 'Submit the information, records or documents when required by SEBI or any other Indian Government agency',
 ['Refuse unless the DDP approves', 'Answer only SEBI, not other agencies', 'Reply within three years'],
 ['Reg 22(1)(d) does not make the request depend on the DDP.', 'The duty covers any Government agency in India.', 'No three-year window is stated.'],
 'As and when required by the Board or any other Government agency in India, the FPI must submit information, records or documents on its FPI activities.', G + '(1)(d)', RGN + ', Regulation 22(1)(d)', R('(d) as and when required by the Board or any other Government agency in India, submit any information, record or documents in relation to its activities as a foreign portfolio investor;'))
add('OBL/LAW/526', 'V', 1, 'Which laws apply?',
 [['FPI', 'Overseas pension fund'], ['Argument', 'It says only its home law applies'], ['Activity', 'FPI investments in India'], ['Question', 'Which laws bind its FPI activity?']],
 'What is the correct position?', 'It must at all times subject itself to the extant Indian laws, rules, regulations, guidelines and circulars for its FPI activities',
 ['Only its home-country law', 'Only SEBI circulars', 'Indian law only if it is a Category I FPI'],
 ['Reg 22(1)(g) requires submission to Indian law.', 'Indian laws, rules and regulations apply too.', 'The duty applies to every category.'],
 'In relation to its FPI activities the FPI must at all times subject itself to the extant Indian laws, rules, regulations, guidelines and circulars.', G + '(1)(g)', RGN + ', Regulation 22(1)(g)', R('(g) in relation to its activities as foreign portfolio investor, at all times, subject itself to the extant Indian laws, rules, regulations, guidelines and circulars issued from time to time;'))
add('OBL/AML/527', 'V', 2, 'The DDP asks who really owns the client',
 [['FPI', 'Fund-of-funds'], ['Request', 'DDP asks for beneficial ownership details of its clients'], ['Basis', 'PMLA compliance'], ['Question', 'Must the FPI comply?']],
 'Must the FPI give the details?', 'Yes. It must provide additional information or documents, including beneficial ownership of its clients, when required by the DDP, SEBI or an enforcement agency',
 ['No. Client data is protected by home law', 'Only if SEBI itself asks', 'Only for Category II FPIs'],
 ['Reg 22(1)(j) overrides home confidentiality for this purpose.', 'The DDP may also require it.', 'The duty applies across categories.'],
 'The FPI must provide additional information or documents, including beneficial ownership details of its clients, as required by the DDP, the Board or an enforcement agency to ensure compliance with the PMLA, FATF standards and SEBI circulars.', G + '(1)(j)', RGN + ', Regulation 22(1)(j)', R('(j) provide any additional information or documents including beneficiary ownership details of their clients as may be required by the designated depository participant or the Board or any other enforcement agency', 'to ensure compliance with the Prevention of Money Laundering Act, 2002'))
add('OBL/OVS/528', 'V', 2, 'Fined abroad',
 [['FPI', 'Harrow Global Fund'], ['Event', 'Its home regulator fines it'], ['India impact', 'None yet'], ['Question', 'Must it tell anyone in India?']],
 'Does it have to report?', 'Yes. It must inform SEBI and its DDP of penalties, litigation, inspection findings or investigations by an overseas regulator, as SEBI specifies',
 ['No. Foreign penalties are not an Indian matter', 'Only if the fine is above a threshold', 'Only at continuance'],
 ['Reg 22(1)(e) covers overseas-regulator action.', 'The text sets no monetary threshold.', 'The duty is event-driven, not tied to continuance.'],
 'The FPI must inform the Board and the DDP of any penalty, pending litigation or proceedings, findings of inspections or investigations by an overseas regulator; the timeline is as specified by SEBI (Master Circular Part A para 14).', G + '(1)(e)', RGN + ', Regulation 22(1)(e)', R('inform the Board and the designated depository participant, in case of any penalty, pending litigation or proceedings, findings of inspections or investigations for which action may have been taken or is in the process of being taken by an overseas regulator against it'))
add('OBL/JNT/529', 'V', 2, 'The joint account',
 [['Account', 'A depository account in two names'], ['Holders', 'Two entities'], ['One holder', 'Meets FPI requirements; the other does not'], ['Question', 'Is the account fine?']],
 'Is the account valid?', 'No. Each joint holder must meet the FPI requirements and each is deemed to hold a depository account as an FPI',
 ['Yes. One compliant holder is enough', 'Yes, if the compliant holder is the first named', 'Yes, if both pay the fee jointly'],
 ['Reg 22(2) tests each holder.', 'Order of names is irrelevant.', 'Fee payment does not fix eligibility.'],
 'For jointly held depository accounts, each joint holder must meet the requirements specified for an FPI and is deemed to hold a depository account as an FPI.', G + '(2)', RGN + ', Regulation 22(2)', R('(2) In case of jointly held depository accounts, each of the joint holders shall meet the requirements', 'as a foreign portfolio investor.'))
add('OBL/GRP/530', 'V', 2, 'Two funds, one owner',
 [['FPI A', 'Registered fund, 60% owned by a parent'], ['FPI B', 'Registered fund, also 60% owned by the same parent'], ['Question', 'How are their limits treated?'], ['Date', 'Today']],
 'How are the two funds treated?', 'As one investor group; their investment limits are clubbed at the limit for a single FPI',
 ['Separately, each with its own limit', 'As one group only if both are Category I', 'As one group only if both hold the same securities'],
 ['Common ownership above fifty per cent clubs them.', 'The test is ownership or control, not category.', 'Holding the same securities is not the test.'],
 'FPIs with directly or indirectly common ownership of more than fifty per cent or common control form the same investor group and their limits are clubbed as for a single FPI.', G + '(3)', RGN + ', Regulation 22(3)', R('and directly or indirectly, having common ownership of more than fifty per cent or common control, shall be treated as part of the same investor group', 'applicable to a single foreign portfolio investor'))
add('OBL/GRP/531', 'V', 3, 'The big public pension and its sister fund',
 [['FPIs', 'Two public retail funds under common control'], ['Type', 'Open-ended mutual funds appropriately regulated'], ['Question', 'Is clubbing applied?'], ['Rule', 'Reg 22(4)']],
 'Are their limits clubbed?', 'No. Clubbing does not apply to appropriately regulated public retail funds',
 ['Yes. Common control always clubs', 'Yes, but only above ten per cent', 'No, but only if both are insurance companies'],
 ['Reg 22(4) carves out appropriately regulated public retail funds.', 'The carve-out is not tied to ten per cent.', 'Mutual funds and pension funds also count as public retail funds.'],
 'Reg 22(4) disapplies clubbing where the FPIs are appropriately regulated public retail funds, or majority-owned by one on a look-through basis, or public retail funds with appropriately regulated investment managers.', G + '(4)', RGN + ', Regulation 22(4)', R('(4) Notwithstanding anything contained in sub-regulation (3), the clubbing of investment limit of foreign portfolio investors having common control shall not be applicable where – (a) foreign portfolio investors are appropriately regulated public retail funds;'))
add('OBL/GRP/532', 'V', 3, 'What counts as a public retail fund?',
 [['Vehicle', 'A segregated insurance portfolio linked to one investor'], ['Claim', 'Treated as a public retail fund'], ['Question', 'Does it qualify?'], ['Source', 'Explanation to Reg 22(4)']],
 'Does it qualify?', 'No. An insurance company qualifies only where a segregated portfolio with one-to-one correlation to a single investor is not maintained',
 ['Yes. All insurers qualify', 'Yes, if the insurer is regulated at home', 'No, because insurers can never qualify'],
 ['The Explanation excludes one-to-one segregated portfolios.', 'Regulation at home is not the test for this limb.', 'Insurers qualify when no such portfolio is kept.'],
 'Public retail funds are open-to-retail mutual funds or unit trusts without accredited-investor requirements, insurers that do not keep single-investor segregated portfolios, and pension funds.', G + '(4) Explanation', RGN + ', Regulation 22(4) Explanation', R('mutual funds or unit trusts which are open for subscription to retail investors and which do not have specific investor type requirements like accredited investors;', 'pension funds.'))
add('OBL/OWN/533', 'V', 2, 'Showing the people behind the fund',
 [['FPI', 'Meets the Board’s size and concentration criteria'], ['Request', 'Provide information on persons with ownership, economic interest or control'], ['Manner', 'As SEBI specifies'], ['Question', 'Is it mandatory?']],
 'Must it provide the details?', 'Yes. An FPI meeting the criteria set by the Board must provide information or documents on persons with ownership, economic interest or control',
 ['No. Disclosure is voluntary', 'Only if a DDP requests it', 'Only for new registrations'],
 ['Reg 22(6) is mandatory for qualifying FPIs.', 'The duty arises from the criteria, not a DDP request.', 'It applies to existing FPIs meeting the criteria.'],
 'An FPI that fulfils the criteria specified by the Board shall provide information or documents in relation to the persons with any ownership, economic interest or control in it, in the manner the Board specifies.', G + '(6)–(7)', RGN + ', Regulation 22(6)', R('(6) A foreign portfolio investor that fulfils the criteria specified by the Board from time to time', 'in the foreign portfolio investor.'))
add('OBL/DDP/534', 'V', 2, 'Custodian is a different bank',
 [['FPI', 'Applying for registration'], ['DDP', 'Bank A'], ['Custodian', 'Bank B'], ['Question', 'Allowed?']],
 'Is the split allowed?', 'No. The DDP and the custodian of the FPI must at all times be the same entity',
 ['Yes. They may differ if both are SEBI-registered', 'Yes, for the first block only', 'Yes, with RBI approval'],
 ['Reg 24 requires the same entity.', 'No first-block exception exists.', 'RBI approval is not a route.'],
 'An applicant must engage a DDP, and at all times the DDP and the custodian of the FPI must be the same entity.', 'FPI Regs 2019, Reg 24', RGN + ', Regulation 24', R('An applicant seeking registration as a foreign portfolio investor shall engage a designated depository participant', 'shall be the same entity.'))
add('OBL/GRP/535', 'V', 1, 'Keeping the group file clean',
 [['FPI', 'Part of an investor group'], ['Issue', 'Group details at its DDP are two years old'], ['Duty', 'Reg 22(1)(l)'], ['Question', 'What must it do?']],
 'What does the regulation require?', 'Ensure that accurate details of its investor group are maintained with its DDP at all times',
 ['Update the details at each continuance', 'Update them when SEBI asks', 'Keep them only with SEBI, not the DDP'],
 ['The duty is at all times.', 'It does not wait for a request.', 'The details are held with the DDP.'],
 'The FPI must ensure that accurate details regarding its investor group are maintained with its DDP at all times. A proviso exempts FPIs investing only in Government Securities.', G + '(1)(l)', RGN + ', Regulation 22(1)(l)', R('(l) ensure that accurate details regarding its investor group are maintained with its designated depository participant at all times.'))
finish()
