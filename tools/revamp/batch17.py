import sys; sys.path.insert(0, "revamp")
from batch import *
R = lambda a, b=None: ext('REGS', a, b)
T = 'FPI Regs 2019, Third Schedule (Code of Conduct), para '
def c(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1):
    add(ref, 'V', d, title, facts, q, ok, wrong, whyn, why, T + para, T + para, q1)
c('OBL/COC/510', 2, 'Ombudsman award', [['FPI','Loses a case before the SEBI Ombudsman'],['Question','Must it comply with the award?']],
 'Must it comply?', 'Yes. Complying with the Ombudsman award and Board decisions is part of the Code of Conduct', ['No, awards are advisory', 'Only if it is Category II', 'Only if it appeals first'],
 ['The code makes awards binding on FPIs.', 'Category is irrelevant.', 'Appeal does not suspend the duty in the code.'],
 'Every FPI complies with the award of the Ombudsman and decisions of the Board under the Ombudsman Regulations, 2003.', '5',
 R('Every foreign portfolio investor shall also comply with award of the Ombudsman'))
c('OBL/COC/511', 2, 'False statement to the DDP', [['FPI','Leaves out a material fact in a document to the DDP'],['Question','Which Code of Conduct rule does this break?']],
 'Which rule?', 'The bar on untrue statements or suppressing a material fact in documents to the DDP or the Board', ['Confidentiality of trades', 'Segregation of client money', 'No insider trading'],
 ['Confidentiality concerns trade details.', 'Segregation concerns client assets.', 'Insider trading is about unpublished information.'],
 'An FPI shall not make any untrue statement or suppress any material fact in documents, reports or information furnished to the DDP and/or the Board.', '6',
 R('A foreign portfolio investor shall not make any untrue statement or suppress any material fact'))
c('OBL/COC/512', 2, 'Confidential trades', [['FPI','Manages money for clients'],['Question','What must it do about client trades?']],
 'What must it do?', 'Keep trades done for itself or its clients confidential', ['Publish them monthly', 'Share them with other clients', 'Tell its custodian only'],
 ['Confidentiality is required.', 'Sharing breaches the duty.', 'Confidentiality is not limited to the custodian.'],
 'An FPI ensures and maintains confidentiality in respect of trades done on its own behalf or on behalf of its clients.', '3',
 R('A foreign portfolio investor shall ensure and maintain confidentiality in respect of trades done on its own behalf or on behalf of its clients.'))
c('OBL/COC/513', 3, 'Fund management and other business', [['FPI group','Also runs an advisory business'],['Question','What relationship must the fund business keep with it?']],
 'What must it keep?', 'An arm’s length relationship', ['A joint account', 'Shared decision making', 'No separation'],
 ['Pooling is not allowed.', 'Decisions must remain independent.', 'Separation is required.'],
 'An FPI maintains arm’s length between its fund management/investment business and its other business.', '4(b)',
 R('Arm’s length relationship between its business of fund management/investment and its other business.'))
c('OBL/COC/514', 3, 'Corporate governance', [['FPI','Wants to know its governance duty'],['Question','What does the code require?']],
 'What does it require?', 'Good corporate policies and corporate governance policies', ['None', 'Only a board of three', 'Only an annual audit'],
 ['A duty exists.', 'No board size is stated.', 'Audit is not named.'],
 'An FPI ensures that good corporate policies and corporate governance policies are observed.', '7',
 R('A foreign portfolio investor shall ensure that good corporate policies and corporate governance policies are observed by it.'))
c('OBL/COC/515', 2, 'Manipulative trades', [['FPI','Sells to a friend to move the price'],['Question','Which conduct does the code bar?']],
 'Which is barred?', 'Fraudulent and manipulative transactions in securities listed on an Indian exchange', ['Any sale', 'Any trade with a friend', 'Only IPO trades'],
 ['Ordinary sales are allowed.', 'Friends can trade without manipulating.', 'It covers listed securities generally.'],
 'An FPI ensures that it does not engage in fraudulent and manipulative transactions in securities listed in any stock exchange in India.', '8',
 R('A foreign portfolio investor shall ensure that it does not engage in fraudulent and manipulative transactions in the securities listed in any stock exchange in India.'))
c('OBL/COC/516', 3, 'Passing price sensitive information', [['FPI','Tells a broker about an upcoming results'],['Question','Which Code of Conduct limb does this breach?']],
 'Which limb?', 'Being party to the passing of price sensitive information to any person or intermediary', ['False market creation', 'Price rigging only', 'Fiduciary duty only'],
 ['False market is a different limb.', 'Rigging is a different limb.', 'The code has a specific bar.'],
 'An FPI shall not be party to passing of price sensitive information to any person or intermediary in the securities market.', '10(c)',
 R('c) passing of price sensitive information to any person or intermediary in the securities market.'))
c('OBL/COC/517', 2, 'Independent judgment', [['FPI','Wants to know the service standard'],['Question','What does the code require at all times?']],
 'What does it require?', 'High standards of service, due diligence and independent professional judgment', ['Lowest cost', 'Highest returns', 'Majority vote of clients'],
 ['Cost is not the test.', 'Returns are not promised.', 'Judgment must be independent.'],
 'An FPI renders high standards of service, exercises due diligence and independent professional judgment at all times.', '2',
 R('A foreign portfolio investor shall, at all times, render high standards of service, exercise due diligence and independent professional judgment.'))
c('OBL/COC/518', 2, 'Knowledge of the rules', [['FPI','Operates in India'],['Question','What knowledge must it maintain?']],
 'What knowledge?', 'The Act, regulations and the circulars and guidelines applicable to its activities', ['Only the regulations', 'Only circulars', 'Nothing beyond its home law'],
 ['Circulars also bind it.', 'Regulations matter too.', 'Indian rules apply.'],
 'An FPI maintains an appropriate level of knowledge and competency and abides by the Act, regulations and applicable circulars and guidelines.', '5',
 R('A foreign portfolio investor shall maintain an appropriate level of knowledge and competency'))
finish()
