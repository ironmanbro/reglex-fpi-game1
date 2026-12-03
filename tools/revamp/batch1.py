import sys; sys.path.insert(0, "revamp")
from batch import *
R = lambda a, b=None: ext('REGS', a, b)
add('DDP/APP/310', 'III', 1, 'Where does a DDP application go first?',
 [['Applicant', 'A custodian bank that is a depository participant'], ['Plan', 'Apply to SEBI directly by email'], ['Fee', 'Application fee ready'], ['Question', 'Is that the right route?']],
 'Is the route right?', 'No. The application goes to SEBI through the depository the applicant has an agreement with',
 ['Yes. SEBI accepts applications directly', 'Yes, through the RBI as the exchange-control authority', 'No. It must go through the stock exchange'],
 ['Reg 10(2) routes the application through a depository.', 'RBI is not in the route.', 'The depository, not an exchange, forwards it.'],
 'The application is made to SEBI through a depository with which the applicant has an agreement to act as a participant, with the application fee in Part B of the Second Schedule.',
 'FPI Regs 2019, Reg 10(2)', RGN + ', Regulation 10(2)', R('(2) An application for approval to act as a designated depository participant shall be made to the Board through a depository', 'paid in the manner specified therein.'))
add('DDP/APP/311', 'III', 2, 'Depository sits on the application',
 [['Depository', 'Received a DDP application 45 days ago'], ['Status', 'Not yet forwarded to SEBI'], ['Recommendation', 'Prepared'], ['Question', 'Is the depository late?']],
 'Is it late?', 'Yes. It must forward within thirty days of receipt, with recommendations and a compliance certification',
 ['No. There is no deadline for depositories', 'No. The depository has 60 days', 'Yes, but only if SEBI sends a reminder'],
 ['Reg 10(3) sets thirty days.', 'The limit is thirty days, not sixty.', 'The deadline runs from receipt, with no reminder needed.'],
 'The depository forwards the application as early as possible, but not later than thirty days from receipt, with its recommendations and after certifying that the participant meets the eligibility criteria.',
 'FPI Regs 2019, Reg 10(3)', RGN + ', Regulation 10(3)', R('(3) The depository shall forward the application to the Board, as early as possible', 'eligibility criteria as provided for in these regulations.'))
add('DDP/APP/312', 'III', 2, 'Not a custodian',
 [['Applicant', 'Depository participant and Authorised Dealer Category-1 bank'], ['Custodian registration', 'None'], ['Foreign presence', 'Branches abroad'], ['Question', 'Does the standard test pass?']],
 'Does it meet Reg 11(1)?', 'No. It must also be a registered custodian',
 ['Yes. DP registration and an AD-1 licence are enough', 'Yes, because it has overseas branches', 'No. It must be a stock broker instead'],
 ['Reg 11(1)(b) also requires custodian registration.', 'Overseas presence is one condition among several.', 'A stockbroker registration is not required.'],
 'The applicant must be a registered depository participant and a registered custodian, among other conditions including AD-1 status and a multinational presence.',
 'FPI Regs 2019, Reg 11(1)(a)–(d)', RGN + ', Regulation 11(1)(a)–(d)', R('(a) the applicant is a registered depository participant under the Securities and Exchange Board of India (Depositories and Participants) Regulations, 1996;', 'agency relationships with overseas intermediaries regulated in their respective home jurisdictions;'))
add('DDP/APP/313', 'III', 3, 'Home-regulated entity applying as DDP',
 [['Applicant', 'Foreign bank regulated in its home jurisdiction'], ['SEBI registrations', 'Participant and custodian'], ['AD-1 bank', 'Tie-up in place'], ['Experience', 'Long custodial record']],
 'Can SEBI consider it?', 'Yes. Reg 11(2) lets SEBI consider such an entity if satisfied of its custodial experience and the public interest',
 ['No. Only Indian AD-1 banks can be DDPs', 'Yes, automatically, without any satisfaction test', 'No. A tie-up with an AD-1 bank is not acceptable'],
 ['Reg 11(2) is an exception to Reg 11(1).', 'SEBI must be satisfied; the route is not automatic.', 'The tie-up is exactly what the proviso requires.'],
 'SEBI may consider an entity regulated in India or in its home jurisdiction if satisfied it has sufficient experience in providing custodial services and approval is in the interest of securities-market development. The entity must be registered as participant and custodian and have an AD-1 bank tie-up.',
 'FPI Regs 2019, Reg 11(2)', RGN + ', Regulation 11(2)', R('(2) Notwithstanding anything contained in sub-regulation (1) of this regulation, the Board may consider an application from an entity', 'shall have a tie up with Authorised Dealer Category-1 bank.'))
add('DDP/APP/314', 'III', 2, 'SEBI asks for more information',
 [['Applicant', 'DDP applicant'], ['Request', 'SEBI asks for clarification and a personal appearance'], ['Applicant view', 'Appearance is optional'], ['Question', 'Is it?']],
 'Must the applicant appear?', 'Yes, if SEBI requires it',
 ['No. Written replies are always enough', 'Only if the depository agrees', 'Only after the application is rejected'],
 ['Reg 12(2) lets SEBI require a personal representation.', 'The depository has no say.', 'Appearance is part of the grant process, not only rejection.'],
 'SEBI may require the applicant or its depository to furnish further information, and the applicant or its representative must appear before SEBI if required.',
 'FPI Regs 2019, Reg 12(1)–(2)', RGN + ', Regulation 12', R('12. (1) The Board may require the applicant or the depository of which the applicant is a participant', 'in connection with the grant of approval.'))
add('DDP/REJ/315', 'III', 3, 'Challenging a rejected DDP application',
 [['Event', 'SEBI rejected the application on 3 March'], ['Reasons', 'Communicated in writing on 5 March'], ['Plan', 'Seek reconsideration on 3 April'], ['Question', 'Is the request in time?']],
 'Is the request in time?', 'Yes. The thirty days run from receipt of the written decision on 5 March, so 3 April is in time',
 ['No. It had to be filed within seven days', 'No. There is no reconsideration route', 'Yes, but only before an appeal to the SAT'],
 ['The window is thirty days.', 'Reg 15(3) gives a reconsideration right.', 'Reconsideration is separate from any appeal.'],
 'An aggrieved applicant may apply for reconsideration within thirty days of receiving the written decision. SEBI decides as soon as possible after hearing the applicant.',
 'FPI Regs 2019, Reg 15(2)–(4)', RGN + ', Regulation 15(3)', R('(3) The applicant, who is aggrieved by the decision of the Board under sub-regulation (1) may, within a period of thirty days', 'reconsideration of its decision.'))
add('DDP/VAL/316', 'III', 1, 'How long does DDP approval last?',
 [['DDP', 'Approved in 2020'], ['Question', 'Must it renew every three years?'], ['Conduct', 'Fully compliant'], ['Date', 'Now']],
 'How long is it valid?', 'It is permanent unless suspended, withdrawn or surrendered',
 ['Three years, renewable', 'Five years, renewable', 'One year, renewable on fee'],
 ['That is the FPI block, not the DDP approval.', 'There is no five-year renewal for DDPs.', 'DDP approval has no annual renewal.'],
 'DDP approval is permanent, subject to compliance, unless suspended, withdrawn or surrendered.',
 'FPI Regs 2019, Reg 16', RGN + ', Regulation 16', R('16. Subject to the compliance with the provisions of the Act, these regulations and the circulars issued thereunder', 'surrendered by the designated depository participant.'))
add('DDP/SUS/317', 'III', 2, 'Suspending a DDP',
 [['DDP', 'Repeatedly ignored SEBI circulars'], ['Proposed action', 'Withdrawal by SEBI order'], ['Hearing', 'Not offered'], ['Question', 'Can SEBI withdraw without a hearing?']],
 'Is that valid?', 'No. SEBI must give a reasonable opportunity of being heard before suspending or withdrawing',
 ['Yes. SEBI may suspend at will', 'Yes, because circulars are binding', 'No. Only the depository can suspend'],
 ['Reg 17 requires a hearing.', 'The hearing is required regardless of the breach.', 'The Board, not a depository, passes the order.'],
 'SEBI may suspend or withdraw approval by an order where a DDP breaches conditions, securities laws or circulars, after giving a reasonable opportunity of being heard.',
 'FPI Regs 2019, Reg 17', RGN + ', Regulation 17', R('17. Where any designated depository participant who has been granted approval under these regulations', 'reasonable opportunity of being heard.'))
add('DDP/SUR/318', 'III', 2, 'Giving up DDP approval with conditions',
 [['DDP', 'Wants to surrender its approval'], ['SEBI', 'Accepts the surrender'], ['Condition', 'Protect clients of the DDP'], ['Question', 'Can SEBI add conditions?']],
 'Can SEBI add conditions?', 'Yes. SEBI may impose conditions for investor and client protection and the DDP must comply',
 ['No. Surrender is unconditional', 'Only if a court orders it', 'Only conditions agreed by the depository'],
 ['Reg 18(2) allows conditions.', 'No court order is needed.', 'SEBI sets conditions as it deems fit.'],
 'While accepting a surrender SEBI may impose conditions it deems fit for protection of investors, the DDP clients or the market, and the DDP shall comply.',
 'FPI Regs 2019, Reg 18(2)', RGN + ', Regulation 18(2)', R('(2) While accepting the surrender under sub-regulation (1), the Board may impose such conditions as it deems fit', 'shall comply with such conditions.'))
finish()
