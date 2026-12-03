import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
P = MCN + ', Part A para '
def A(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1):
    add(ref, 'II', d, title, facts, q, ok, wrong, whyn, why, 'Master Circular (30 May 2024) Part A para ' + para, P + para, q1)
A('ONB/CAF/250', 1, 'Signing the application on screen', [['Applicant', 'Overseas fund'], ['Plan', 'Sign the CAF with a digital signature'], ['Standard', 'IT Act 2000'], ['Question', 'Is that accepted?']],
 'Is a digital signature fine?', 'Yes, if it complies with the Information Technology Act, 2000', ['No. Ink signatures only', 'Yes, any scanned signature image', 'No. A notary must sign too'],
 ['Digital signatures are permitted.', 'A mere image is not an IT Act signature.', 'No notary is required.'],
 'FPIs may use digital signatures to execute the CAF and other registration documents if they follow the Information Technology Act, 2000.', '1',
 M('FPIs may use digital signatures for the purpose of execution of CAF and other registration related documents', 'Information Technology Act, 2000.'))
A('ONB/CAF/251', 1, 'Checking the PAN', [['DDP', 'Processing a CAF-portal application'], ['PAN', 'Reflected in the CAF module'], ['Source', 'Automated feed from the Income Tax department'], ['Question', 'What may the DDP do?']],
 'What may the DDP do?', 'Verify the PAN from its availability on the depository CAF module', ['Ask for a notarised PAN card', 'Wait 30 days for SEBI confirmation', 'Accept it without any check'],
 ['The module feed is enough.', 'No SEBI confirmation step exists.', 'The DDP may verify; it is not skipped.'],
 'Where the PAN application is made through the CAF portal, the DDP or custodian may verify the PAN from the CAF module hosted on the depository website, where it comes by an automated feed from the Income Tax department.', '1',
 M('In cases where PAN application by the FPI applicant is made via the CAF portal', 'from the Income Tax department.'))
A('ONB/GRP/252', 2, 'Joining an existing group', [['Applicant', 'New fund in an existing investor group'], ['Group ID', 'Unique ID already issued'], ['Plan', 'Quote the ID in the CAF'], ['Question', 'Must it list every group member?']],
 'Must it list every constituent?', 'No. It may submit the unique group ID instead of full details of all constituents', ['Yes, always list all', 'Yes, but only Category I members', 'No, and it need not mention the group at all'],
 ['The ID replaces the full list.', 'Category is not the test.', 'The group must be identified by its ID.'],
 'An applicant in an existing FPI investor group may submit its unique group ID in the CAF instead of details of all constituents; to add more FPIs to the group it gives details of only those additional FPIs.', '1',
 M('FPI applicant belonging to an existing FPI investor group may submit its unique FPI investor group ID in the CAF', 'complete details of all group constituents.'))
A('ONB/CAF/253', 1, 'An incomplete form', [['DDP', 'Receives a CAF with missing fields'], ['Applicant', 'Overseas fund'], ['Question', 'What should the DDP do?'], ['Time', 'Reasonable']],
 'What is the right step?', 'Advise the applicant to clarify or furnish the missing information within a reasonable time', ['Reject immediately', 'Fill the gaps itself', 'Register provisionally'],
 ['Rejection is not the first step.', 'The DDP does not fill in applicant data.', 'Provisional registration is not mentioned.'],
 'Where the form is incomplete or unclear the DDP advises the applicant to clarify or furnish the information within a reasonable time.', '1',
 M('Where the application form is incomplete, or lacks clarity', 'within a reasonable time.'))
A('ONB/CPC/254', 2, 'Trading before the paper arrives', [['FPI', 'Registered on scanned documents'], ['Physical documents', 'Not yet verified'], ['Plan', 'Start trading'], ['Question', 'May it trade?']],
 'May it trade yet?', 'No. The custodian applies for the CP Code only after physical documents are received and verified, and must prevent activity until then', ['Yes, scans are enough', 'Yes, up to INR 1 crore', 'Yes, if the DDP approves'],
 ['Physical verification gates the CP Code.', 'No small-limit exception exists.', 'DDP approval cannot bypass it.'],
 'The custodian must have systems to prevent activity in the accounts until physical documents are verified. Only then does the custodian apply to the Clearing Corporation for a CP Code and enable trading.', '1',
 M('Only upon receipt and verification of the physical documents by the DDP/ Custodian', 'allotment of a CP Code to the FPI'))
A('ONB/CTY/255', 1, 'What the country code means', [['FPI', 'Registered address in Singapore'], ['Question', 'Which country code goes in the registration number?'], ['Rule', 'Country of registered or residence address'], ['Check', 'DDP due diligence']],
 'What does the code show?', 'The country of its registered or residence address', ['The country of its fund manager', 'The country of its custodian', 'The country of its largest investor'],
 ['The code follows the registered address.', 'The manager’s location does not set it.', 'The custodian’s location does not set it.'],
 'The country code in the FPI registration number is the country of its registered or residence address.', '1',
 M('The country code in the FPI registration number shall be the country of its registered/residence address.'))
A('ONB/FAT/256', 3, 'Primary place of business', [['Applicant', 'Fund incorporated in a FATF-listed country'], ['Business', 'Run from a non-member country'], ['Question', 'Is it “from a FATF member country”?'], ['Test', 'Primary place of business']],
 'Does it qualify as from a FATF member country?', 'No. It means primary place of business in a FATF member country and, if regulated, regulated there', ['Yes, incorporation is enough', 'Yes, if the fund manager lives there', 'Yes, if the custodian is there'],
 ['The test is primary place of business.', 'The manager’s residence is not the test.', 'The custodian’s location is irrelevant.'],
 'For the Regulations and Master Circular, “from a FATF member country” means the entity has its primary place of business there and, if regulated, is appropriately regulated in a FATF member country.', '1',
 M('Any reference in the Regulations and in this Master Circular, with regards to an entity', 'FATF member country.'))
A('ONB/NRI/257', 2, 'One NRI too many', [['Applicant', 'Fund with NRI investors'], ['Largest NRI', '28% of the corpus'], ['Aggregate NRI/OCI/RI', '40%'], ['Question', 'Which test fails?']],
 'What fails?', 'The single-contributor test: one NRI/OCI/RI must be below 25%', ['The aggregate test: it must be below 20%', 'Nothing fails', 'The aggregate test only'],
 ['The aggregate cap is 50%, so 40% passes.', 'A 28% holder fails the 25% rule.', 'The aggregate test is passed.'],
 'A single NRI, OCI or RI contribution must be below 25% of the corpus, and the aggregate of all NRIs, OCIs and RIs below 50%.', '1',
 M('a. the contribution of a single NRI or OCI or RI shall be below twenty-five percent of the total contribution in the corpus of the applicant;'))
A('ONB/NRI/258', 2, 'Resident Indians in a global fund', [['Applicant', 'Global fund with resident Indian individual investors'], ['Route', 'LRS'], ['Indian exposure', '60% of the fund'], ['Question', 'Does it meet the explanation?']],
 'Does it meet the condition?', 'No. Resident Indian contributions must be through LRS and in global funds whose Indian exposure is below 50%', ['Yes. LRS is enough', 'Yes, if Indian exposure is under 75%', 'No. Resident Indians can never contribute'],
 ['The 50% cap on Indian exposure also applies.', 'The cap is 50%, not 75%.', 'They can, under the explanation.'],
 'Resident Indian individuals contribute through the Liberalised Remittance Scheme and only in global funds whose Indian exposure is less than 50%.', '1',
 M('Explanation: The contribution of resident Indian individuals shall be made through the Liberalised Remittance Scheme (LRS)', 'less than 50%.'))
A('ONB/NRI/259', 3, 'NRIs in the driving seat', [['Applicant', 'Fund controlled by NRIs'], ['Manager', 'Indian-incorporated and registered with SEBI'], ['Question', 'Does the no-control rule bite?'], ['Rule', 'Part A 1(ii)(c)']],
 'Is control by NRIs a problem?', 'Not if the fund is controlled by a regulated investment manager owned or controlled by NRIs, with conditions such as registration with SEBI', ['Yes, never allowed', 'Yes, unless the NRIs are below 10%', 'No, no conditions apply'],
 ['The no-control rule has an exception.', '10% is not the test.', 'Conditions on the manager apply.'],
 'NRIs, OCIs and RIs must not be in control of the applicant, except for an offshore fund with a SEBI NOC or one controlled by an investment manager owned or controlled by NRI, OCI or RI that is regulated at home and registered as a non-investing FPI, or set up under Indian law and registered with SEBI.', '1',
 M('c. the NRIs, OCIs and RIs shall not be in control of the applicant.'))
A('ONB/NRI/260', 2, 'Non-investing FPIs', [['Applicant', 'Non-investing FPI'], ['Question', 'Do the NRI percentage limits apply?'], ['Other case', 'Invests only in Indian mutual fund units'], ['Rule', 'Part A 1(ii)(d)']],
 'Do the limits apply?', 'No. They do not apply to non-investing FPIs or to applicants investing only in units of Indian mutual fund schemes', ['Yes, always', 'Yes, but at double the cap', 'No, but only for Category I'],
 ['Clause (d) removes them.', 'No double cap exists.', 'Category is not the test.'],
 'The NRI/OCI/RI limits in clauses a to c do not apply to a non-investing FPI or an applicant investing only in units of Indian mutual fund schemes.', '1',
 M('d. The provisions mentioned at a to c above shall not apply to non-investing FPI'))
A('ONB/NRI/261', 2, 'Two years to fix it', [['FPI', 'Registered with an NRI stake above the limits'], ['Time', 'Two years since registration'], ['Status', 'Still non-compliant'], ['Question', 'What follows?']],
 'What follows?', 'No fresh purchases and liquidation of existing positions within 180 days', ['A fine only', 'Another year to comply', 'Registration is cancelled instantly'],
 ['The consequence is a purchase ban and liquidation.', 'Two years is the allowed period.', 'The route is liquidation within 180 days.'],
 'An applicant must comply within two years of registration. A non-compliant FPI is prohibited from fresh purchases and must liquidate its Indian positions within 180 days.', '1',
 M('An applicant not meeting above requirements shall comply within a period of two years from the date of registration.'))
A('ONB/NRI/262', 3, 'A temporary breach', [['FPI', 'Compliant NRI limits'], ['Event', 'A large redemption pushes one NRI above 25%'], ['Time', 'Day 70'], ['Question', 'How long to fix?']],
 'How long does it have?', 'Ninety days from the breach; after that no fresh purchases and liquidation within the next 180 days', ['Six months', 'Thirty days', 'No time; immediate liquidation'],
 ['The window is ninety days.', 'Thirty days is shorter.', 'Immediate liquidation is not required.'],
 'For a temporary breach the FPI must comply within ninety days; if still non-compliant it makes no fresh purchases and liquidates within the next 180 days.', '1',
 M('In case of temporary breach of above investment limits, the foreign portfolio investor shall comply with the eligibility conditions within ninety days of its breach.'))
A('ONB/REG/263', 2, 'The suspended regulator', [['Applicant', 'Fund present in several countries'], ['Event', 'One regulator suspended it'], ['Effect', 'It can still trade in all other countries'], ['Question', 'Is it ineligible?']],
 'Is it ineligible?', 'Not necessarily. Such an applicant can be considered eligible if the suspension does not affect its ability to trade elsewhere', ['Yes, any suspension disqualifies', 'Yes, unless SEBI waives', 'No, because suspension never matters'],
 ['Only cancellation is a bar.', 'No waiver is needed.', 'It still must meet the other tests.'],
 'Past regulatory action does not render an applicant ineligible unless it led to cancellation. A suspension by one regulator is tolerated if it does not affect the entity’s or affiliates’ ability to trade anywhere else.', '1',
 M('Further, if an FPI applicant, which is present in multiple jurisdictions, is suspended by one of its foreign regulator', 'applicable eligibility requirements.'))
A('ONB/NAM/264', 1, 'Adding the manager’s name', [['FPI', 'Umbrella fund'], ['Plan', 'Add investment manager name as a suffix'], ['Question', 'Allowed?'], ['Rule', 'Part A 1(viii)']],
 'May it do that?', 'Yes. It may add the name of its investment manager, umbrella fund or trustee as a suffix', ['No, names are fixed', 'Only with SEBI approval', 'Only as a prefix'],
 ['The Master Circular allows a suffix.', 'DDP processing is enough.', 'A suffix, not a prefix.'],
 'The applicant may add the name of its investment manager, umbrella fund or trustee as a suffix to its name.', '1',
 M('The applicant may also add the name of its investment manager/ umbrella fund/trustee, etc. as a suffix to its name.'))
A('ONB/LEI/265', 2, 'The expired LEI', [['FPI', 'Non-individual FPI'], ['LEI', 'Expired last month'], ['Plan', 'Buy more shares'], ['Question', 'What happens?']],
 'What happens?', 'Its account is blocked for further purchases until the LEI is renewed', ['Nothing', 'Registration is cancelled', 'Only sales are blocked'],
 ['A lapsed LEI is a block trigger.', 'It is a purchase block, not cancellation.', 'Sales are not blocked.'],
 'FPIs must keep their LEI active; accounts whose LEI has expired or lapsed are blocked for further purchases until it is renewed.', '1',
 M('d) FPIs are required to ensure that their LEI is active at all times.', 'renewed by such FPIs.'))
A('ONB/LEI/266', 1, 'LEI for new registrations', [['Applicant', 'Non-individual FPI applicant'], ['LEI', 'Not available yet'], ['Question', 'Can the DDP register it?'], ['Rule', 'Part A 1(ix)']],
 'Can it be registered?', 'No. Fresh registrations are carried out only on receipt of the LEI details', ['Yes, LEI can follow', 'Yes, within 90 days', 'Only for Category II'],
 ['LEI is a precondition.', 'There is no 90-day follow-up for new FPIs.', 'It applies to all non-individual FPIs.'],
 'All non-individual FPIs provide LEI details in the CAF, and fresh registration is carried out upon receipt of the LEI.', '1',
 M('a) All non-individual FPIs shall provide their LEI details in the Common Application Form (“CAF”), used for registration, KYC and account opening of FPIs.'))
A('ONB/BNK/267', 2, 'A bank with a branch in India', [['Applicant', 'Foreign bank'], ['India presence', 'Has a branch in India'], ['DDP step', 'Application forwarded to SEBI'], ['Question', 'Why?']],
 'What happens?', 'The DDP forwards the application to SEBI, which asks RBI for comments', ['The DDP decides alone', 'The depository decides', 'RBI decides alone'],
 ['A bank with an Indian branch triggers referral.', 'The depository is not involved.', 'SEBI decides after RBI comments.'],
 'If the applicant or its group entity is a bank or subsidiary with a branch or representative office in India, or a central bank or subsidiary, the DDP forwards the application to SEBI, which seeks RBI comments.', '2',
 M('In case an applicant/ its group entity is (i) bank or its subsidiary and has a bank branch/representative office in India', 'shall forward the application form to SEBI.'))
A('ONB/BNK/268', 3, 'Renewal for a bank with an Indian branch', [['FPI', 'Bank FPI with a branch in India'], ['Event', 'Continuance of registration'], ['Question', 'Does SEBI/RBI referral apply?'], ['Rule', 'Part A 2(i)']],
 'Is referral needed again?', 'No. No reference to SEBI or RBI is required for continuance', ['Yes, every block', 'Yes, every second block', 'Only if its category changes'],
 ['Continuance is excluded.', 'No second-block rule exists.', 'The exclusion is general.'],
 'No such reference to SEBI or RBI is required for continuance of registration.', '2',
 M('No such reference to SEBI/ RBI shall be required for continuance of registration.'))
A('ONB/INS/269', 2, 'Insurer regulated for another business', [['Applicant', 'Insurance company'], ['Regulation', 'Regulated in its home country, but in a different capacity'], ['Question', 'Appropriately regulated?'], ['Rule', 'Part A 2(ii)']],
 'Is it appropriately regulated?', 'Only if regulated in the same capacity in which it proposes to invest in India', ['Yes, any regulation is enough', 'Yes, if it holds a bank licence', 'No, insurers never qualify'],
 ['Capacity must match.', 'A bank licence is not the test.', 'Insurers qualify when the capacity matches.'],
 'Insurance and reinsurance entities are appropriately regulated if regulated or supervised by the relevant regulator in the same capacity in which they invest in India.', '2',
 M('Insurance and reinsurance entities shall be deemed to be appropriately regulated for the purpose of the Regulations', 'relevant regulator'))
A('ONB/PEN/270', 1, 'What counts as a pension fund', [['Applicant', 'Superannuation scheme'], ['Benefit', 'Retirement benefits to employees'], ['Question', 'Is it a pension fund?'], ['Rule', 'Part A 2(iii)']],
 'Is it a pension fund?', 'Yes. Pension funds include superannuation or similar schemes providing retirement benefits to employees or contributors', ['No, pension funds are only government plans', 'No, only mutual funds', 'Only if listed'],
 ['Superannuation schemes are included.', 'Private schemes are included.', 'Listing is irrelevant.'],
 'Pension funds include superannuation or similar schemes that provide retirement benefits to employees or contributors.', '2',
 M('Pension funds shall include superannuation or similar schemes that provides retirement benefits to employees/ contributors.'))
A('ONB/CLI/271', 3, 'An asset manager’s client roster', [['Manager', 'Regulated asset manager, Category II FPI on behalf of clients'], ['Clients', 'A listed company and a family office'], ['Question', 'Is the roster allowed?'], ['Rule', 'Part A 2(iv)']],
 'Is the roster allowed?', 'No. Clients of such an FPI can only be individuals and family offices', ['Yes, any clients', 'Yes, if each client is regulated', 'Yes, if clients are under 10'],
 ['The client types are restricted.', 'Regulation of the client is not the test.', 'No client-count test.'],
 'Where appropriately regulated entities invest on behalf of clients as Category II FPIs, clients can only be individuals and family offices, must themselves be eligible for FPI registration and must not deal on behalf of third parties.', '2',
 M('i. Clients of FPI can only be individuals and family offices.'))
finish()
