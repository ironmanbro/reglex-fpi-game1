import sys; sys.path.insert(0, "revamp")
from batch import *
R = lambda a, b=None: ext('REGS', a, b)
def c(ref, ch, d, title, facts, q, ok, wrong, whyn, why, reg, q1):
    cite = 'FPI Regs 2019, ' + reg
    add(ref, ch, d, title, facts, q, ok, wrong, whyn, why, cite, cite, q1)
c('DDO/APR/650', 'III', 2, 'How long a DDP approval lasts', [['Body','A designated depository participant'],['Approval','Granted by SEBI'],['Question','How long is it valid?']],
 'How long?', 'Permanently, unless suspended, withdrawn or surrendered', ['5 years', '3 years renewable', '1 year'],
 ['No fixed term applies.', 'Not a term-based approval.', 'Not a term-based approval.'],
 'DDP approval is permanent unless suspended or withdrawn by SEBI or surrendered by the DDP.', 'Reg 16',
 R('the approval granted by the Board under these regulations shall be permanent unless suspended or withdrawn by the Board or surrendered'))
c('DDO/APR/651', 'III', 3, 'Suspension of a DDP', [['DDP','Contravenes circulars issued under the securities laws'],['Question','What must SEBI give it before suspending or withdrawing approval?']],
 'What must SEBI give?', 'A reasonable opportunity of being heard', ['Six months’ notice', 'A written exam', 'Nothing'],
 ['No notice period is stated.', 'No exam is required.', 'Hearing is mandatory.'],
 'SEBI may suspend or withdraw DDP approval by order after providing a reasonable opportunity of being heard.', 'Reg 17',
 R('by an order suspend or withdraw such approval after providing the designated depository participant a reasonable opportunity of being heard.'))
c('DDO/APR/652', 'III', 3, 'Surrender of DDP approval', [['DDP','Wants to surrender approval'],['Question','Can SEBI attach conditions when accepting?']],
 'Can SEBI attach conditions?', 'Yes, such conditions as it deems fit to protect investors, clients or the market', ['No, surrender is automatic', 'Only if the DDP agrees', 'Only after 1 year'],
 ['SEBI may impose conditions.', 'No consent is needed.', 'No waiting period is stated.'],
 'While accepting a surrender, SEBI may impose conditions it deems fit for protection of investors or clients or the market, which the DDP must comply with.', 'Reg 18(2)',
 R('the Board may impose such conditions as it deems fit for the protection of investors or the clients of the designated depository participant or the securities market'))
c('OBL/BNK/653', 'V', 2, 'Bank accounts before first buy', [['FPI','Registered; wants to buy shares'],['Question','What must it do first with a bank?']],
 'What must it do?', 'Appoint an RBI-authorised bank branch for a foreign currency account and a special non-resident rupee account', ['Open an NRE account', 'Use any bank abroad', 'Nothing'],
 ['The regulation names different accounts.', 'The branch must be RBI-authorised.', 'It must be done before investing.'],
 'An FPI appoints an RBI-authorised bank branch for opening a foreign currency denominated account and a special non-resident rupee account before making any investments.', 'Reg 26',
 R('A foreign portfolio investor shall appoint a branch of a bank authorised by the Reserve Bank of India for opening a foreign currency denominated account and special non-resident rupee account'))
c('OBL/CMP/654', 'V', 3, 'Reporting by the compliance officer', [['Compliance officer','Finds a non-compliance'],['Question','How must it be reported?']],
 'How?', 'Immediately and independently to SEBI and the DDP', ['At year end', 'To the board only', 'Only if material'],
 ['Reporting is not deferred.', 'It must go outside the FPI.', 'No materiality test.'],
 'The compliance officer immediately and independently reports any non-compliance to SEBI and the DDP.', 'Reg 27(2)',
 R('The compliance officer shall immediately and independently report any non-compliance observed by him to the Board and the designated depository participant.'))
c('OBL/CMP/655', 'V', 3, 'Individual FPI and compliance', [['FPI','An individual'],['Question','Who monitors compliance?']],
 'Who monitors?', 'The individual himself or herself', ['An appointed officer only', 'The custodian', 'The DDP'],
 ['Individuals are covered by the proviso.', 'The custodian does not monitor for the FPI.', 'The DDP does not monitor for the FPI.'],
 'For an individual FPI, the individual is responsible for monitoring compliance.', 'Reg 27(1) proviso',
 R('in case of a foreign portfolio investor who is an individual, such individual shall be responsible for monitoring the compliance'))
c('OBL/ADV/656', 'V', 3, 'Employee’s advice in the media', [['Employee','Advises on a stock on a public channel'],['Question','Whose interest must be disclosed besides its own?']],
 'Whose?', 'Dependent family members and the employer, including long or short positions', ['Friends', 'Clients only', 'Nobody else'],
 ['Friends are not named.', 'Clients are not named.', 'Others must be disclosed.'],
 'An employee disclosing interest in advice must also disclose interests of dependent family members and the employer, including long or short positions.', 'Reg 28(2)',
 R('he shall also disclose the interest of his dependent family members and his employer including their long or short position in the said security'))
c('OBL/REC/657', 'V', 2, 'Records to keep', [['FPI','Wants to know what to keep'],['Question','Which is on the list?']],
 'Which is listed?', 'Contract notes for purchases and sales', ['Social media posts', 'Employee diaries', 'Broker brochures'],
 ['Not listed.', 'Not listed.', 'Not listed.'],
 'FPIs keep accounts of remittances and gains, bank statements, contract notes, and communication with DDPs, brokers and depository participants.', 'Reg 29',
 R('(c) contract notes relating to purchase and sale of securities'))
c('OBL/ADV/658', 'V', 2, 'Media advice with no disclosure', [['FPI','Gives stock views on a public channel'],['Question','What must come with the advice?']],
 'What must come with it?', 'A disclosure of its interest, including any long or short position', ['A disclaimer on returns', 'A SEBI logo', 'Nothing'],
 ['Disclosure of interest is the rule.', 'Logo is not the test.', 'Disclosure is mandatory.'],
 'No FPI or employee may give investment advice in publicly accessible media unless its interest, including long or short position, is disclosed.', 'Reg 28(1)',
 R('unless a disclosure of its interest including long or short position in the said security has been made, while rendering such advice.'))
finish()
