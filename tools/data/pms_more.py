"""More portfolio management cases (chapter PMS), December 2026, from the SEBI (Portfolio Managers) Regulations 2026, in force from 1 April 2027.
Card format: see cards.py. Quotes are verbatim from the gazetted English text; tools/check_quotes.py pms_more DIR compares them.
SEBI has still to specify many limits by circular: no case here relies on one."""
import os, runpy
T = """
@PMS/DEF/101 | 1 | 0 | Who decides?
F Contract = The manager picks every share without asking ; Client = Only gets reports ; Question = What kind of service is this?
Q What is this service called?
+ Discretionary
- Non-discretionary :: There the manager follows the client's directions.
- Advisory only :: There the manager only advises. The client acts.
- Custody :: Custody is safekeeping, not picking shares.
W A discretionary portfolio manager may use full discretion over what to buy and sell for the client.
S Regulation 2(1)(j) :: exercises or may exercise, complete discretion as to the investment of funds and management of the portfolio of securities of the client
@PMS/DEF/102 | 1 | 0 | Nothing moves without a yes
F Contract = The manager acts only on the client's directions ; Manager = Places and tracks the trades ; Client = Approves each one
Q What is this service called?
+ Non-discretionary
- Discretionary :: There the manager decides alone.
- Independent fund management :: That is a manager who works alongside a registered firm.
- Co-investment :: That is investing beside an AIF.
W A non-discretionary manager runs the portfolio as the client directs.
S Regulation 2(1)(w) :: manages the funds and portfolio of securities of the client in accordance with the direction of the client
@PMS/DEF/103 | 2 | 1 | A ten-crore label
F Client = Accredited investor ; Agreement = Minimum investment of ₹8 crore ; Manager calls the client = "Large value accredited investor"
Q Is the label right?
+ No. It needs ₹10 crore
- Yes. Accredited is enough :: The amount matters too.
- No. It needs ₹25 crore :: ₹25 crore is for AIF large value funds.
- Yes. ₹5 crore is enough :: The line is ₹10 crore.
W A large value accredited investor has an agreement for at least ₹10 crore.
S Regulation 2(1)(s) :: for a minimum investment amount of ten crore rupees
@PMS/DEF/104 | 2 | 1 | Twenty-two per cent
F Company = Makes software ; Shares = The manager's director holds 22 per cent ; Manager = "It's nothing to do with us"
Q Is the company an associate of the manager?
+ Yes. It is above 20 per cent
- No. It must be above 50 per cent :: More than 20 per cent is enough.
- No. Directors' holdings don't count :: The definition is about them.
- Yes, at any holding at all :: It must be more than 20 per cent.
W A company is an associate if the manager's directors or partners hold more than 20 per cent of it. The rule works the other way round too.
S Regulation 2(1)(d)(i) :: a body corporate in which a director or partner of the portfolio manager holds, either individually or collectively, more than twenty percent
@PMS/DEF/105 | 2 | 0 | Metal instead of money
F Client's commodity contract = Settled by delivery of metal ; Manager = "We can only deal in securities" ; Custodian = Ready to store it
Q Can the manager deal with the metal?
+ Yes, as it came from settlement
- No. Only securities are allowed :: Goods from settled contracts are allowed.
- Yes, and it can buy more metal :: Only goods from physical settlement are covered.
- No. It must go to the exchange :: The client is entitled to it.
W A portfolio manager may deal in goods received when a commodity derivative is physically settled.
S Regulation 2(1)(y), proviso :: may deal in goods received in delivery against physical settlement of commodity derivatives
@PMS/DEF/106 | 2 | 0 | The buck stops here
F Role = Answers for investment decisions and all operations ; Works for = The portfolio manager ; Question = Which role?
Q What is this person called?
+ The principal officer
- The compliance officer :: That person watches the rules and handles complaints.
- The custodian :: The custodian is a separate firm.
- The independent auditor :: The auditor comes from outside.
W The principal officer is the employee responsible for investment decisions and all other operations.
S Regulation 2(1)(aa) :: the decisions made by the portfolio manager for the management or administration of portfolio of securities or the funds of the client
@PMS/DEF/107 | 3 | 1 | Net worth, minus the loan
F Applicant = Capital and free reserves of ₹6 crore ; Loan given = ₹2 crore to a sister company ; Accountant = Reports ₹6 crore
Q What is the net worth under these rules?
+ ₹4 crore
- ₹6 crore :: Loans and advances the manager gave must be taken off.
- ₹8 crore :: The loan is taken off, not added.
- ₹5 crore :: The whole ₹2 crore comes off.
W Net worth is worked out after taking off loans and advances given, including to related parties and associates.
S Regulation 2(1)(u) :: any loans and advances given by Portfolio Manager including to their related parties or associates
@PMS/REG/108 | 1 | 0 | One person, big plans
F Applicant = An individual with twenty years' experience ; Wants = A portfolio manager's licence ; Net worth = ₹9 crore
Q Can this person be registered?
+ No. It must be a body corporate
- Yes. The experience is enough :: Only a body corporate can apply.
- Yes. The net worth is enough :: Net worth is a separate test.
- Yes, with a custodian in place :: That doesn't change who can apply.
W Only a body corporate, such as a company, can be registered as a portfolio manager.
S Regulation 4(a)(i) :: Applicant shall be a body corporate.
@PMS/REG/109 | 2 | 1 | The incomplete form
F Application = Two documents missing ; SEBI = Points this out ; Applicant asks = "How long do I have?"
Q What is the least time SEBI must give?
+ Thirty calendar days
- Seven calendar days :: The rule says no less than thirty.
- Fifteen calendar days :: The rule says no less than thirty.
- None. It can be rejected at once :: The applicant must get a chance to fix it.
W Before rejecting an incomplete application SEBI must give at least thirty calendar days to put it right.
S Regulation 3(4) :: which shall not be less than thirty calendar days.
@PMS/REG/110 | 2 | 1 | Approved. Now pay
F SEBI's intimation = Received on 1 June ; Registration fee paid = Not yet ; Today = 10 July
Q Is the applicant late?
+ Yes. It had thirty days
- No. It has sixty calendar days :: The limit is thirty.
- No. It has three months :: Three months is about renewal fees.
- Yes. It had seven calendar days :: The limit is thirty.
W The registration fee is due within thirty calendar days of SEBI's intimation.
S Regulation 3(6) :: within thirty calendar days of receiving intimation from the Board.
@PMS/REG/111 | 1 | - | How long does it last?
F Manager = Newly registered ; Certificate = No end date printed ; Assistant = "Do we reapply each year?"
Q How long is the registration valid?
+ Until SEBI ends it
- One year :: There is no yearly renewal.
- Three years, then reapply :: Fees are paid every three years. There is no fresh application.
- Five years, then reapply :: There is no fixed term.
W Registration stays valid unless SEBI suspends or cancels it. Fees are due every three years to keep it alive.
S Regulation 3(8) :: shall be valid unless it is suspended or cancelled by the Board.
@PMS/REG/112 | 2 | 1 | The fee cycle
F Manager = Registered three years ago ; Renewal fee = Forgotten ; Block paid for = Ends next week
Q How often is the renewal fee due?
+ Every three years
- Every year :: It is paid for a block of three years.
- Every five years :: Five years is the FVCI cycle.
- Once, at registration :: It must be paid again for each block.
W Renewal fees are paid for each block of three years, in the three months before the block ends.
S Regulation 7(1) :: within three months prior to expiry of the block of three years for which fees has been paid.
@PMS/REG/113 | 2 | 1 | Suspended for non-payment
F Manager = Didn't pay the renewal fee ; SEBI = Suspended its certificate ; Manager = Wants to keep trading for clients
Q Can it keep managing portfolios?
+ No. It must stop at once
- Yes, for existing clients :: It must stop the activity altogether.
- Yes, for thirty days :: No such period is given.
- Yes, if clients agree :: Clients can't waive a suspension.
W While suspended, the manager must immediately stop acting as a portfolio manager.
S Regulation 7(2) :: shall immediately cease to carry on the activity as a portfolio manager for the entire duration of suspension.
@PMS/REG/114 | 2 | 1 | A licence on the shelf
F Manager = Registered in May 2027 ; Clients = None ; Plan = Start in 2031
Q Is the plan fine?
+ No. It has three years to start
- Yes. There is no deadline :: There is one: three years.
- No. It has only one year to start :: The limit is three years.
- Yes, if it pays its fees :: Fees don't replace starting business.
W A portfolio manager must begin business within three years of registration.
S Regulation 6(7) :: shall commence its business activities within three years from the date of registration
@PMS/REG/115 | 2 | 1 | Under new ownership
F Manager = About to be bought by a bank ; Shares change hands = Next Friday ; SEBI = Not told
Q What is missing?
+ SEBI's prior approval
- RBI's prior approval :: The PMS rules ask for SEBI's.
- A vote by the clients :: The rules don't ask for a vote.
- Nothing, if the brand stays :: Control is changing, whatever the name.
W A change in control of a portfolio manager needs SEBI's approval beforehand.
S Regulation 6(5) :: shall obtain prior approval of the Board in case of change in control
@PMS/REG/116 | 2 | 1 | Refused, but not finished
F Applicant = Refused registration ; Letter received = 5 August ; Today = 20 August
Q Can the applicant ask SEBI to think again?
+ Yes, within thirty days of the letter
- No. A refusal is final :: SEBI can be asked to reconsider.
- Yes, within one year of the letter :: The limit is thirty days.
- No. The time was seven days :: The time is thirty days.
W A refused applicant can ask SEBI to reconsider within thirty days of getting the letter.
S Regulation 5(2) :: within thirty days from the date of receipt of such communication.
@PMS/REG/117 | 2 | 1 | Two people and a dream
F Applicant's team = A principal officer and a compliance officer ; Others = Nobody ; Services = Full portfolio management
Q Is the team large enough?
+ No. One more employee is needed
- Yes. Those two roles are enough :: Two are enough only for a firm that offers just PRIM.
- No. Five people are needed :: The rule asks for three.
- Yes, if both are certified :: Certificates don't replace the third person.
W The applicant needs a principal officer, a compliance officer and one more employee.
S Regulation 4(a)(iii) :: The applicant has appointed a principal officer, compliance … officer and one additional employee.
@PMS/REG/118 | 3 | 1 | Eight years, wrong desk
F Proposed principal officer = Graduate, certified ; Experience = Eight years at a stock broker ; Portfolio or fund work = None
Q Does the experience meet the rule?
+ No. Fund work is missing
- Yes. Five years is enough :: Two of the five must be in portfolio, advisory or fund work.
- No. Ten years are needed :: Five years is the total.
- Yes, as they are certified :: The certificate is a separate test.
W The principal officer needs five years in the securities market, with at least two in portfolio management, investment advice or fund management.
S Regulation 4(b)(i) :: years, at least two years of … relevant experience shall … be in portfolio … management or … investment advisory
@PMS/REG/119 | 1 | 0 | What does registration cost?
F Applicant = Cleared by SEBI ; Question = Registration fee ; Year = 2027
Q How much is the registration fee?
+ ₹10 lakh
- ₹1 lakh :: That is the application fee.
- ₹5 lakh :: That is the renewal fee.
- ₹25 lakh :: That is a mutual fund's registration fee.
W A portfolio manager pays ₹1 lakh to apply, ₹10 lakh to register and ₹5 lakh every three years.
S First Schedule, para 1 :: Registration fees payable by portfolio managers Rupees ten lakh
@PMS/REG/120 | 3 | 1 | Two licences, one pot of money
F Firm = Portfolio manager and stock broker ; Total net worth = ₹5 crore ; It says = "The same ₹5 crore covers both"
Q Is that right?
+ No. Each needs its own
- Yes. Net worth is one figure :: Each activity's requirement is met on its own.
- Yes, if SEBI licensed both :: Two licences mean two requirements.
- No. PMS firms can't be brokers :: They can hold other licences.
W The ₹5 crore for portfolio management is on top of whatever capital other activities need.
S Regulation 4(a)(iv)(b) :: The net worth requirement under this regulation shall be … fulfilled separately and independently, of the capital
@PMS/DOC/121 | 1 | 0 | Papers before the signature
F New client = Ready to sign ; Disclosure Document = "We'll send it next week" ; Manager = In a hurry
Q Can the client sign today?
+ No. The document must come first
- Yes, if it comes within a week :: It must be given before the agreement.
- Yes, if fees are explained :: The full document is required.
- No. SEBI must meet the client first :: There is no such step.
W The client must get the Disclosure Document before signing the agreement.
S Regulation 15(2)(a) :: Prior to entering into an agreement with client as referred in sub–regulation (1), the portfolio manager shall provide to the client a Disclosure Document
@PMS/DOC/122 | 1 | 1 | On paper, please
F Client = Prefers paper ; Asks for = A printed Disclosure Document ; Manager = "That'll be ₹500"
Q Can the manager charge for it?
+ No. The printed copy is free
- Yes, for printing costs :: It must be given without any cost.
- Yes, up to ₹1,000 :: No amount is allowed.
- No, and it needn't provide one :: It must, if the client asks.
W The document is sent in digital form. A paper copy is free on request.
S Regulation 15(2)(b) :: provide a physical copy of the Disclosure Document without any cost.
@PMS/DOC/123 | 2 | 1 | Who checks the document?
F Disclosure Document = Updated for the year ; Certified by = The firm's own finance head ; Finance head = A chartered accountant
Q Is that certificate good enough?
+ No. It must be an independent one
- Yes. The finance head is qualified :: Qualified, but not independent.
- Yes, if a director also signs :: That doesn't make it independent.
- No. Only SEBI can certify it :: An independent chartered accountant does it.
W An independent chartered accountant must certify the document at registration and every year.
S Regulation 15(2)(d) :: shall be certified by an independent chartered accountant
@PMS/DOC/124 | 2 | 1 | The yearly refresh
F Financial year ended = 31 March ; Disclosure Document = Last updated 14 months ago ; Today = 15 October
Q Is the update late?
+ Yes. It was due within six months
- No. It has twelve months :: The limit is six.
- No. It is updated every three years :: It is updated yearly.
- Yes. It was due within one month :: The limit is six months.
W The document is updated every year, within six months of the financial year end.
S Regulation 15(2)(e) :: is updated annually within six months from the end of the financial year.
@PMS/DOC/125 | 1 | 1 | Hidden in a drawer
F Disclosure Document = Emailed to clients ; Website = Says "ask us for a copy" ; Registration = Two years old
Q Is that enough?
+ No. It must be on the website
- Yes. Clients already have it :: It must also be online at all times.
- Yes, if copies are sent quickly :: It must be there without asking.
- No. It must be in a newspaper :: The rule names the website.
W The latest Disclosure Document must be on the manager's website at all times.
S Regulation 15(2)(h) :: is available on its website at all times and as soon as registration is granted.
@PMS/DOC/126 | 2 | 1 | How good were we?
F Service = Discretionary ; Performance shown = A simple average chosen by the manager ; Years shown = Three
Q Is the method right?
+ No. It must be time weighted
- Yes. Any fair method will do :: One method is fixed.
- Yes, as three years are shown :: The period is right but the method isn't.
- No. Performance can't be shown :: It must be shown.
W A discretionary manager shows performance for the last three years using the Time Weighted Rate of Return.
S Regulation 15(2)(c)(ix)(a) :: shall be calculated using ‘Time Weighted Rate of Return’ for the immediately preceding three years
@PMS/DOC/127 | 2 | 1 | Two sets of numbers
F Website = Shows 18 per cent for last year ; Report to SEBI = Shows 14 per cent ; Portfolio = The same one
Q What is wrong?
+ The figures must match everywhere
- Nothing. Marketing can differ :: Performance must be reported uniformly.
- SEBI's copy needs the higher figure :: The same figure is needed in both.
- Websites can't show performance :: They can, if it matches.
W Performance must be the same in reports to SEBI, marketing, client reports and the website.
S Regulation 16(19) :: shall report its performance uniformly in the disclosures to the Board, marketing materials, reports to the clients and on its website.
@PMS/FEE/128 | 2 | 1 | A share of the gain
F Manager = Proposes 1 per cent a year plus 10 per cent of gains ; Client = Agrees in writing ; Friend = "That's illegal"
Q Is this fee allowed?
+ Yes. Fixed and return-based can mix
- No. Only a fixed fee is allowed :: A return-based fee is allowed too.
- No. Only a share of gains is allowed :: A fixed fee is allowed too.
- Yes, if paid in advance :: Up-front fees are barred.
W The fee can be fixed, based on returns, or both. It must be agreed, with no promise of any return.
S Regulation 15(3)(a) :: may be a fixed fee or a return based fee or a combination of both.
@PMS/FEE/129 | 2 | 1 | Surprise costs
F Agreement = Silent on custody and brokerage costs ; First bill = Includes both ; Manager = "Everyone knows about those"
Q What went wrong?
+ The charges weren't set out first
- Clients never pay custody charges :: They can, if it is agreed.
- Only brokerage must be mentioned :: Every head of charge must be.
- Nothing. Those costs are normal :: Normal or not, they must be in the agreement.
W The agreement must set out each fee and cost, such as management, brokerage and custody, and how it is paid.
S Third Schedule, para 13 :: The quantum and manner of payment of fees and charges for each activity
@PMS/SEG/130 | 2 | 1 | The manager's own money
F Bank account = Holds client money ; Also in it = The manager's office rent ; Bank = A scheduled commercial bank
Q Is this arrangement allowed?
+ No. Client money must be kept apart
- Yes. The bank is a good one :: The money must also be separate from the manager's.
- Yes, if records are clear :: Records don't replace separation.
- No. It must be in the client's own bank :: A separate account kept by the manager is allowed.
W Client money stays separate from the manager's own, in a separate account with a scheduled commercial bank.
S Regulation 17(3)(e) :: shall segregate each clients' funds and portfolio of securities and keep them separately from its own funds and securities
@PMS/SEG/131 | 2 | 1 | Which bank?
F Manager = Opening an account for client money ; Bank offered = A small co-operative society with a high rate ; Status = Not a scheduled commercial bank
Q Can client money go there?
+ No. It must be a scheduled bank
- Yes. The rate helps clients :: Safety rules come first.
- Yes, up to ₹5 lakh a client :: No amount is allowed.
- Yes, with clients' consent :: Consent doesn't change the rule.
W Client funds are kept in a separate account with a scheduled commercial bank.
S Regulation 16(9) :: shall keep the funds of all clients in a separate account to be maintained by it in a Scheduled Commercial Bank.
@PMS/SEG/132 | 3 | 1 | Parking everyone's cash together
F Client cash = Idle for three days ; Manager = Puts it in one liquid mutual fund holding for all ; Checker = "That breaks segregation"
Q Is the checker right?
+ No. Short cash parking is excepted
- Yes. Money can never be pooled :: Liquid funds for cash management are an exception.
- No, and shares can be pooled too :: The exception is only for liquid funds.
- Yes, unless SEBI approves each time :: The rule itself allows it.
W Client money can be placed together in liquid mutual funds for a short time, for cash management, within SEBI's limits.
S Regulation 17(3)(f) :: shall not apply to short term deployment of client’s funds by the portfolio manager in liquid mutual funds for the purpose of cash management
@PMS/INV/133 | 2 | 1 | Dealing desk in Dubai
F Manager = Registered in India ; Plan = Run all client portfolios from Dubai ; Clients = Hold Indian shares
Q Is the plan allowed?
+ No. The work must be done in India
- Yes, as clients are Indian :: Where the work is done is what counts.
- Yes, if the custodian is in India :: That doesn't cover the manager's work.
- Yes, for discretionary clients :: The rule covers all of them.
W Managing portfolios and placing trades must be done in India. Trades in foreign securities are the exception.
S Regulation 16(2) :: shall not carry out its investment management operations or execution of transactions relating to portfolio management services, outside the territory of India
@PMS/INV/134 | 2 | 1 | A loan at 14 per cent
F Client's cash = ₹1 crore, idle ; Offer = A builder will borrow it at 14 per cent ; Security = Good
Q Can the manager place it there?
+ No. Client money can't be lent
- Yes. The security is good :: Lending is barred, secured or not.
- Yes, with the client's consent :: The bar has no consent route.
- Yes, up to 25 per cent :: No share is allowed.
W Client money can't go into bill discounting, badla financing, or loans to companies or anyone else.
S Regulation 17(2)(a)(i) :: deploy the clients' funds in bill discounting, badla financing or for the purpose of lending or placement with corporate or non–corporate bodies
@PMS/INV/135 | 2 | 1 | Tips from a friend
F Manager = Buys whatever a research website suggests ; Website = Not its independent fund manager ; Clients = Haven't been told
Q Is this allowed?
+ No, it isn't allowed
- Yes, if the website is popular :: Popularity doesn't matter.
- Yes, if the client is told :: Telling the client doesn't lift the bar.
- Yes, for part of the portfolio :: No part is allowed.
W A manager can't invest client money on another entity's advice. The one exception is an independent fund manager as permitted.
S Regulation 17(2)(a)(iii) :: invest client’s fund based on the advice of any other entity except as permitted for independent fund manager
@PMS/INV/136 | 2 | 1 | No fund-like pooling
F Manager = Runs one common strategy for 300 discretionary clients ; Holdings = One pool, units given to each ; Pitch = "Just like a mutual fund"
Q What is the problem?
+ PMS can't work like a mutual fund
- It needs 1,000 clients to do this :: No number makes it allowed.
- Nothing, if results are good :: Results don't matter here.
- Only the pitch is wrong :: The pooling itself is the problem.
W A discretionary manager must run each client's money individually, in a way that isn't like a mutual fund.
S Regulation 16(1) :: in a manner which does not partake character of a Mutual Fund
@PMS/INV/137 | 2 | 0 | A rating? What rating?
F Bond = Issued by the manager's sister company ; Rating = None ; Client = Has agreed in writing
Q Can the client's money buy it?
+ No, even with the client's consent
- Yes, as the client agreed :: Consent opens related party deals, but not unrated ones.
- Yes, up to 10 per cent :: No amount is allowed.
- Only for accredited clients :: The rule makes no such exception.
W Client money can't be put in unrated securities of the manager's related parties or associates.
S Regulation 17(1)(i) :: shall not be allowed to invest clients’ funds in unrated securities of its related parties or associates.
@PMS/INV/138 | 2 | 1 | Watching the limits
F Manager = Checks investment limits by hand each month ; System alerts = None ; Clients = 400
Q Is that good enough?
+ No. It needs an alert system
- Yes. Monthly checks are enough :: The rule asks for an alert-based system.
- Yes, for under 500 clients :: The number doesn't matter.
- No. The custodian must do it :: The duty is the manager's.
W The manager must have an alert-based system to watch the limits on investments.
S Regulation 17(1)(j) :: shall put in place an alert based system to monitor compliance with the prudential limits on investments.
@PMS/INV/139 | 2 | 1 | Futures for a client
F Client = Discretionary ; Trade = A futures contract on a stock exchange ; Colleague = "PMS can't use derivatives"
Q Is the colleague right?
+ No. Exchange traded ones are allowed
- Yes. Derivatives are barred :: Exchange traded derivatives are permitted, with limits.
- No, and private contracts are fine too :: The rule names exchange traded instruments.
- Yes, unless the client is accredited :: The rule isn't limited to them.
W A manager may invest or advise in exchange traded derivatives, within SEBI's limits.
S Regulation 17(1)(e) :: may invest or advise for investment in exchange traded derivative instruments
@PMS/TRD/140 | 2 | 0 | Moving shares off the market
F Transfer = Shares from the client's account to the clearing system ; Reason = The client's own sale yesterday ; Trainee = "Off-market moves are banned"
Q Is this transfer allowed?
+ Yes. It settles their own trade
- No. All off-market moves are banned :: There are listed exceptions, and this is one.
- Yes, but only with SEBI's approval :: No approval is needed for it.
- No, unless the client signs for it :: Fresh consent isn't needed to settle a trade.
W Off-market transfers are allowed for settling the client's own trades, for margin, and in a few other cases.
S Regulation 17(3)(d)(i) :: for settlement of the clients’ own trades
@PMS/TRD/141 | 2 | 0 | Collateral for the client's bet
F Transfer = Client's shares to the broker as margin ; For = The client's own futures position ; Consent = Nothing special
Q Can the shares be moved?
+ Yes. It is margin for their own trade
- No. Shares can't be used as margin :: They can, for the client's own positions.
- Yes, and for other clients too :: Only for that client's own positions.
- No. Specific consent is needed :: That is for transfers outside the listed cases.
W Client shares can be moved off-market as margin or collateral for that client's own positions.
S Regulation 17(3)(d)(ii) :: for providing margin/ collateral for clients’ own positions
@PMS/TRD/142 | 1 | 1 | Borrowing shares to sell
F Client = Wants a short position in shares ; Idea = The manager borrows shares for the client ; Lender = Ready
Q Can the manager borrow them?
+ No. It can't borrow for a client
- Yes. Only cash borrowing is barred :: Borrowing securities is barred too.
- Yes, with written consent :: Consent is for lending, not borrowing.
- Yes, for one day :: No period is allowed.
W A manager can't borrow money or securities on a client's behalf.
S Regulation 16(12) :: shall not borrow funds or securities on behalf of the client.
@PMS/CUS/143 | 2 | 0 | Advice only
F Firm = Only gives advice; clients trade for themselves ; Holds = No client assets ; Question = "Do we need a custodian?"
Q Must it appoint a custodian?
+ No. Advice-only firms are exempt
- Yes. Every manager needs one :: Firms that only advise are left out.
- Yes, after ₹100 crore of advice :: There is no size line.
- No, if it has under fifty clients :: The service decides it, not the number.
W A manager that provides only advisory services doesn't need a custodian.
S Regulation 19 :: other than a portfolio manager who provides only advisory services
@PMS/CUS/144 | 3 | - | Beside the AIF
F Firm = Co-investment portfolio manager ; Clients = Investors of its own AIF ; Custodian = None appointed under the PMS rules
Q Has it broken the PMS custodian rule?
+ No. That rule doesn't apply to it
- Yes. Every manager needs one :: Regulation 19 is switched off for this kind.
- Yes, once it has ten clients :: The number doesn't matter.
- No, as unlisted shares are exempt :: The type of manager decides it, not the shares.
W Several rules, including the one on appointing a custodian, don't apply to co-investment portfolio managers.
S Regulation 13 :: shall mutatis mutandis apply to co–investment portfolio managers: … Regulation 19;
@PMS/COI/145 | 2 | 1 | A better price for friends
F AIF = Bought shares at ₹100 ; Co-investor = Offered the same shares at ₹90 ; Manager = The same firm
Q Is this allowed?
+ No. The terms can't be better
- Yes. The deals are separate :: The rule links their terms.
- Yes, if the AIF's investors know :: Telling them doesn't change it.
- Yes, up to 10 per cent cheaper :: No better price is allowed.
W A co-investor's terms can't be more favourable than the AIF's.
S Regulation 12(3)(a) :: shall not be more favourable than the terms of investment of the Alternative Investment Fund
@PMS/COI/146 | 3 | 1 | One person, two roles, one exception
F Firm = Co-investment portfolio manager ; Principal officer = Also the compliance officer ; Checker = "Those roles must be split"
Q Is the checker right?
+ No. This kind of firm may combine them
- Yes. They must always be split :: That is the rule for other managers.
- Yes, unless SEBI agrees :: No approval is needed.
- No. Every firm may combine them :: Only this kind of firm may.
W A co-investment portfolio manager may give the compliance role to its principal officer.
S Regulation 12(6) :: may assign the role of compliance officer to the principal officer
@PMS/COI/147 | 2 | 1 | An outsider wants in
F Firm = Co-investment portfolio manager ; New client = Not an investor in any of its AIFs ; Cheque = ₹5 crore
Q Can it take this client?
+ No. AIF investors only
- Yes. The cheque is large enough :: The client must be an investor in its AIF.
- Yes, if they are accredited :: Accreditation doesn't replace that link.
- Yes, once a custodian is hired :: That doesn't change who it can serve.
W A co-investment portfolio manager serves only investors of the Category I or II AIFs it manages.
S Regulation 2(1)(i)(i) :: provides services only to the investors of such Category I or Category II Alternative … Investment Fund(s)
@PMS/WTH/148 | 1 | 1 | The manager goes bust
F Contract = Three-year lock-in ; Manager = Now bankrupt ; Client = Wants the shares back
Q Can the client take them out now?
+ Yes, whatever the contract says
- No. The lock-in still holds :: Bankruptcy overrides it.
- Yes, but only the cash :: Funds and securities can both be withdrawn.
- No. A court must allow it first :: The regulations give the right.
W If the manager is bankrupt or in liquidation, the client can withdraw early despite the contract.
S Regulation 17(4)(a)(iii) :: bankruptcy or liquidation of the portfolio manager.
@PMS/WTH/149 | 2 | 1 | The contract ends
F Contract = Ended last week ; Client = Wants a full account of the money ; Manager = "Your last quarterly report is enough"
Q What must the manager give?
+ A detailed statement of accounts
- Nothing more :: A final statement is due.
- The last quarterly report again :: A detailed statement is needed at the end.
- A copy of its own balance sheet :: The client needs their own account.
W When the contract ends, the manager gives a detailed statement and settles the account.
S Regulation 24(3) :: shall give a detailed statement of accounts to the client and settle the account with the client as agreed in the contract.
@PMS/WTH/150 | 2 | 1 | Starting again below the line
F Client = Not accredited ; Agreement = Expired, up for renewal ; Portfolio = Now worth ₹35 lakh
Q Can it simply be renewed?
+ No. A renewal counts as new money
- Yes. The first ₹50 lakh counts :: On renewal the minimum is tested afresh.
- Yes, for one more year :: No grace is given.
- No. The client must join a mutual fund :: They can top up to ₹50 lakh.
W Renewing on maturity counts as a fresh investment, so the ₹50 lakh minimum applies again.
S Regulation 16(6) :: Any renewal of portfolio on maturity of the initial period of agreement shall be deemed as a fresh investment.
@PMS/REP/151 | 2 | 1 | What did the middleman earn?
F Client = Came through a distributor ; Commission paid = ₹40,000 ; Client's report = Doesn't mention it
Q Should the report show it?
+ Yes, in every case
- No. It is a private matter :: The report must show it.
- Only if it tops ₹1 lakh :: The rule sets no amount.
- Only if the client complains :: It must be there anyway.
W The client's report must include the commission paid to distributors for that client.
S Regulation 24(1)(g) :: details of commission paid to distributor(s) for the particular client.
@PMS/REP/152 | 2 | 1 | A bond goes bad
F Portfolio = Includes a company's bond ; Event = The company missed an interest payment ; Report to client = Silent on it
Q Is the report complete?
+ No. The default must be reported
- Yes, if the bond is small :: Size doesn't matter.
- Yes, until the year end :: It belongs in this report.
- No, but only the custodian can tell :: The manager's report must say so.
W The report must show missed coupons, other payment defaults and downgrades to default rating.
S Regulation 24(1)(f) :: default in payment of coupons or any other default in payments in the underlying debt security
@PMS/REP/153 | 1 | 1 | My portfolio, please
F Client = Asks for details of their portfolio ; Next report = Due in two months ; Manager = "Please wait for it"
Q Can the manager make the client wait?
+ No. The client has a right to it
- Yes, until the next report :: Reports are also due when the client asks.
- Yes, if the contract says so :: The right is in the regulations.
- Yes, unless they pay a fee :: The right doesn't depend on paying.
W Clients have the right to get details of their portfolio from the manager.
S Regulation 24(4) :: The client shall have the right to obtain details of his portfolio from the portfolio managers.
@PMS/AUD/154 | 2 | 1 | The client's own auditor
F Client = Wants an accountant to check their transactions ; Manager = "We're already audited" ; Accountant = Chartered
Q Can the manager refuse?
+ No. It must cooperate with the audit
- Yes. One audit is enough :: The client may appoint their own.
- Yes, unless SEBI orders it :: No order is needed.
- No, but the manager picks the auditor :: The client picks.
W A client can have a chartered accountant audit the books on their own transactions, and the manager must cooperate.
S Regulation 23(6) :: The client may appoint a chartered accountant to audit the books and accounts of the portfolio manager relating to his transactions
@PMS/AUD/155 | 2 | 1 | Fixing what the auditor found
F Auditor's report = Dated 1 July, lists two failings ; Today = 1 October ; Manager = Still fixing them
Q Is the manager late?
+ Yes. It had two months
- No. It has six months :: Six months is for filing the audit certificate.
- No. It has a full year :: The limit is two months.
- Yes. It had two weeks :: The limit is two months.
W Failings in the auditor's report must be fixed within two months of the report.
S Regulation 25 :: within two months from the date of the auditor’s report
@PMS/AUD/156 | 2 | 1 | One audit for the firm, one for clients
F Firm's books = Audited yearly ; Clients' portfolio accounts = Never audited ; Manager = "One audit is plenty"
Q Is anything missing?
+ Yes. They need a yearly audit
- No. The firm's audit covers it :: Portfolio accounts are audited separately.
- Yes. They need an audit every quarter :: It is done once a year.
- No, unless a client asks :: It is done every year regardless.
W An independent chartered accountant audits the portfolio accounts every year, and the client gets a copy of the certificate.
S Regulation 23(5) :: shall be audited annually by an independent chartered accountant
@PMS/AUD/157 | 2 | 1 | Why did we buy this?
F Trade = Shares bought for forty clients ; Record = Only the contract note ; Reasons = "In my head"
Q What else must be on file?
+ The reasons for the trade
- Nothing. The note is enough :: The note doesn't show why.
- The company's full share price history :: The rule asks for the reasons, not a history.
- Each client's signature :: The principal officer keeps the record. No signatures are asked for.
W The principal officer must keep records of the data, facts and opinion behind every investment decision.
S Regulation 20(2) :: which will indicate the data, facts and opinion leading to that investment decision shall be maintained by the Principal Officer
@PMS/COM/158 | 2 | 1 | Tell the boss first?
F Compliance officer = Spots a breach ; Firm's policy = "Raise it with the CEO and wait" ; SEBI = Not told
Q What should the officer do?
+ Tell SEBI at once, independently
- Follow the firm's policy :: The policy can't delay the report.
- Wait for the next audit :: The report must be immediate.
- Tell the clients instead :: The report goes to SEBI.
W The compliance officer reports breaches to SEBI immediately and independently.
S Regulation 27(4) :: shall immediately and independently report to the Board any non– compliance observed by him.
@PMS/ETH/159 | 2 | 1 | Trading against the client
F Manager = Holds shares for itself too ; Knows = A client is about to sell a large lot ; Acts = Sells its own shares first
Q What is wrong here?
+ It traded against the client's interest
- Managers can't own any shares :: They can, but not against clients.
- Nothing, as it used its own money :: The harm to the client is the problem.
- It should have sold after a day :: Waiting a day doesn't cure it.
W A manager can't trade for itself against the interest of its clients.
S Second Schedule, para 4 :: shall not execute any trade against the interest of the clients in its proprietary account.
@PMS/ETH/160 | 2 | 1 | A client with inside knowledge
F New client = Sits on a listed company's board ; Form = Doesn't ask about such links ; Manager = "Not our concern"
Q What should the manager have asked for?
+ Their company links, in writing
- The client's political views :: The rule doesn't ask for them.
- The names of any friends who also trade :: The rule asks for the client's own interests.
- Nothing more than KYC :: The code asks for this too.
W At signing, the manager gets in writing the client's interests in companies that could give them inside information.
S Second Schedule, para 7 :: his interest in various corporate bodies which enables him to obtain unpublished price–sensitive information
@PMS/ETH/161 | 1 | 1 | A famous client
F Client = A film star ; Manager = Tells other clients what the star owns ; Reason = "It's good advertising"
Q Is this allowed?
+ No. It is private
- Yes. It is true :: True or not, it is private.
- Yes, without the amounts :: What the client owns is private too.
- Yes, for public figures :: The rule covers every client.
W A manager can't tell other clients or the press confidential information about a client.
S Second Schedule, para 8 :: shall not disclose to any clients, or press any confidential information about his client
@PMS/ETH/162 | 1 | 1 | Dividends left behind
F Client's shares = Paid a dividend last year ; Money = Never claimed ; Manager = "The client should have asked"
Q Whose job was it to follow up?
+ The manager's
- The client's :: The code gives this job to the manager.
- The stock exchange's :: The exchange doesn't collect dividends.
- Nobody's :: The code covers it.
W The manager must take steps to claim and receive dividends, interest and other rights for the client.
S Second Schedule, para 9 :: for claiming and receiving dividends, interest payments and other rights accruing to the client.
@PMS/AGR/163 | 2 | 1 | A new clause by email
F Manager = Wants to change the exit terms ; Method = Sends an email: "This applies from Monday" ; Client = Hasn't replied
Q Does the change apply on Monday?
+ No. The client must agree first
- Yes. Email is enough notice :: Notice isn't consent.
- Yes, after fifteen days :: Silence doesn't become consent.
- No. Terms can never change :: They can, if the client agrees first.
W The manager can't change the agreement without the client's prior consent.
S Third Schedule, para 11 :: shall not change any terms of the agreement without prior consent of the client.
@PMS/AGR/164 | 2 | 1 | Could I owe you money?
F Client's investment = ₹1 crore ; Loss in the portfolio = Everything, and more ; Manager = Asks the client to pay the rest
Q How far does the client's liability go?
+ Up to the ₹1 crore invested
- Up to double the investment :: It stops at the amount invested.
- To any amount that is lost :: The agreement must cap it.
- Nothing at all is at risk :: The invested money is at risk.
W The agreement must limit the client's liability to the amount invested.
S Third Schedule, para 16 :: restricting the liability of the client to the extent of his investment.
@PMS/AGR/165 | 2 | 0 | Freedom at ten crore
F Client = Large value accredited investor ; Draft agreement = Leaves out several items on SEBI's list ; Checker = "It must have them all"
Q Is the checker right?
+ No. The list isn't binding here
- Yes. The list applies to all clients :: This kind of client is left out.
- No. No agreement is needed at all :: A written agreement is still needed.
- Yes, unless SEBI approves the draft :: No approval is asked for.
W SEBI's list of agreement contents doesn't apply to agreements with large value accredited investors.
S Regulation 15(1)(b) :: shall not apply to the agreement between the portfolio managers and the large value accredited investors.
@PMS/EFM/166 | 3 | 1 | Cash for a fund abroad
F Client = An eligible investment fund ; Invests in = Foreign securities only ; Checker = "Its money must sit in a scheduled bank in India"
Q Is the checker right?
+ No. That fund is excepted
- Yes. All client money must :: It doesn't apply if the fund won't buy Indian securities.
- Yes, at least half of it :: The rule has no half measure.
- No. Such funds have no rules at all :: Other duties still apply.
W An eligible fund manager keeps funds in scheduled banks, unless the fund doesn't intend to invest in Indian securities.
S Regulation 11(1)(k) :: shall not apply in case an eligible investment fund does not intend to invest in Indian securities
@PMS/EFM/167 | 3 | 1 | Which door into India?
F Client = An eligible investment fund abroad ; Buying = Listed Indian shares ; Manager = In India
Q Which rules must these purchases follow?
+ The FPI Regulations
- The Mutual Funds Regulations :: The fund isn't an Indian mutual fund.
- The AIF Regulations :: The fund isn't an Indian AIF.
- None beyond the PMS contract :: The FPI rules must be followed.
W When such a fund buys Indian securities, the manager must follow the SEBI (FPI) Regulations, 2019.
S Regulation 11(1)(l) :: adhere to the Securities and Exchange Board of India (Foreign Portfolio Investors) … Regulations, 2019 for making investment in Indian securities
@PMS/PRM/168 | 2 | 1 | A smaller licence
F Applicant = Will offer only mutual fund portfolios ; Net worth = ₹2.5 crore ; Checker = "It needs ₹5 crore"
Q Is the checker right?
+ No. ₹2 crore is enough for PRIM
- Yes. ₹5 crore is the only figure :: That is for full portfolio management.
- No. PRIM has no minimum :: It has one: ₹2 crore.
- Yes, after the first year :: The figure doesn't rise with time.
W A firm that offers only PRIM needs a net worth of at least ₹2 crore at all times.
S Regulation 31(1)(iii)(a) :: The applicant shall maintain minimum net worth … requirement of at least two crore rupees at all times
@PMS/PRM/169 | 2 | 1 | Regular or direct?
F Portfolio = PRIM ; Plan chosen = Regular plans, which pay a commission ; Manager = "Same funds, after all"
Q Is the choice allowed?
+ No. Only direct plans can be used
- Yes. The funds are the same :: The plan matters.
- Yes, if the commission is disclosed :: Disclosure doesn't open regular plans.
- No. PRIM can't hold mutual funds :: That is all it holds.
W PRIM money goes only into direct plans of mutual funds in India, including index funds and ETFs.
S Regulation 32 :: shall invest funds of the client only in direct plans of mutual funds in India
@PMS/INS/170 | 2 | 1 | No warning this time
F SEBI = Inspects a manager with no notice ; Reason = Written down: to protect investors ; Manager = "You must warn us"
Q Can SEBI do this?
+ Yes, as it recorded its reasons
- No. Notice is always needed :: SEBI can skip it in investors' interest.
- Yes, and no reasons are needed :: Reasons must be recorded in writing.
- No, unless a court agrees :: No court order is needed.
W SEBI normally gives reasonable notice. It can skip this for reasons recorded in writing.
S Regulation 36(2) :: may dispense with the requirement of such notice in the interest of the investors or in public interest.
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = P(T, "PMS", "SEBI (Portfolio Managers) Regulations, 2026 (in force from 1 April 2027), ", "PMS Regs 2026, ", "ACDBBDACDBACCABDBDCA")
