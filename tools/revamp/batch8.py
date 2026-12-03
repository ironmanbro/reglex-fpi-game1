import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
def B(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, ch='II'):
    add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part B para {para}', f'{MCN}, Part B para {para}', q1)
def C(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, q2s='', q2=''):
    add(ref, 'IV', d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part C para {para}', f'{MCN}, Part C para {para}', q1, q2s, q2)
B('KYC/REC/350', 1, 'How long to keep KYC records', [['Custodian', 'FPI stopped trading in 2026'], ['Records', 'KYC originals'], ['Question', 'Minimum retention period?'], ['Litigation', 'None']],
 'How long?', 'At least five years from cessation of transactions', ['One year', 'Three years', 'Ten years'], ['Too short.', 'Too short.', 'The minimum is five years.'],
 'The custodian keeps KYC records in original for a minimum of five years from cessation of transactions with the FPI, and longer if litigation is pending until proceedings complete.', '7',
 M('The Custodian should maintain the KYC records in original for a minimum period of five years from the date of cessation of the transactions with the said FPI.'))
B('KYC/REC/351', 2, 'Records under litigation', [['FPI', 'Ceased transactions six years ago'], ['Dispute', 'Litigation pending'], ['Question', 'May the custodian discard the records?'], ['Rule', 'Part B para 7']],
 'May it discard them?', 'No. Records must be kept until the proceedings are complete', ['Yes after five years', 'Yes after ten years', 'Yes with SEBI approval'], ['Pending litigation extends the period.', 'Ten years is not the test.', 'Retention continues until proceedings end.'],
 'If any litigation is pending, KYC records are maintained until the completion of the proceedings.', '7',
 M('In case any litigation is pending, these records should be maintained till the completion of the proceedings.'))
B('KYC/ORG/352', 1, 'Copies without originals', [['FPI', 'Sends photocopies of constitutive documents'], ['Originals', 'Not produced'], ['Question', 'What makes the copies acceptable?'], ['Rule', 'Part B para 8(i)']],
 'What makes them acceptable?', 'Proper attestation by entities authorised to attest', ['Nothing; copies are fine', 'A self-certification', 'A cover letter'], ['Copies need attestation.', 'Self-certification is no longer required.', 'A letter is not attestation.'],
 'Copies should be accompanied by originals; where the original is not produced, copies are properly attested by authorised entities. Self-certification is no longer required.', '8',
 M('Copies of all the documents submitted by the applicant should be accompanied by originals for verification.', 'Additional requirement of self-certification of documents is no longer required.'))
B('KYC/SWF/353', 2, 'Attestation by SWIFT', [['FPI', 'Bank official certifies copies'], ['Channel', 'SWIFT MT 599 free-format message'], ['Question', 'Does that satisfy attestation?'], ['Rule', 'Part B para 8(ii)']],
 'Is it accepted?', 'Yes, certification by authorised bank officials through SWIFT may be accepted in lieu of physical attestation', ['No, only physical attestation', 'Only for Category I', 'Only up to 10 documents'], ['SWIFT certification is allowed.', 'Category is not the test.', 'No document limit.'],
 'Authorised bank officials of multinational foreign banks or any RBI-regulated bank may certify copies through SWIFT mechanism, sending copies digitally and certifying authenticity by a free-format SWIFT message.', '8',
 M('In lieu of physical attestation, certification of copies of original documents by authorized bank officials', 'verification of documents.'))
B('KYC/TRN/354', 1, 'Documents in another language', [['FPI', 'Address proof in Japanese'], ['Question', 'What is required?'], ['Rule', 'Part B para 8(iii)'], ['Date', 'Today']],
 'What is required?', 'A translation into English', ['Nothing', 'A translation into Hindi', 'A new document'], ['Translation is needed.', 'English is required.', 'A translation suffices.'],
 'If any proof of identity or address is in a foreign language, translation into English is required.', '8',
 M('If any proof of identity or address is in a foreign language, then translation into English is required.'))
B('KYC/ADR/355', 1, 'Matching names and addresses', [['FPI', 'Form shows a slightly different address from the proof'], ['Question', 'Does that pass?'], ['Rule', 'Part B para 8(iv)'], ['Date', 'Today']],
 'Does that pass?', 'No. Name and address on the Form must match the documentary proof', ['Yes, near matches pass', 'Yes, if the DDP agrees', 'Only for names'], ['They must match.', 'DDP discretion does not override.', 'Both name and address must match.'],
 'The name and address on the Form should match with the documentary proof submitted. If more than one address is provided, proof should be enclosed.', '8',
 M('Name & address of the applicant mentioned on Form, should match with the documentary proof submitted.'))
B('KYC/POA/356', 1, 'Who fills the form', [['FPI', 'Appointed a global custodian by PoA'], ['Question', 'May the custodian fill the Form?'], ['Rule', 'Part B para 8(vi)'], ['Date', 'Today']],
 'May the custodian fill it?', 'Yes, if authorised through the Power of Attorney', ['No, only the FPI', 'Only a lawyer', 'Only the DDP'], ['The PoA authorises it.', 'Lawyer is not required.', 'The DDP does not fill the FPI form.'],
 'The Global Custodian or the Local Custodian may fill the Form if authorised through the Power of Attorney.', '8',
 M('The Global Custodian or the Local Custodian may fill the Form, if authorized through the Power of Attorney (PoA).'))
B('KYC/IPV/357', 2, 'In-person verification', [['Client', 'A non-individual FPI'], ['Other client', 'An individual FPI, verified by web camera'], ['Question', 'Is in-person verification needed?'], ['Rule', 'Part B para 8(vii)']],
 'Is it needed?', 'Not for non-individuals; for individuals a web camera is allowed', ['Always in person', 'Only for individuals in person', 'Never required'], ['It is not needed for non-individuals.', 'Web camera IPV is allowed.', 'The rule differentiates.'],
 'In-person verification does not apply to a non-individual client, and IPV for individual clients through a web camera is allowed.', '8',
 M('In person verification is not applicable for a non-individual Client. IPV for individual clients through web camera shall be allowed.'))
B('KYC/PUB/358', 2, 'Public sources as evidence', [['Intermediary', 'Downloads regulator register page'], ['Attestation', 'Mentions source and signs'], ['Question', 'Is more attestation needed?'], ['Rule', 'Part B para 8(viii)']],
 'Is more attestation needed?', 'No. Attestation by a duly authorised official mentioning the source and signing is enough', ['Yes, notary too', 'Yes, apostille', 'Yes, by the FPI'], ['No further attestation is required.', 'No apostille.', 'FPI attestation is not required.'],
 'Intermediaries can rely on documents from reliable public sources; an authorised official attests by noting the source and signing, and no further attestation is needed.', '8',
 M('In addition to information provided by the client, the intermediaries can rely on documents / information available from reliable public sources'))
B('KYC/ATT/359', 2, 'Who may attest', [['Document', 'Copy of a charter'], ['Proposed attester', 'A friend of the fund manager'], ['Question', 'Is that acceptable?'], ['Rule', 'Part B para 8(ix)']],
 'Is it acceptable?', 'No. Only a Notary Public or officials of multinational foreign banks or RBI-regulated banks, with name, designation and seal', ['Yes, any adult', 'Yes, any lawyer', 'Yes, any director'], ['Attesters are limited.', 'A lawyer is not listed.', 'A director is not listed.'],
 'The persons authorised to attest are a Notary Public or officials of Multinational Foreign Banks or any bank regulated by RBI, affixing name, designation and seal.', '8',
 M('Notary Public, officials of Multinational Foreign Banks or any Bank regulated by Reserve Bank of India (Name, Designation & Seal should be affixed on the copy).'))
B('KYC/UTL/360', 1, 'Utility bill as address proof', [['FPI', 'Offers a gas bill'], ['Age', 'Three months old'], ['Question', 'Is it valid?'], ['Rule', 'Part B para 9(B)(ii)']],
 'Is it valid?', 'No. A utility bill must be not more than 2 months old', ['Yes, any age', 'Yes, up to 6 months', 'Yes, up to 12 months'], ['Age matters.', 'Six months is too long.', 'A year is too long.'],
 'Utility bills such as telephone, electricity or gas bills are admissible as proof of address if not more than 2 months old.', '9',
 M('Utility bills like Telephone Bill, Electricity bill or Gas bill - Not more than 2 months old.'))
B('KYC/BKS/361', 1, 'Bank statement as address proof', [['FPI', 'Offers a bank statement'], ['Age', 'Two months old'], ['Question', 'Is it valid?'], ['Rule', 'Part B para 9(B)(iii)']],
 'Is it valid?', 'Yes. A bank statement, passbook or letter is accepted if not more than 3 months old', ['No, never', 'Only if 1 month old', 'Only if notarised'], ['Bank statements are accepted.', 'The limit is three months.', 'Notarisation is not required.'],
 'A bank account statement, passbook or letter is admissible as proof of address if not more than 3 months old.', '9',
 M('Bank Account Statement/Passbook/letter -- Not more than 3 months old.'))
B('KYC/MUL/362', 2, 'Multilateral organisation proof of residency', [['Entity', 'Multilateral organisation'], ['Question', 'What may show residency?'], ['Rule', 'Part B para 9(B)(v)'], ['Date', 'Today']],
 'What may the intermediary rely on?', 'Its constitutive documents', ['Only a utility bill', 'A personal passport', 'Only a bank letter'], ['Constitutive documents suffice.', 'A passport is for individuals.', 'A bank letter is not required.'],
 'The intermediary may rely on constitutive documents to establish proof of residency for multilateral organisations.', '9',
 M('Intermediary may rely on constitutive documents to establish Proof of residency for multilateral organisations.'))
B('KYC/POA/363', 2, 'When address proof is needed', [['FPI', 'Identity proof already shows a valid address'], ['Question', 'Is separate address proof needed?'], ['Rule', 'Part B para 9'], ['Date', 'Today']],
 'Is it needed?', 'No. Address proof is needed only if the identity proof has no address or the address is invalid or not in force', ['Yes always', 'Yes for Category II', 'Yes at continuance'], ['It is conditional.', 'Category is not the test.', 'Not at continuance either.'],
 'Proof of address is to be submitted only if the submitted proof of identity does not have an address or the address is invalid or not in force.', '9',
 M('Proof of address to be submitted only if the submitted POI does not have an address or address as per POI is invalid or not in force.'))
C('INV/GRP/370', 2, 'Group holdings and two custodians', [['FPIs', 'Two group FPIs, different custodians'], ['Question', 'Who consolidates the holdings?'], ['Limit', 'Below 10%'], ['Rule', 'Part C para 1(ii)']],
 'Who consolidates them?', 'The custodians report to both depositories, which club the holdings', ['Nobody', 'The FPIs themselves', 'SEBI by quarterly audit'], ['Depositories club group holdings.', 'The FPIs do not do it.', 'SEBI does not do it manually.'],
 'Custodians report holdings of group FPIs to both depositories, which club the investments and ensure combined holdings stay below 10% of the paid-up equity of a listed or to-be-listed company on a fully diluted basis.', '1(ii)',
 M('Where different FPIs belonging to the same investor group are serviced by different custodians, the custodians shall report the holdings of such FPIs to both the depositories.'))
C('INV/GRP/371', 2, 'How often groups are checked', [['Body', 'Depositories'], ['Data', 'Demat holdings'], ['Question', 'How often is the group limit monitored?'], ['Rule', 'Part C para 1(iii)']],
 'How often?', 'Daily, on an end-of-day basis', ['Weekly', 'Monthly', 'Quarterly'], ['Daily, not weekly.', 'Daily, not monthly.', 'Daily, not quarterly.'],
 'Depositories monitor aggregate investment limits of FPI groups daily on an end-of-day basis from demat holdings data.', '1(iii)',
 M('The depositories shall monitor the aggregate investment limits of FPI group based on demat holdings data, daily on an end of day basis.'))
C('INV/GRP/372', 3, 'Reporting a breach to SEBI', [['Depository', 'Spots a group breach of the investment limit'], ['Question', 'By when to SEBI?'], ['Report', 'FPIs responsible'], ['Rule', 'Part C para 1(vi)']],
 'By when?', 'As soon as possible but not later than two working days', ['Within 30 days', 'Within seven working days', 'Quarterly'], ['Two working days is the limit.', 'Seven days is too long.', 'Not quarterly.'],
 'Depositories report details of FPIs responsible for a breach of the investment limit to SEBI as soon as possible but not later than two working days.', '1(vi)',
 M('The depositories shall as soon as possible but not later than two working days report the details of those FPIs who are responsible for breach of investment limit to SEBI.'))
C('INV/GRP/373', 1, 'Asking before buying', [['FPI', 'Group member planning a purchase'], ['Question', 'May it ask the depository for group holdings?'], ['Rule', 'Part C para 1(vii)'], ['Date', 'Today']],
 'May it ask?', 'Yes, to get the aggregate percentage holding of its group entities in the scrip before investing', ['No, data is confidential', 'Only SEBI can ask', 'Only after a breach'], ['The facility exists.', 'SEBI is not the only asker.', 'It is available before investing.'],
 'FPIs in an investor group may approach the depositories for the aggregate percentage holdings of group entities in a scrip before making an investment decision.', '1(vii)',
 M('FPIs forming part of an investor group may approach the depositories to get information regarding the aggregate percentage holdings of their group entities in any particular scrip before making investment decision.'))
C('INV/GRP/374', 3, 'World Bank group and clubbing', [['Investors', 'IBRD, IDA, MIGA and IFC'], ['Question', 'Are they clubbed for the 10% limit?'], ['Source', 'Government letter 6 Jan 2016'], ['Rule', 'Part C para 1(viii)']],
 'Are they clubbed?', 'No. They are exempt from clubbing for the below-10% limit', ['Yes always', 'Only IBRD', 'Only above 5%'], ['They are exempt.', 'All four are exempt.', 'No 5% rule.'],
 'The Government exempted World Bank Group entities (IBRD, IDA, MIGA, IFC) from clubbing for the purpose of the below-10% limit for FPI investment in a single company.', '1(viii)',
 M('has exempted World Bank Group viz. IBRD, IDA, MIGA and IFC from clubbing of the investment limits'))
C('INV/GRP/375', 3, 'Federal governments and clubbing', [['Investors', 'Two provinces of a federal country'], ['BO', 'Different BOs under PMLA Rules'], ['Question', 'Are they clubbed?'], ['Rule', 'Part C para 1(ix)']],
 'Are they clubbed?', 'No, if the entities have different BOs identified under the PMLA Rules', ['Yes always', 'Only if both are Category I', 'Only above 5%'], ['Different BOs prevent clubbing.', 'Category is not the test.', 'No 5% rule.'],
 'Investments by foreign governments or related entities from provinces or states of countries with federal structure are not clubbed if they have different BOs under the PMLA Rules.', '1(ix)',
 M('of countries with federal structure shall not be clubbed if the said foreign entities have different BO identified in accordance with PMLA Rules.'))
C('INV/GRP/376', 3, 'Government agency in a group', [['Investors', 'Foreign government and its agency'], ['Group', 'They form part of an investor group'], ['Question', 'Are the investments clubbed?'], ['Rule', 'Part C para 1(x)']],
 'Are they clubbed?', 'Yes, for the 10% limit, unless exempted by treaty, agreement or Central Government order', ['No, never', 'No, if the agency is small', 'Yes, with no exceptions'], ['They are clubbed if in a group.', 'Size is not the test.', 'Exemptions exist.'],
 'Investment by foreign Government agencies is clubbed with that of the foreign Government or related entities for the 10% limit if they form part of an investor group; certain agencies may be exempt by treaty, agreement or an order of the Central Government.', '1(x)',
 M('The investment by foreign Government agencies shall be clubbed with the investment by the foreign Government/ its related entities', 'form part of an investor group.'))
C('INV/DSC/377', 3, 'Full look-through disclosure', [['FPI', 'Meets a disclosure criterion'], ['Question', 'How deep must it disclose?'], ['Threshold', 'None'], ['Rule', 'Part C para 1(xiii)']],
 'How deep?', 'Up to the level of all natural persons on a full look-through basis, without any threshold', ['Only owners above 25%', 'Only owners above 10%', 'Only the top three owners'], ['No 25% threshold.', 'No 10% threshold.', 'All owners are covered.'],
 'FPIs meeting the criteria give granular details of all entities holding ownership, economic interest or control, on a full look-through basis up to the level of all natural persons, without any threshold.', '1(xiii)',
 M('Granular details of all entities holding any ownership, economic interest, or exercising control in the FPI, on a full look through basis, up to the level of all natural persons, without any threshold', 'any of the criteria mentioned below'))
C('INV/DSC/378', 3, 'Concentration trigger', [['FPI', '55% of its Indian equity AUM in one corporate group'], ['Question', 'Must it disclose its owners?'], ['Rule', 'Part C para 1(xiii)(a)'], ['Date', 'Today']],
 'Must it disclose?', 'Yes. More than 50% of Indian equity AUM in a single Indian corporate group is a trigger', ['No, the trigger is 75%', 'No, it applies only to ODIs', 'No, only the size test matters'], ['The trigger is above 50%.', 'It applies to FPIs too.', 'Either test triggers.'],
 'FPIs holding more than 50% of their Indian equity AUM in a single Indian corporate group must make the additional look-through disclosure unless exempt.', '1(xiii)',
 M('a. FPIs holding more than 50% of their Indian equity Assets Under Management (AUM) in a single Indian corporate group;'))
C('INV/DSC/379', 3, 'Size trigger today', [['FPI', 'Equity AUM in India of INR 40,000 crore with its group'], ['Date', 'After 9 Apr 2025'], ['Question', 'Does the size test trigger?'], ['Source', 'Circular of 9 Apr 2025']],
 'Does the size test trigger?', 'No. The threshold was raised from INR 25,000 crore to INR 50,000 crore', ['Yes, above INR 25,000 crore', 'Yes, above INR 10,000 crore', 'Yes, at any amount'], ['The old threshold was INR 25,000 crore.', 'There is no INR 10,000 crore test.', 'Triggers need a threshold.'],
 'The 9 Apr 2025 circular raised the size criterion for additional disclosure by FPIs from INR 25,000 crore to INR 50,000 crore with immediate effect.', '1(xiii)(b), as amended 9 Apr 2025',
 M('hold more than INR 25,000 crore of equity AUM in the Indian markets.'),
 'SEBI circular 9 Apr 2025, SEBI/HO/AFD/AFD-POD-3/P/CIR/2025/52', ext('CIRC', 'it has been decided to increase the threshold under size criteria from INR 25,000 crore to INR 50,000 crore.'))
C('INV/DSC/380', 2, 'Defining the interests', [['Term', 'Economic interest'], ['Question', 'What is it?'], ['Rule', 'Part C para 1 Note'], ['Date', 'Today']],
 'What is economic interest?', 'Returns from the investments made by the FPI', ['Ownership of shares', 'Voting control', 'A bank guarantee'], ['That is ownership interest.', 'That is control.', 'Not an economic interest.'],
 'Economic interest means returns from the investments made by the FPI; ownership interest means ownership of shares or capital or entitlement to derive profits.', '1 Note',
 M('Note: I. Economic interest means returns from the investments made by the FPI.', 'activity of the entity.'))
C('INV/EXM/381', 2, 'Government investors and disclosure', [['FPI', 'Government related investor under Reg 5(a)(i)'], ['Question', 'Must it make the additional disclosures?'], ['Rule', 'Part C para 1(xiv)(a)'], ['Date', 'Today']],
 'Must it?', 'No. They are exempt from the additional disclosures', ['Yes', 'Yes above INR 10,000 crore', 'Yes after 90 days'], ['They are exempt.', 'No size test removes the exemption.', 'No 90-day rule for them.'],
 'Government and Government related investors registered as FPIs under Regulation 5(a)(i) need not make the additional disclosures.', '1(xiv)',
 M('a. Government and Government related investors registered as FPIs under Regulation 5 (a) (i) of the FPI Regulations.'))
C('INV/EXM/382', 3, 'Public retail funds and disclosure', [['FPI', 'Open-ended mutual fund'], ['Validation', 'DDP validates independently'], ['Question', 'Must it make additional disclosures?'], ['Rule', 'Part C para 1(xiv)(b)']],
 'Must it?', 'No, subject to independent validation by the DDP or custodian', ['Yes', 'Yes unless listed', 'No validation is needed'], ['PRFs are exempt.', 'Listing is not the test.', 'Validation is required.'],
 'Public Retail Funds as defined under Regulation 22(4) are exempt from the additional disclosures, subject to independent validation by DDPs or custodians.', '1(xiv)',
 M('b. Public Retail Funds (‘PRFs’) as defined under Regulation 22(4) of the FPI Regulations, subject to independent validation of the same by DDPs/ Custodians.'))
C('INV/EXM/383', 3, 'New FPI grace period', [['FPI', 'Registered last month'], ['First equity trade', 'Settled 40 days ago'], ['Question', 'Must it disclose?'], ['Rule', 'Part C para 1(xiv)(f)']],
 'Must it disclose yet?', 'No. Newly registered FPIs are exempt for the first 90 calendar days from settlement of the first equity trade', ['Yes', 'Exempt for 30 days', 'Exempt for 365 days'], ['The first 90 days are exempt.', 'It is 90, not 30.', 'It is 90, not 365.'],
 'Newly registered FPIs are exempt from the additional disclosures for the first 90 calendar days from the settlement of their first equity trade in India.', '1(xiv)',
 M('f. Newly registered FPIs, for the first 90 calendar days from the date of settlement of first trade by the FPIs in equity segment in India.'))
C('INV/EXM/384', 3, 'Locked-in holdings', [['FPI', 'Anchor investor in an IPO'], ['Holding', 'Locked in; over the limit'], ['Question', 'Is it exempt while locked in?'], ['Rule', 'Part C para 1(xiv)(e)']],
 'Is it exempt?', 'Yes, until the restriction ends', ['No', 'Only for 30 days', 'Only with SEBI approval'], ['It is exempt during the restriction.', 'Not time-limited to 30 days.', 'No approval needed.'],
 'FPIs unable to liquidate excess investments due to statutory restrictions (such as lock-ins of anchor investors, moratoriums or freezes) are exempt until the restrictions end.', '1(xiv)',
 M('e. FPIs that are unable to liquidate their excess investments due to statutory restrictions', 'till the time such restrictions exist.'))
C('INV/EXM/385', 3, 'Winding down', [['FPI', 'Told its DDP it will surrender'], ['Time', '180 days'], ['Question', 'What if holdings are not nil?'], ['Rule', 'Part C para 1(xiv)(g)']],
 'What happens if holdings are not nil?', 'The account is blocked for purchase and sale and regulatory action may follow', ['Nothing', 'Only purchase is blocked', 'It gets 90 more days'], ['Consequences apply.', 'Both purchases and sales are blocked.', 'No extra time is given.'],
 'Such FPIs must bring holdings to nil within 180 calendar days from their intimation for surrender, failing which the account is blocked for purchase as well as sale and the FPI is liable for regulatory action.', '1(xiv)',
 M('Such FPIs shall be required to bring down their holdings to ‘NIL’ within 180 calendar days from the date of their intimation for surrender', 'as stipulated by the Board.'))
C('INV/EXM/386', 3, 'Funds with limited India exposure', [['FPI', 'Pooled vehicle, regulated at home'], ['Indian equity AUM', '30% of global AUM at scheme level'], ['Question', 'Is it exempt from the size test?'], ['Rule', 'Part C para 1(xiv)(d)']],
 'Is it exempt?', 'Yes, if its equity AUM in India is below 50% of global AUM at scheme level, subject to independent validation', ['No', 'Only if below 10%', 'Only if listed'], ['It qualifies under limb (ii).', '10% is not the test.', 'Listing is not the test.'],
 'Regulated pooled vehicles are exempt from the size criterion if their equity AUM in Indian markets is below 50% of overall global AUM at scheme level, subject to independent validation.', '1(xiv)',
 M('their equity AUM in the Indian markets is below 50% of their overall global AUM at a scheme level'))
finish()
