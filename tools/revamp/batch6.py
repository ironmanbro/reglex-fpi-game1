import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def A(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, ch='II'):
    add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, 'Master Circular (30 May 2024) Part A para ' + para, MCN + ', Part A para ' + para, q1)
A('ONB/CLI/280', 2, 'Quarterly client list', [['FPI', 'Category II manager investing for clients'], ['Quarter end', '31 December'], ['Question', 'When must client details reach the DDP?'], ['Table', 'Table 3']],
 'When are the client details due?', 'Quarterly, by the end of the month following the calendar quarter', ['Annually', 'Monthly', 'Only at registration'],
 ['The cycle is quarterly.', 'Monthly is more frequent than required.', 'It is a recurring duty.'],
 'The FPI provides complete investor details of its clients quarterly (end of calendar quarter) by the end of the following month to the DDP.', '2(iv)',
 M('iv. FPI has to provide complete investor details of its clients (if any) on quarterly basis (end of calendar quarter) by end of the following month to DDP as below.'))
A('ONB/CLI/281', 3, 'Clients and the 50% stake', [['Client', 'Holds more than 50% in the FPI'], ['Client also', 'Invests directly as an FPI'], ['Question', 'How are the investments treated?'], ['Rule', 'Clubbing']],
 'How are the investments treated?', 'They are clubbed with the client’s investments made through the regulated FPI', ['Kept separate', 'Clubbed only if the client is a company', 'Ignored if below INR 100 crore'],
 ['The Master Circular clubs them.', 'Entity type is not the test.', 'No size threshold applies.'],
 'Investments made by each such client directly as an FPI or through its investor group are clubbed with investments made by clients holding more than 50% in the FPI through the regulated FPI.', '2(v)',
 M('Investments made by each such client, either directly as FPI and/or through its investor group shall be clubbed with the investments made by such clients', 'appropriately regulated FPIs.'))
A('ONB/FAT/282', 2, 'KYC rule by FATF status', [['FPI', 'Asset manager from a non-FATF country'], ['Clients', 'Family offices'], ['Question', 'Whose KYC standard applies?'], ['Rule', 'Part A 2(iv)']],
 'Which standard applies?', 'Indian KYC requirements, including identification and verification of beneficial owners', ['Its home-country standard', 'Whichever is lower', 'No KYC needed'],
 ['That applies only to FATF members.', 'The Indian standard applies.', 'KYC is required.'],
 'FPIs from non-FATF member countries perform KYC of clients, including identification and verification of beneficial owners, as per Indian KYC requirements. FATF-member FPIs follow home-jurisdiction requirements.', '2(iv)',
 M('FPIs from non - FATF member countries should perform KYC of their clients including identification and verification of beneficial owner as per Indian KYC requirements.'))
A('ONB/IFS/283', 2, 'Applicant in an IFSC', [['Applicant', 'Set up in GIFT IFSC'], ['Regime', 'SEBI IFSC guidelines'], ['Question', 'Does the Reg 4 proviso apply?'], ['Rule', 'Part A 2(v)']],
 'Does the proviso apply?', 'Yes, to applicants incorporated or established in an IFSC under SEBI’s IFSC guidelines and rules', ['No, IFSCs are excluded', 'Only if it is a bank', 'Only after two years'],
 ['IFSC entities are expressly covered.', 'Entity type is not the test.', 'No waiting period exists.'],
 'The proviso under Regulation 4 applies to applicants incorporated or established in an IFSC under SEBI (International Financial Services Centres) Guidelines and rules.', '2(v)',
 M('The proviso under Regulation 4 of the Regulations will be applicable to those applicants incorporated or established in an International Financial Service Centre'))
A('ONB/MIM/284', 2, 'Several managers, several registrations', [['Entity', 'Pension fund with three investment managers'], ['Plan', 'One registration per manager'], ['DDPs', 'Different DDP for each'], ['Question', 'Allowed?']],
 'Is it allowed?', 'Yes. Multiple registrations mentioning each manager are allowed, with different DDPs, and investments are clubbed for limits', ['No, one registration only', 'Yes, but one DDP only', 'Yes, but limits apply separately'],
 ['MIM structures allow multiple registrations.', 'Different DDPs are allowed.', 'Investments are clubbed.'],
 'An entity engaging multiple investment managers can obtain multiple FPI registrations naming each manager, may appoint different DDPs, and investments are clubbed for monitoring investment limits.', '3(i)',
 M('Where an entity engages multiple investment managers (MIM) for managing its investments', 'monitoring of investment limits.'))
A('ONB/MIM/285', 1, 'One PAN across MIM registrations', [['Structure', 'MIM structure with three registrations'], ['Question', 'How many PANs?'], ['Rule', 'Part A 3(ii)'], ['Date', 'Today']],
 'How many PANs?', 'The same PAN for all registrations under the structure', ['A new PAN for each', 'A PAN only for the first', 'None; PAN is not required'],
 ['PAN is shared.', 'Each registration shares the first PAN.', 'PAN is required.'],
 'FPIs registered under a MIM structure shall have the same PAN.', '3(ii)', M('Such FPIs registered under MIM structure shall have the same PAN.'))
A('ONB/REN/286', 2, 'Unpaid continuance fee', [['FPI', 'Last fee paid up to 31 March'], ['Event', 'No fee after that'], ['Question', 'What is its status on 1 April?'], ['Rule', 'Part A 4']],
 'What happens to the registration?', 'It ceases to be valid after the date up to which the last fee was paid', ['It continues for another year', 'It is suspended for 90 days', 'It remains valid until SEBI notifies'],
 ['The registration lapses at the paid-up date.', 'No 90-day grace.', 'SEBI notification is not needed.'],
 'Where the FPI has not paid continuance fees, its registration ceases to be valid after the date up to which the last registration fees were paid.', '4 (as renumbered by the 30 Oct 2026 circular)',
 M('Where the FPI has not paid fees for continuance of its registration, its FPI registration shall cease to be valid after the date, up to which, the last registration fees were duly paid by the FPI.'))
A('ONB/REN/287', 3, 'Late for continuance', [['FPI', 'Registration expired two weeks ago'], ['Plan', 'Apply for continuance'], ['Question', 'Possible?'], ['Rule', 'Part A 4']],
 'Can it apply for continuance?', 'No. It must surrender the earlier registration and apply afresh', ['Yes, with a late fee', 'Yes, within 30 days', 'Yes, with SEBI approval'],
 ['Continuance is barred after expiry.', 'No 30-day cure period for continuance exists.', 'SEBI approval is not the route.'],
 'An FPI cannot apply for continuance after expiry; if it still wants registration, it makes a fresh application after surrendering the earlier registration.', '4 (as renumbered by the 30 Oct 2026 circular)',
 M('An FPI cannot apply for continuance after expiry of its registration.', 'surrender of its earlier FPI registration.'))
A('ONB/REN/288', 3, 'Fee paid, review pending', [['FPI', 'Paid the fee before validity ends'], ['DDP', 'KYC review incomplete because the FPI has not sent documents'], ['Date', 'Validity date has passed'], ['Question', 'May it buy?']],
 'May it make fresh purchases?', 'No. No further purchases until the DDP gives intimation of continuance', ['Yes, the fee is paid', 'Yes, up to 10% of holdings', 'Yes, for 30 days'],
 ['Fee payment alone is not enough.', 'No percentage allowance.', 'No 30-day allowance.'],
 'If the DDP received the fee before validity but the due-diligence is incomplete because the FPI did not submit information, no further purchases are permitted until the DDP intimates continuance.', '4 (as renumbered by the 30 Oct 2026 circular)',
 M('If DDP is in receipt of registration fees prior to validity date but the due-diligence including KYC review is not complete by the validity date', 'intimation of continuance is given by DDP.'))
A('ONB/CRT/289', 1, 'Who generates the registration number', [['DDP', 'Grants a certificate of registration'], ['Question', 'Who generates the registration number?'], ['Source', 'Master Circular'], ['Date', 'Today']],
 'Who generates the number?', 'SEBI generates it; the DDP grants the certificate bearing it', ['The DDP', 'The depository', 'The custodian bank'],
 ['The DDP grants the certificate, SEBI generates the number.', 'Depositories do not generate it.', 'Custodians do not generate it.'],
 'The DDP grants the certificate of registration bearing the registration number generated by SEBI.', '5',
 M('The designated depository participant shall grant the certificate of registration, bearing registration number generated by SEBI.'))
A('ONB/REJ/290', 2, 'A second try with another DDP', [['Applicant', 'Rejected by DDP A'], ['Reason', 'Missing documents (technical)'], ['Plan', 'Apply to DDP B'], ['Question', 'What must DDP B do?']],
 'What must DDP B do?', 'Ascertain why it was rejected and, for technical grounds, ensure the deficiency is cured before assessing afresh', ['Refuse any previously rejected applicant', 'Ignore the earlier rejection', 'Ask SEBI to approve'],
 ['Re-application is allowed.', 'The DDP must check the reasons.', 'No SEBI approval is needed.'],
 'A DDP may consider an application rejected by another DDP, but must ascertain the reasons and, for technical grounds, ensure the deficiencies are rectified before assessing it afresh on merit.', '6(i)',
 M('A DDP may consider an FPI application, which has been previously rejected by another DDP. However, before considering such an application, the DDP shall ascertain the reasons for which the application was rejected.'))
A('ONB/REJ/291', 1, 'Logging a rejection', [['DDP', 'Rejects an application'], ['Database', 'Maintained by NSDL and CDSL'], ['Question', 'What must the DDP record?'], ['Rule', 'Part A 6(ii)']],
 'What must it record?', 'The reason for the rejection, accessible to all DDPs', ['Nothing', 'Only the applicant name', 'The reason, visible only to SEBI'],
 ['The reason must be entered.', 'The reason, not just the name.', 'All DDPs can see it.'],
 'Depositories maintain a database of applicants; a DDP rejecting an application states the reason, visible to all DDPs.', '6(ii)',
 M('Where an FPI application is rejected by a DDP, the DDP shall mention the reason for such rejection in the database, which would be accessible to all DDPs.'))
A('DDO/MAN/292', 1, 'The DDP manual', [['DDP', 'Handles hundreds of FPIs'], ['Question', 'Does it need a written manual?'], ['Content', 'Systems and procedures'], ['Rule', 'Part A 7(ii)']],
 'Does it need a manual?', 'Yes, setting out systems and procedures for effective and efficient discharge of its DDP functions', ['No, practice is enough', 'Only if SEBI inspects', 'Only for large DDPs'],
 ['A manual is mandatory.', 'It is not inspection-triggered.', 'It applies to every DDP.'],
 'Every DDP shall have a manual setting out systems and procedures for the effective and efficient discharge of its DDP functions.', '7(ii)',
 M('Every DDP shall have a manual setting out systems and procedures to be followed for the effective and efficient discharge of its functions as a DDP.'), 'VI')
A('DDO/RPT/293', 2, 'Monthly application report', [['DDP', 'Applications received in March'], ['Report', 'Annexure C format'], ['Question', 'By when to SEBI?'], ['Rule', 'Part A 8(i)']],
 'When is the March report due?', 'By the 10th of April', ['By 30 April', 'By 31 March', 'Quarterly'],
 ['The deadline is the 10th of the following month.', 'The year-end date is wrong.', 'It is monthly.'],
 'Every DDP submits monthly reports on applications received in the Annexure C format, latest by the 10th of the following month.', '8(i)',
 M('The report pertaining to a month may be submitted by DDPs to SEBI latest by 10th of the following month.'), 'VI')
A('DDO/RPT/294', 2, 'Monthly fee report', [['Body', 'Depository or DDP'], ['Content', 'Fees collected for all registered FPIs'], ['Question', 'How often reported?'], ['Rule', 'Part A 8(ii)']],
 'How often?', 'Monthly, in the Annexure D format', ['Annually', 'Quarterly', 'Only on request'],
 ['It is monthly.', 'Quarterly is too slow.', 'It is not request-based.'],
 'The Depository or DDP submits monthly reports of fees collected for all FPIs registered by it, in the Annexure D format.', '8(ii)',
 M('Depository/DDP shall submit to SEBI monthly reports of the fees collected for all the FPIs registered by it'), 'VI')
A('ONB/NAM/295', 2, 'A name change in disguise', [['FPI', 'Changes its name'], ['Reality', 'The beneficial owner also changes'], ['Question', 'Can it be processed as a name change?'], ['Rule', 'Part A 9']],
 'Is it a mere name change?', 'No. The undertaking must state it is a mere name change with no change in beneficial ownership, category or structure', ['Yes, any name change qualifies', 'Yes, if documents are notarised', 'Yes, if it is done within 6 months'],
 ['The undertaking limits the route.', 'Notarisation does not fix the change.', 'Timing is not the test.'],
 'An undertaking must state it is a mere name change and does not involve change in beneficial ownership, category or structure.', '9(ii)',
 M('An undertaking by the FPI shall be given stating that it is a mere name change and does not involve change in beneficial ownership, category or structure.'))
A('ONB/NAM/296', 2, 'PAN after a name change', [['FPI', 'Changed its name'], ['PAN records', 'Still show the old name'], ['Question', 'By when must it apply to change PAN records?'], ['Rule', 'Part A 9(iv)']],
 'By when?', 'As soon as possible but not later than seven working days', ['Within 90 days', 'At the next continuance', 'Not required'],
 ['The limit is seven working days.', 'Continuance is too late.', 'It is required.'],
 'The FPI must, as soon as possible but not later than seven working days, apply for the change of name in the PAN records.', '9(iv)',
 M('FPI shall as soon as possible but not later than seven working days apply for appropriate change in name in the PAN records, pursuant to its name change.'))
A('ONB/NAM/297', 3, 'Tax liability and the new certificate', [['DDP', 'Issues a fresh certificate after a name change'], ['Statement', 'Name change granted without prejudice to tax'], ['Question', 'What does it mean?'], ['Rule', 'Part A 9(iii)']],
 'What does the statement mean?', 'The name change does not affect any tax liability or implication in India', ['SEBI waives tax', 'The DDP guarantees tax', 'The FPI is exempt from tax'],
 ['It preserves tax liability.', 'No guarantee exists.', 'No exemption is given.'],
 'The fresh certificate states that the name change has been granted without prejudice to any tax liability or implication in India.', '9(iii)',
 M('including a statement that the name change has been granted without prejudice to any tax liability/ implication in India.'))
A('ONB/SUR/298', 2, 'Surrender needs a clean slate', [['FPI', 'Wants to surrender its registration'], ['Holdings', 'Still has securities and an open derivative'], ['Question', 'Can the DDP seek an NOC?'], ['Rule', 'Part A 10']],
 'Can the DDP seek the NOC?', 'No. Holdings must be nil and there must be no outstanding derivative positions first', ['Yes, anytime', 'Yes, if holdings are under 5%', 'Yes, if the FPI pays a fee'],
 ['Nil holdings and positions are required.', 'No percentage test.', 'A fee does not change it.'],
 'The DDP seeks SEBI’s NOC to process surrender after ensuring holdings in security and bank accounts are nil and there are nil outstanding derivative positions.', '10(i)',
 M('DDP shall seek a “No Objection Certificate” (NOC) from the Board to process such surrender after ensuring that the holdings', 'nil outstanding derivative positions.'))
A('ONB/SUR/299', 3, 'After the NOC', [['DDP', 'Received SEBI NOC'], ['CP code', 'Active'], ['Question', 'By when must the CP code be deactivated?'], ['Rule', 'Part A 10(iii)(b)']],
 'By when?', 'Within 10 working days from receipt of the NOC', ['Within 30 days', 'Within the same day', 'Within 6 months'],
 ['The window is 10 working days.', 'Same day is not required.', 'Six months is too long.'],
 'The DDP ensures all accounts held as FPI are closed and the CP code is deactivated within 10 working days of receiving the NOC.', '10(iii)(b)',
 M('the CP code is deactivated within 10 working days from the date of receipt of NOC from SEBI.'))
A('ONB/SUR/300', 2, 'Dues before surrender', [['FPI', 'Wants to surrender'], ['Dues', 'SEBI fees pending'], ['Question', 'Can the DDP seek NOC?'], ['Rule', 'Part A 10(iii)(a)']],
 'Can the NOC be sought?', 'No. The DDP must confirm there are no pending dues or fees to SEBI and no pending actions or proceedings', ['Yes, dues can be settled later', 'Yes, with a bank guarantee', 'Yes, if dues are under USD 500'],
 ['Pending dues block the NOC.', 'Guarantees do not substitute.', 'No threshold applies.'],
 'Before applying for the NOC the DDP confirms the accounts have nil balance and are blocked, there are no dues or fees pending towards SEBI, and no actions or proceedings pending.', '10(iii)(a)',
 M('There are no dues/ fees pending towards SEBI.'))
A('ONB/CUS/301', 2, 'Moving to a new custodian', [['FPI', 'Approved to move custodian'], ['Time', 'Thirty days'], ['Question', 'What if it needs more time?'], ['Rule', 'Part A 11(iii)']],
 'What may it do?', 'Give reasons and seek an extension of a further 30 days from the DDP', ['Nothing; the move lapses', 'Extend itself by 90 days', 'Ask SEBI for six months'],
 ['An extension route exists.', 'The extension is 30 days, not 90.', 'The DDP, not SEBI, extends.'],
 'After approval the FPI transfers accounts and assets within 30 days; if not, it gives reasons and seeks an extension of a further 30 days from the DDP.', '11(iii)',
 M('the FPI will need to transfer accounts and assets to the new DDP/Custodian within a period of 30 days. In case the transition does not take place within the stipulated time', 'for a further period of 30 days.'))
A('ONB/CUS/302', 3, 'Global custodian moves clients', [['Global custodian', 'Wants to change the local custodian for its FPI clients'], ['Authority', 'Clients have not explicitly authorised it'], ['Question', 'Can it request the change?'], ['Rule', 'Part A 11(i)']],
 'Can it request the change?', 'No. It needs explicit authorisation from the client', ['Yes, global custodians may always act', 'Yes, if the client is Category I', 'Yes, with SEBI’s consent'],
 ['Authorisation must be explicit.', 'Category is not the test.', 'SEBI consent is not the route.'],
 'A Global Custodian may send the change request on behalf of its FPI clients only if explicitly authorised by the client.', '11(i)',
 M('provided such Global Custodian has been explicitly authorized to take such steps by the client.'))
A('ONB/CUS/303', 3, 'The new DDP and old due diligence', [['New DDP', 'Takes over an FPI'], ['Old DDP', 'Carried out full due diligence'], ['Question', 'May the new DDP rely on it?'], ['Rule', 'Part A 11(iv)']],
 'May it rely on it?', 'Yes, but it must carry out adequate due diligence when the FPI applies for continuance', ['No, it must redo everything', 'Yes, with no further checks ever', 'Yes, for five years'],
 ['Reliance is allowed.', 'Further checks occur at continuance.', 'No five-year rule.'],
 'The new DDP may rely on the old DDP’s due diligence but must carry out adequate due diligence at continuance.', '11(iv)',
 M('the new DDP (i.e. transferee) may rely on the due diligence carried out by the old DDP. However, the new DDP is required to carry out adequate due diligence at the time when the FPI applies for continuance of its registration.'))
A('ONB/SEG/304', 3, 'Adding a share class', [['FPI', 'Umbrella fund adds a new sub-fund investing in India'], ['Question', 'When must BO information be provided?'], ['Rule', 'Part A 12(i)'], ['Date', 'Today']],
 'When is BO information due?', 'Prior to investing in India through the new sub-fund', ['After the first trade', 'At the next continuance', 'Within 30 days of investing'],
 ['BO information comes first.', 'Continuance is too late.', 'Not after investing.'],
 'For an added sub-fund or share class with a segregated portfolio that invests in India, the FPI provides BO information before investing through it.', '12(i)',
 M('in case of addition of fund / sub fund / share class /equivalent structure with segregated portfolio that invests in India, the FPI shall be required to provide BO information prior to investing in India', 'new fund/sub fund/share class/equivalent structure.'))
A('ONB/SEG/305', 3, 'BO details not submitted', [['FPI', 'Has segregated portfolios'], ['Event', 'Did not provide BO details at continuance'], ['Question', 'Consequence?'], ['Rule', 'Part A 12(ii)']],
 'What is the consequence?', 'No fresh purchases until it is compliant', ['A small fine', 'Registration ends', 'Nothing until the next year'],
 ['The restriction is a purchase block.', 'Registration continues.', 'Consequences apply now.'],
 'If BO details for each sub-fund or share class are not submitted by the prescribed timelines, the FPI is not allowed to make fresh purchases until it complies.', '12(ii)',
 M('In case of non-submission of BO details within the prescribed timelines, the FPI shall not be allowed to make fresh purchases till the time it is compliant with the said requirement.'))
A('ONB/RCL/306', 2, 'Falling out of the category', [['FPI', 'Category I, no longer meets the criteria'], ['Question', 'What must it do?'], ['Block', 'Fresh purchases'], ['Rule', 'Part A 13']],
 'What must it do?', 'Promptly notify its DDP to be reclassified; fresh purchases are blocked until additional KYC is complied with', ['Wait for SEBI to notice', 'Continue until continuance', 'Surrender at once'],
 ['Notification is the FPI’s duty.', 'Waiting is not allowed.', 'Surrender is not required.'],
 'An FPI that fails eligibility for its category notifies its DDP promptly to be reclassified; the DDP blocks fresh purchases until additional KYC requirements are complied with.', '13',
 M('If an FPI registered under a particular category/sub-category fails to comply with applicable eligibility requirements, it shall promptly notify this change to its DDP to be reclassified under appropriate category/sub-category.'))
finish()
