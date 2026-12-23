"""More mutual fund cases (chapter MF), December 2026, from the SEBI (Mutual Funds) Regulations 2026, amended to 10 October 2026.
Card format: see cards.py. Every quote is verbatim with amendment-footnote markers removed; tools/check_quotes.py mf_more DIR compares them."""
import os, runpy
T = """
@MFU/DEF/101 | 2 | 1 | How much equity makes it equity?
F Scheme = Actively managed ; Net assets in shares = 62 per cent ; Rest = Bonds
Q Is it an "equity oriented scheme"?
+ No. It needs at least 65 per cent
- Yes. More than half is enough :: The line is 65 per cent, not 50.
- No. It needs at least 80 per cent :: The line is 65 per cent.
- Yes, if the name says equity :: The name doesn't decide it. The holdings do.
W An equity oriented scheme keeps at least 65 per cent of net assets in equity and related instruments. Index funds and ETFs are treated separately.
S Regulation 2(1)(n) :: the scheme invests a minimum of sixty-five per cent of its net assets in equity and equity related instruments
@MFU/DEF/102 | 1 | 0 | What sets an ETF apart?
F Scheme = Copies an index ; Units = Bought and sold on the exchange all day ; Manager = Doesn't pick stocks
Q What kind of scheme is this?
+ An exchange traded fund
- A fund of funds :: That one invests in other mutual fund schemes.
- An infrastructure debt fund :: That one lends to infrastructure projects.
- A close-ended scheme :: That describes how long it runs, not how it invests.
W An ETF follows an index and its units must be listed and traded on an exchange.
S Regulation 2(1)(p) :: whose units are mandatorily listed and traded on a stock exchange platform
@MFU/DEF/103 | 1 | 0 | A fund that buys funds
F Scheme = Puts its money in five other mutual fund schemes ; Shares held directly = None
Q What is it called?
+ A fund of funds
- An index fund :: That one copies an index of securities.
- A Specialized Investment Fund :: That is a separate, higher-risk product.
- A liquid scheme :: That one holds very short-term debt.
W A fund of funds invests mainly in other schemes, from the same mutual fund or others.
S Regulation 2(1)(t) :: means a mutual fund scheme that invests primarily in other schemes of the same mutual fund or other mutual funds
@MFU/DEF/104 | 2 | 0 | Ninety per cent roads and power
F Scheme = Infrastructure debt fund ; Assets in infrastructure debt = 85 per cent ; Rest = Other companies' bonds
Q Does it meet the definition?
+ No. It needs at least 90 per cent
- Yes. 65 per cent is enough :: 65 per cent is the equity scheme line.
- Yes. 75 per cent is enough :: 75 per cent is the AIF infrastructure fund line.
- No. It needs 100 per cent :: 90 per cent is enough.
W An infrastructure debt fund scheme keeps at least 90 per cent of its assets in infrastructure debt.
S Regulation 2(1)(z) :: (minimum 90% of scheme assets) in the debt securities or securitized debt instrument of infrastructure companies
@MFU/DEF/105 | 2 | 1 | The metal at the end of the contract
F Scheme = Trades exchange traded commodity contracts ; Contract = Settles by delivery of metal ; Dealer = "We can't hold metal"
Q Can the scheme hold the metal?
+ Yes, from settled contracts
- No. Schemes can hold only securities :: The definition allows goods from physical settlement.
- Yes, and it can buy metal freely too :: It can hold goods only from settled contracts, apart from gold and silver schemes.
- No. The custodian must refuse it :: Custodians can hold such goods.
W Schemes that trade commodity derivatives can hold the goods they receive when a contract is physically settled.
S Regulation 2(1)(gg) :: can hold the underlying goods in case of physical settlement of such contracts
@MFU/DEF/106 | 1 | 1 | Open or closed?
F Scheme = Sells units every day ; End date = None ; Investors = Can leave when they like
Q What kind of scheme is it?
+ Open-ended
- Close-ended :: That kind has a fixed maturity.
- Privately placed :: That describes how units are offered.
- An interval scheme :: That opens only at set times.
W An open-ended scheme offers units without fixing any time for redemption.
S Regulation 2(1)(nn) :: which offers units for sale without specifying any duration for redemption
@MFU/REG/107 | 1 | 0 | What shape is a mutual fund?
F Team = Setting up a new mutual fund ; Lawyer = "Company, LLP or trust?"
Q Which legal form must it take?
+ A trust
- A company :: The asset manager is a company. The fund itself is a trust.
- A limited liability partnership :: An AIF can be one. A mutual fund can't.
- Any of the three :: The rules allow only a trust.
W A mutual fund must be a trust, with a registered deed that the sponsor signs in favour of the trustee.
S Regulation 9(1) :: A mutual fund shall be constituted in the form of a trust
@MFU/REG/108 | 2 | 1 | The late annual fee
F Mutual fund = Registered in 2020 ; Annual fee = Paid on 25 April ; Officer = "We have until 30 April"
Q Was the fee on time?
+ No. It was due before 15 April
- Yes. It had until 30 April :: The date is before 15 April.
- No. It was due on 1 April :: The rule gives until just before 15 April.
- Yes. It is due by 30 June :: SEBI may accept late fees for two months, but that is still late.
W The yearly fee is due before 15 April. If there is a good reason, SEBI may accept it within two months from the start of the year.
S Regulation 4, Explanation :: The annual fees shall be paid before the 15th April each year from the year following the year of registration.
@MFU/REG/109 | 2 | 1 | The experienced sponsor
F Sponsor = Applying on Route 1 ; In financial services for = Three years ; Profits = Every year
Q Does it meet the experience test?
+ No. Route 1 needs five years
- Yes. Three years is enough :: Three years is the experience asked of key officers.
- No. Route 1 needs ten years :: It needs five.
- Yes, as it is profitable :: Profit is a separate test.
W On Route 1 the sponsor must have been in financial services for at least five years.
S Regulation 5(1)(a) :: Be carrying on business in … financial services for minimum … five years.
@MFU/REG/110 | 2 | 1 | The ₹40 crore manager
F Asset management company = Set up on Route 1 ; Net worth = ₹40 crore ; Schemes = Doing well
Q Is the net worth enough?
+ No. It needs at least ₹50 crore
- Yes. ₹35 crore is enough :: ₹35 crore is for a mutual fund lite manager.
- No. It needs at least ₹150 crore :: That is the starting figure on Route 2.
- Yes, while it is profitable :: The minimum applies at all times.
W On Route 1 the asset manager's net worth must be at least ₹50 crore at all times.
S Regulation 5(1)(e) :: The sponsor shall ensure that … the net worth of asset … company is at … least fifty crores (Rs. 50 … Crores)
@MFU/REG/111 | 2 | 1 | A 42 per cent partner
F Asset management company = Has one named sponsor ; Another investor = Holds 42 per cent of its net worth ; That investor says = "We're only shareholders"
Q How do the rules see that investor?
+ As a sponsor too
- As an ordinary shareholder :: At 40 per cent it is treated as a sponsor.
- As a trustee :: Trustees are appointed separately.
- As a sponsor only above 50 per cent :: The line is 40 per cent.
W Anyone holding 40 per cent or more of the asset manager's net worth is treated as a sponsor and must meet the sponsor tests.
S Regulation 5(3), proviso :: any person who holds 40% or more of the net worth of an asset management company shall be deemed to be a sponsor
@MFU/REG/112 | 2 | 1 | A stake in the rival
F Sponsor = Runs Mutual Fund A ; Wants to buy = 12 per cent of Mutual Fund B's asset manager ; Board seat = Not wanted
Q Can the sponsor buy the stake?
+ No. That is too much
- Yes, as it takes no board seat :: The holding limit applies by itself.
- Yes, up to 25 per cent :: The limit is below 10 per cent.
- No. It can't own a single share :: A holding under 10 per cent is allowed.
W A mutual fund's sponsor can't hold 10 per cent or more of another mutual fund's asset manager or trustee, or sit on its board.
S Regulation 6(1)(a) :: hold ten percent or more of the shareholding or voting rights in the asset management company or the trustee company of any other mutual fund
@MFU/REG/113 | 3 | 1 | The merger side effect
F Two sponsors = Merged this month ; Result = One group holds 30 per cent of two asset managers ; Limit = Below 10 per cent in the second
Q How long does the group have to fix it?
+ One year
- Six months :: The rule gives one year.
- Two years :: The rule gives one year.
- No time at all :: The rule gives time when it comes from a merger.
W When a merger pushes a holding over the limit, the buyer has one year to come back within it.
S Regulation 6(2) :: the acquirer shall comply with sub-regulation (1) within a period of one year of coming into force of such an arrangement.
@MFU/REG/114 | 2 | 1 | The sponsor walks away
F Sponsor = Wants to leave the mutual fund ; Asset manager = Can meet the conditions ; Question = Who becomes sponsor?
Q Can the asset manager become the sponsor?
+ Yes, if it meets SEBI's conditions
- No. A fund must have an outside sponsor :: The asset manager can take over the role.
- Yes, with no approval needed :: SEBI must approve the sponsor's exit.
- No. The fund must close :: Leaving doesn't close the fund.
W With SEBI's approval a sponsor can leave, and the asset manager can act as sponsor if it meets the conditions.
S Regulation 7(2)(a) :: the existing asset management company of the mutual fund may act as the sponsor of the mutual fund, subject to compliance with the conditions specified by the Board
@MFU/REG/115 | 2 | - | Closing the shop
F Asset manager = Has wound up every scheme ; SEBI certificate = Still in hand ; Office = About to shut
Q Who applies to surrender the registration?
+ The sponsor
- The custodian :: The custodian has no part in this.
- The largest unitholder :: Unitholders don't hold the registration.
- Nobody. It lapses by itself :: Someone must apply.
W After all schemes are wound up, the sponsor applies to SEBI to give up the certificate.
S Regulation 8 :: the sponsor shall apply to the Board for surrender of the certificate of registration
@MFU/TRU/116 | 2 | 1 | Head of the trustee board
F Trustee company = Choosing its chairperson ; Candidate = The sponsor's finance chief ; Experience = Thirty years
Q Can this person be the chairperson?
+ No. This person isn't independent
- Yes. Experience is what counts :: Independence is required.
- Yes, with the sponsor's written consent :: The sponsor can't waive the rule.
- No. SEBI names the chairperson :: SEBI approves directors but doesn't pick the chair.
W The chairperson of the trustee company's board must be an independent director.
S Regulation 11(2) :: The chairperson of the board of directors of the trustee company shall be an independent director.
@MFU/TRU/117 | 2 | 1 | Counting the independents
F Trustee company = Nine directors ; Independent = Five ; Others = Linked to the sponsor
Q Are there enough independent directors?
+ No. It needs at least six
- Yes. More than half is enough :: The share is two-thirds.
- No. All nine must be independent :: Two-thirds is enough.
- Yes. One is enough :: Two-thirds is needed.
W At least two-thirds of the trustee company's directors must be independent. Two-thirds of nine is six.
S Regulation 11(5) :: At least two-thirds of the board of directors of a trustee company shall comprise of independent directors
@MFU/TRU/118 | 2 | 1 | Two hats
F Person = Trustee director of Mutual Fund A ; New offer = Trustee director of Mutual Fund B ; Time = Plenty
Q Can they accept?
+ No. One is the limit
- Yes. Two is the limit :: The limit is one.
- Yes, if both trustees agree :: Agreement doesn't lift the bar.
- Yes, if the funds are small :: Size doesn't matter.
W A person can't be a trustee if they are already a trustee of any other mutual fund.
S Regulation 11(4)(c) :: is not trustee of any other mutual fund
@MFU/TRU/119 | 2 | - | Finding a problem at the manager
F Trustees = Believe the asset manager is breaking the rules ; Action = They have told it to stop ; SEBI = Not told yet
Q When must SEBI be told?
+ Immediately
- In the half-yearly report :: A breach can't wait for the report.
- Within 15 calendar days :: That is the time for reporting a new custodian.
- Only if it isn't fixed :: SEBI must hear of the breach and the fix.
W Trustees must tell SEBI at once about the breach and what they did about it.
S Regulation 12(1)(f) :: the contraventions by asset management company and remedial action taken by the trustees shall immediately be informed to the Board.
@MFU/TRU/120 | 2 | 1 | The same auditor for both
F Asset manager's auditor = Firm X ; Trustees want for the schemes = Firm X as well ; Reason = Lower cost
Q Can Firm X audit the schemes too?
+ No. The auditors must be unconnected
- Yes. It saves investors money :: Independence comes first.
- Yes, with different partners :: The firm itself must not be linked.
- No. SEBI appoints the schemes' auditor :: The trustees appoint it.
W Trustees must choose a scheme auditor with no link to the asset manager's auditor.
S Regulation 12(4)(e) :: who is not in any manner associated with the auditor of the asset management company
@MFU/TRU/121 | 1 | 0 | How often do trustees write to SEBI?
F Trustees = Preparing a report on the mutual fund's activities ; Question = How often is it due?
Q How often do they send it to SEBI?
+ Every half-year
- Every month :: The rule says half-yearly.
- Every quarter :: Quarterly is for the asset manager's reports to trustees.
- Every two years :: That is far too long.
W Trustees send SEBI a half-yearly report, with certificates on self-dealing and conflicts.
S Regulation 12(4)(f) :: The trustees shall submit to the Board on a half-yearly basis
@MFU/TRU/122 | 2 | 1 | A promise not to blame
F Draft trust deed = "The trustee isn't liable for its own negligence" ; Lawyer = "That's standard" ; Fund = Mutual fund
Q Can the deed say this?
+ No. That clause isn't allowed
- Yes, if unitholders are told :: Telling them doesn't make it valid.
- Yes. Trustees need protection :: They are protected for good-faith acts with due diligence, not for negligence.
- Yes, with the sponsor's consent :: The sponsor can't allow it.
W A trust deed can't limit the trustee's duties or cover the trustee or manager for losses caused by negligence.
S Regulation 10(2)(b) :: indemnifying the trustee company or the asset management company for loss or damage caused to the unitholders by their acts of negligence
@MFU/TRU/123 | 1 | 1 | How many meetings?
F Trustees = Met in April and May ; Rest of the year = No meetings planned ; Colleague = "Two is plenty"
Q Is the colleague right?
+ No. They must meet every quarter
- Yes. Two a year is enough :: At least four are needed.
- No. They must meet every month :: The rule is at least one a quarter.
- Yes, if reports are emailed :: Emails don't replace meetings.
W The trust deed must require at least one trustee meeting every quarter and four in a financial year.
S Second Schedule, para 7 :: minimum of one meeting of trustees in every quarter and at least four such meetings in every financial year.
@MFU/TRU/124 | 2 | 1 | Who must be in the room?
F Trustees' meeting = Quorum present ; Independent trustees present = None ; Agenda = Routine
Q Is the meeting properly formed?
+ No. It needs an independent
- Yes. The quorum is all that counts :: The quorum must include an independent person.
- Yes, as the agenda is routine :: The rule makes no such exception.
- No. All independents must be there :: One is enough.
W The quorum must include at least one independent trustee or independent director.
S Second Schedule, para 6 :: shall mandate presence of at least one independent trustee or independent director.
@MFU/TRU/125 | 2 | 1 | Good faith, bad outcome
F Trustees = Acted in good faith ; Checks = Careful and recorded ; Result = A scheme still lost money
Q Are the trustees liable?
+ No, as they did proper checks
- Yes. They answer for every loss :: They are protected if they took due care.
- Yes, up to their fees :: The rule sets no such amount.
- No. Trustees are never liable :: They are if they didn't take due care.
W Trustees aren't liable for acts done in good faith if they used adequate due diligence.
S Regulation 12(5)(g) :: The trustees shall not be held liable for acts done in good faith if they have exercised adequate due diligence.
@MFU/CUS/126 | 2 | 1 | The custody contract in the drawer
F Custody contract = Signed five years ago ; Trustees since then = Never looked at it ; Fees = Unchanged
Q Have the trustees done their job?
+ No. They must review it periodically
- Yes. A signed contract stands :: They still have to review it.
- Yes, as the fees didn't change :: The review is about unitholders' interests, not only fees.
- No. They must sign a new one yearly :: A review is required, not a new contract.
W Trustees must review custody service contracts from time to time and check that they serve unitholders.
S Regulation 12(5)(c) :: The trustees shall periodically review service contracts related to custody arrangements and ensure they serve the unitholders' interests.
@MFU/CUS/127 | 3 | 1 | A director in both places
F Custodian = 55 per cent owned by the sponsor ; Sponsor's net worth = ₹40,000 crore ; One person = Director of the custodian and of the asset manager
Q Can this custodian serve the fund?
+ No. A shared director rules it out
- Yes. The net worth test is met :: All five conditions must be met, not just this one.
- Yes. One director is a small number :: Not even one can be shared.
- No. The sponsor can't own any of it :: It can, if all the conditions are met.
W When the sponsor holds 50 per cent or more of the custodian, five conditions apply. One is that nobody is a director of both.
S Regulation 13(5)(d) :: no person is a director of both the custodian and the asset management company of a mutual fund
@MFU/CUS/128 | 2 | 1 | Who approves the contract?
F Custody agreement = Drafted by the custodian ; About to sign = The mutual fund ; Trustees = Haven't seen it
Q Can it be signed now?
+ No. The trustees come first
- Yes. The manager's approval is enough :: The trustees must approve the terms.
- Yes, if the terms are standard :: Approval is still needed.
- No. SEBI must approve it first :: SEBI is told about the appointment. It doesn't approve the contract.
W The mutual fund signs the custodian agreement only after the trustees approve the contract and terms.
S Regulation 14 :: upon approval of the trustees on the service contract and terms of appointment of the custodian, shall enter into a custodian agreement
@MFU/CUS/129 | 2 | 1 | What can the custodian hold?
F Mutual fund = Runs share, gold and silver schemes ; Custodian asked = "Do you hold metal as well as shares?"
Q What may be in the custodian's care?
+ All of the fund's assets
- Securities only :: Gold, silver and goods are included.
- Securities and gold, but not silver :: Silver is on the list too.
- Only what is in demat form :: Physical gold and silver are covered.
W The custodian keeps the fund's securities, goods, gold, silver and other assets, and any other custody services the trustees authorise.
S Regulation 5(7) :: the securities or goods or gold or gold related instruments or silver or silver related instruments or other assets of the mutual fund
@MFU/AMC/130 | 2 | 1 | Half the board
F Asset manager's board = Ten directors ; Not linked to the sponsor or trustees = Four ; Others = Sponsor's nominees
Q Is the board well formed?
+ No. At least five must be unlinked
- Yes. A third is enough :: The share is at least half.
- No. At least seven must be unlinked :: Two-thirds is the trustee company's rule.
- Yes. The sponsor owns the company :: Ownership doesn't change the rule.
W At least half of the asset manager's directors must have no link to the sponsor or the trustees.
S Regulation 16(2)(c) :: must comprise at least fifty per cent directors, who are not associates of the sponsor, or any of its subsidiaries, or the trustees.
@MFU/AMC/131 | 2 | 1 | From manager's board to trustee's board
F Person = Director of an asset manager ; Offer = A seat on another mutual fund's trustee company ; They plan = To keep both
Q Can they hold both seats?
+ No. The two don't mix
- Yes. It is a different mutual fund :: The bar covers the trustee company of any mutual fund.
- Yes, as an independent director :: Independence doesn't lift this bar.
- Yes, for one year :: No such period exists.
W An asset manager's directors can't sit on the board of any mutual fund's trustee company at the same time.
S Regulation 16(2)(d) :: shall not simultaneously serve on the board of a trustee company of any mutual fund.
@MFU/AMC/132 | 2 | 1 | A new owner arrives
F Asset manager = Being sold to a new owner ; Investor = Doesn't like the buyer ; Exit load = 1 per cent
Q Can the investor leave free of charge?
+ Yes, at NAV with no load
- No. The usual 1 per cent applies :: In a change of control no exit load can be charged.
- Yes, but only after a year :: The exit is offered with the change.
- No. They must stay until it is done :: They must be given a way out.
W A change of control needs approval from the trustees and SEBI, notice to unitholders, and a free exit at NAV.
S Regulation 17(c)(iv) :: at the prevailing Net Asset Value without incurring any exit load.
@MFU/AMC/133 | 2 | 1 | Whose yes is needed?
F Deal = Control of an asset manager will change ; Trustees = Have approved ; SEBI = Hasn't replied
Q Can the deal close?
+ No. SEBI must approve it as well
- Yes. The trustees' approval is enough :: Both approvals are needed.
- Yes, if unitholders are told :: Notice doesn't replace approval.
- No. Unitholders must vote first :: They get notice and an exit, not a vote.
W Control can change only after both the trustees and SEBI have approved.
S Regulation 17(c)(i) :: prior approval of the trustees and the Board has been obtained
@MFU/AMC/134 | 3 | 1 | Investors sack the manager
F Unitholders = Want to end the asset manager's appointment ; Voted in favour = 70 per cent ; Trustees = Neutral
Q Is the vote enough?
+ No. It needs 75 per cent
- Yes. A simple majority is enough :: A majority is what the trustee company's board needs.
- Yes. Two-thirds is enough :: The line is 75 per cent.
- No. Unitholders can't do this :: They can, at 75 per cent.
W Unitholders can end the asset manager's appointment by a resolution of at least 75 per cent. SEBI must approve the change too.
S Regulation 19(1)(d) :: by a resolution passed by at least seventy-five per cent of the unit holders.
@MFU/AMC/135 | 1 | 0 | The manager as trustee
F Asset manager = Wants to act as trustee of a mutual fund too ; Reason = Save costs ; Experience = Twenty years
Q Can it?
+ No. It can't be a trustee
- Yes, for its own funds only :: The bar covers any mutual fund.
- Yes, for other managers' funds :: The bar covers any mutual fund.
- Yes, with SEBI's approval :: The rule gives no such route.
W An asset manager can't act as trustee of a mutual fund. The trustee's job is to watch the manager.
S Regulation 21(a) :: not act as a trustee of a mutual fund
@MFU/AMC/136 | 2 | 1 | A side business
F Asset manager = Plans to open a chain of coffee shops ; Money = Its own ; Schemes = Not involved
Q Is this allowed?
+ No. It is outside its remit
- Yes, as it uses its own money :: Whose money it is doesn't matter.
- Yes, if it tells investors :: Disclosure doesn't widen what it can do.
- Yes, through a subsidiary :: Subsidiaries can do only the permitted activities too.
W Besides running schemes, an asset manager can do only management and advisory work for pooled assets and similar permitted work.
S Regulation 21(b) :: not undertake any business activities other than in the nature of management and advisory services provided to pooled assets
@MFU/AMC/137 | 2 | 1 | Paying itself twice
F Asset manager = Has ₹10 crore of its own in a scheme it runs ; Fee team = Charges the usual fee on it ; Investors = Pay the same rate
Q Can it charge a fee on its own money?
+ No. Its own investment is fee-free
- Yes, at the same rate as others :: No fee can be charged on it.
- Yes, at half the rate :: No rate is allowed.
- No. It can't invest in its schemes :: It must invest some money in them.
W The asset manager can't charge fees on its own investments in schemes it manages.
S Regulation 22(3)(d) :: shall not charge any fees on its own investments in a scheme of a mutual fund managed by it.
@MFU/AMC/138 | 2 | 1 | Naming a new director
F Asset manager = Appointed a director on 1 July ; Details filed = 25 July ; File holds = CV and other interests
Q Was the filing on time?
+ No. It had 15 calendar days
- Yes. It had 30 calendar days :: The limit is 15.
- No. It had 7 working days :: The limit is 15 calendar days.
- Yes. It is due half-yearly :: Half-yearly is for changes in directors' interests.
W A new director's details go to the trustees and SEBI within 15 calendar days of the appointment.
S Regulation 22(7)(b)(i)(a) :: detailed bio-data of all its directors, along with their interest in other companies, within 15 calendar days of their appointment
@MFU/AMC/139 | 2 | 1 | Friendly broker
F Broker = An associate of the sponsor ; Share of the fund's trades = 8 per cent this quarter ; Brokerage = Market rate
Q Is this within the limit?
+ No. The limit is 5 per cent
- Yes. The limit is 10 per cent :: 10 per cent is for a mutual fund lite.
- Yes. Fair brokerage is what counts :: The volume limit applies whatever the rate.
- Yes, if recorded in writing :: Written reasons help only for brokers with no link to the sponsor.
W Trades through a broker linked to the sponsor can't go above 5 per cent of the fund's trades, taken over three months.
S Regulation 22(5)(a)(i) :: does not, on average, exceed five percent of the aggregate value of securities purchased or sold by the mutual fund across all its schemes.
@MFU/AMC/140 | 3 | 0 | A busy outside broker
F Broker = No link to the sponsor ; Share of trades = 9 per cent this quarter ; Reasons = Not written down
Q What should the asset manager have done?
+ Told the trustees why
- Nothing. Outside brokers have no limit :: Above 5 per cent it must justify the choice.
- Stopped at 5 per cent :: It can go higher if it records why.
- Asked SEBI's approval :: The report goes to the trustees each quarter.
W An outside broker can handle more than 5 per cent if the reasons are recorded and reported to the trustees every quarter.
S Regulation 22(5)(a)(ii) :: provided that the justification for exceeding the limit is recorded in writing and reported to the trustees on a quarterly basis.
@MFU/AMC/141 | 2 | 1 | Hot tip on television
F Person = Works at an asset manager ; On air = Recommends a share ; Didn't mention = They own it
Q What went wrong?
+ The holding wasn't disclosed
- Staff can never speak on television :: They can, if they disclose their interest.
- Only fund managers may give advice :: The rule covers all employees.
- Nothing, as the tip was honest :: Honesty doesn't replace disclosure.
W Employees giving public advice on a security must disclose their own interest, and their family's and employer's too.
S Regulation 22(4)(e) :: unless a disclosure of his interest including long or short position in the said security has been made, while rendering such advice
@MFU/AMC/142 | 2 | 1 | The dealer's quarterly note
F Dealer = Follows the code of conduct ; Self-certificate last sent = Eight months ago ; Sent to = The trustees
Q How often is the certificate due?
+ Every quarter
- Every half-year :: The rule is quarterly.
- Every year :: The rule is quarterly.
- Only after a breach :: It is due regularly, with any exceptions listed.
W Dealers and fund managers certify to the trustees every quarter that they followed the code, or list the exceptions.
S Regulation 22(4)(c)(ii) :: submit a quarterly self-certification to the trustees confirming complied or listing exceptions
@MFU/AMC/143 | 2 | 1 | Running the fund from London
F Asset manager = Indian ; Idea = Move its fund managers to London ; Schemes = Buy only Indian shares
Q Can it run the schemes from there?
+ No. It must be done in India
- Yes, if SEBI is told :: Telling SEBI isn't enough.
- Yes, if the custodian stays in India :: The rule is about managing the money.
- Yes, for schemes above ₹500 crore :: Size doesn't matter.
W Fund management and trades must be done in India. The one exception is placing trades for overseas securities.
S Regulation 22(9)(f) :: shall not carry out its fund management operations or execution of transactions relating to mutual funds, outside the territory of India
@MFU/AMC/144 | 2 | 1 | A wrong price, a real loss
F Scheme = Valued a bond far too high ; Investor = Bought units at the wrong price ; Asset manager = "Markets move"
Q Who must make it good?
+ The asset manager and the sponsor
- The custodian :: The custodian doesn't value the scheme's bonds.
- Nobody. It is market risk :: A wrong valuation isn't market risk.
- The valuation agency alone :: The rule names the asset manager and sponsor.
W If wrong valuation treats an investor unfairly, the asset manager and the sponsor must compensate them.
S Regulation 22(9)(b)(ii) :: shall be liable to compensate affected investors and/or the scheme for any unfair treatment to an investor resulting from inappropriate valuation.
@MFU/AMC/145 | 2 | 1 | The compliance officer's call
F Compliance officer = Finds a breach ; Chief executive = "Let the board discuss it first" ; Next board meeting = In three weeks
Q What should the officer do?
+ Report it to SEBI now
- Wait for the board meeting :: The report must be immediate.
- Tell the custodian :: The report goes to SEBI.
- Report it in the annual report :: It can't wait that long.
W The compliance officer must report a breach to SEBI independently and at once.
S Regulation 22(4)(d) :: shall independently and immediately report any observed non-compliance to the Board.
@MFU/AMC/146 | 1 | 1 | Somewhere safe to speak up
F Dealer = Suspects front-running by a colleague ; Asset manager = Has no whistleblower policy ; Manager = "Just talk to me"
Q Is that good enough?
+ No. It must have a written policy
- Yes. Talking to a manager is enough :: A confidential, documented channel is required.
- Yes, for small asset managers :: Size makes no difference.
- No. SEBI must run the channel :: The asset manager sets it up.
W Every asset manager needs a written whistleblower policy with a confidential channel and protection for those who use it.
S Regulation 22(8)(c) :: shall establish, implement and maintain a documented whistle blower policy
@MFU/AMC/147 | 1 | 1 | Which registrar?
F Asset manager = Choosing a registrar for its schemes ; Firm offered = Cheap, but not registered with SEBI ; Work = Transfer of units
Q Can it hire this firm?
+ No. It must be registered
- Yes, as the trustees can watch it :: Oversight doesn't replace registration.
- Yes, for schemes in demat :: The rule covers all schemes.
- No. Only a bank can do this work :: A SEBI-registered registrar can.
W Registrars and share transfer agents used by a mutual fund must be registered with SEBI.
S Regulation 22(9)(a)(i) :: Registrars and share transfer agents appointed by the asset management company shall be registered with the Board.
@MFU/SCH/148 | 2 | 1 | Ready to launch?
F New scheme = Trustees have approved ; SEBI = Hasn't given final observations ; Advertising = Booked for Monday
Q Can the scheme launch on Monday?
+ No. SEBI comes first
- Yes. The trustees' approval is enough :: Both steps are needed.
- Yes, if the document has been filed :: Filing isn't enough.
- No. It must wait 90 days :: The rule has no 90-day wait.
W A scheme can launch only after the trustees approve it and SEBI gives its final observations on the offer document.
S Regulation 24(1)(ii) :: on receipt of Board’s final observations on the offer document filed with the Board.
@MFU/SCH/149 | 2 | 1 | How long might SEBI take?
F Offer document = Filed today ; Manager asks = "How long for SEBI's comments?"
Q Within how long may SEBI comment?
+ 21 working days
- 21 calendar days :: The rule counts working days here.
- 10 working days :: Ten working days is for AIF schemes.
- 45 calendar days :: The rule gives 21 working days.
W SEBI may give its observations within 21 working days of the filing.
S Regulation 24(2) :: The Board may issue observations, if any, within 21 working days from the date of filing of the offer document.
@MFU/SCH/150 | 1 | 1 | The missing leaflet
F Investor = Filling in a paper application ; Attached = Nothing else ; Agent = "You can read it online"
Q What should come with the paper form?
+ The Key Information Memorandum
- The full trust deed :: The deed isn't needed with the form.
- The last annual report :: That goes to existing investors.
- The mutual fund's custodian agreement :: Investors don't receive this with a form.
W Every paper application form must come with a Key Information Memorandum.
S Regulation 26 :: shall be accompanied by a Key Information Memorandum
@MFU/SCH/151 | 1 | 1 | Who gets the units?
F Unitholder = Lives alone ; Folio = No nominee ; Asset manager = Never offered the choice
Q What should the asset manager do?
+ Offer every unitholder the choice
- Nothing, unless asked :: It must offer the option itself.
- Name the closest relative :: The unitholder picks the nominee.
- Offer it only above ₹1 lakh :: The rule covers every unitholder.
W Every unitholder must be given the option to nominate, both for death and for being unable to act.
S Regulation 27(1) :: The asset management company shall provide to every unitholder an option
@MFU/SCH/152 | 2 | 1 | Who holds on the nominee's behalf?
F Unitholder = Has died ; Nominee = A friend ; Son = The legal heir
Q In what role does the friend get the units?
+ As trustee for the legal heir
- As the new owner :: A nominee holds them for the heir.
- As joint owner with the son :: The rule doesn't make them joint owners.
- As agent of the asset manager :: The nominee has no link to the asset manager.
W On death the units go to the nominee, who holds them as trustee for the legal heir.
S Regulation 27(1)(b) :: with whom the units held by the unitholder shall vest, as trustee on behalf of the legal heir, in the event of the death of the unitholder.
@MFU/SCH/153 | 2 | 1 | No way out until maturity
F Scheme = Investors can't buy or redeem daily ; Listing = Not planned ; Term = Three years
Q Must the scheme be listed?
+ Yes, on a recognised exchange
- No. Listing is optional for all schemes :: It is required where daily redemption isn't available.
- Only if it is an ETF :: ETFs must be listed too, but they aren't the only ones.
- Only after three years :: Investors need the exit during the term.
W A scheme without daily investment and redemption must be listed, so that investors have a way to sell.
S Regulation 29(2) :: Every scheme wherein daily investment and redemptions from the scheme is not available
@MFU/SCH/154 | 2 | 1 | Asking for the money early
F Scheme = Close-ended, three years ; Time run = Eighteen months ; Investor = Wants the fund to buy back units
Q Can the scheme buy them back?
+ No. Not before maturity
- Yes, with an exit load :: The rule bars early repurchase altogether.
- Yes, after one year :: No such early window exists.
- Yes, with the trustees' approval :: The trustees can't allow it.
W A close-ended scheme can't repurchase units before it matures. The investor can sell them on the exchange instead.
S Regulation 30(1) :: shall not be repurchased before the expiry of maturity period of such scheme.
@MFU/SCH/155 | 3 | 1 | Silence isn't consent
F Scheme = Close-ended, maturing, to be rolled over ; One investor = Hasn't replied ; Asset manager = "No reply means yes"
Q What happens to that investor's units?
+ They are redeemed at NAV on maturity
- They roll over with the rest :: Rolling over needs written consent.
- They are held until a reply comes :: They must be redeemed on maturity.
- They are redeemed at the issue price :: The price is based on NAV at maturity.
W Only unitholders who agree in writing are rolled over. The rest are redeemed in full at the NAV on the maturity date.
S Regulation 30(4) :: who have not given such written consent shall be redeemed in full at net asset value based price prevailing on the maturity date.
@MFU/SCH/156 | 2 | 1 | Too popular
F New scheme = Maximum of ₹1,000 crore ; Applications = ₹2,000 crore ; Asset manager = Wants to pick its favourites
Q How must units be allotted?
+ In proportion to each application
- First come, first served :: The rule is pro rata.
- By a lucky draw :: The rule is pro rata.
- To the largest investors first :: No group gets priority.
W If a scheme is oversubscribed, units are allotted pro rata.
S Regulation 32(2) :: In the event of over subscription, the allotment of units to unitholders shall be made on a pro-rata basis.
@MFU/SCH/157 | 2 | 1 | Not enough takers
F New scheme = Needs at least ₹10 crore ; Raised = ₹6 crore ; Manager = "We'll run it small"
Q What must happen?
+ The application money goes back
- The scheme starts small :: It missed its own minimum.
- The asset manager adds ₹4 crore :: The rule calls for a refund.
- The offer stays open until it fills :: The money must be refunded in the time SEBI sets.
W If a scheme doesn't raise its stated minimum, the money must be refunded.
S Regulation 32(3)(a) :: where the mutual fund fails to receive the minimum subscription amount
@MFU/SCH/158 | 2 | 1 | A new strategy by email
F Scheme = Will change its basic features ; Investors = Got an email ; Exit load = Still charged on those who leave
Q Has the asset manager done enough?
+ No. The exit must be free
- Yes. Email counts as written notice :: It does, but the free exit is missing.
- Yes, if the trustees approved :: Investors still need a free exit.
- No. Only a newspaper notice counts :: Email and SMS are allowed.
W A basic change needs written notice to each unitholder, details on the website and an exit at NAV with no exit load.
S Regulation 22(9)(c)(c) :: unit holders are given an option to exit at the prevailing Net Asset Value without any exit load.
@MFU/STM/159 | 1 | 1 | A quiet half-year
F Investor = Made no transactions from April to September ; Holdings = Three mutual funds ; Expects = No statement
Q What will the investor get?
+ A half-yearly statement
- A statement every month :: Monthly is for months with a transaction.
- Nothing until they transact :: A statement still comes every half-year.
- A statement once in two years :: It comes half-yearly.
W With no transaction in the six months ending September or March, investors get a half-yearly consolidated statement.
S Regulation 34(2) :: a consolidated account statement shall be issued on half yearly basis
@MFU/STM/160 | 2 | - | One investor, many funds
F Investor = Has units in six mutual funds ; Statement = One, covering all of them ; Question = How are they matched?
Q What is used to match the investor?
+ The Permanent Account Number
- The mobile number :: The rule uses the PAN.
- The bank account :: The rule uses the PAN.
- The folio number and date of birth :: Each fund has its own folios.
W Asset managers use the PAN to find the same investor across mutual funds.
S Regulation 34(3) :: shall identify common investor across mutual funds by their Permanent Account Number
@MFU/UNT/161 | 1 | - | A gift of units
F Unitholder = Wants to transfer units to a sister ; Scheme document = Says nothing against it ; Bank teller = "Units can't be transferred"
Q Is the teller right?
+ No. Units are freely transferable
- Yes. They can only be redeemed :: Transfer is allowed unless the scheme bars it.
- Yes, unless they are listed :: The rule isn't limited to listed units.
- No, but SEBI must approve each one :: No such approval is needed.
W Unless the scheme restricts it, units can be transferred freely.
S Regulation 35(1) :: Unless otherwise restricted or prohibited under the scheme, a unit shall be freely transferable.
@MFU/WND/162 | 2 | 1 | Telling the world
F Trustees = Decided to wind up a scheme ; Notice to SEBI and newspapers = Planned for next week ; Reason = "We need time to draft it"
Q Is next week soon enough?
+ No. Notice is due within one day
- Yes. They have 15 days :: The rule says one day.
- Yes. They have 45 days :: 45 days is for publishing the vote's results.
- No. It was due before the decision :: It follows the decision, within one day.
W Within one day the trustees must give notice to SEBI and in newspapers, saying why the scheme is being wound up.
S Regulation 36(3) :: the trustees shall, within one day, give notice disclosing the circumstances leading to the winding up of the scheme
@MFU/WND/163 | 3 | 1 | One vote each?
F Trustees = Want to wind up a scheme ; Vote = Unitholders are voting ; Investor A = 10,000 units ; Investor B = 100 units
Q How are the votes counted?
+ One vote for each unit
- One vote for each person :: The count goes by units.
- One vote for each ₹1 lakh :: The rule counts units, not money.
- Only holders above 1 per cent vote :: Every unitholder can vote.
W The trustees' decision needs a simple majority of those voting, with one vote per unit.
S Regulation 36(4) :: by simple majority of unitholders participating in the voting on the basis of one vote per unit
@MFU/WND/164 | 3 | 1 | The investors say no
F Trustees = Wanted to wind up a scheme ; Vote = Most units voted against ; Results = Published today
Q What happens to the scheme?
+ It reopens in two business days
- It is wound up anyway :: Without consent it must reopen.
- It stays frozen for 45 days :: It reopens on the second business day.
- SEBI takes it over :: The rule simply reopens it.
W If unitholders refuse, the scheme opens for business again from the second business day after the results.
S Regulation 36(5) :: the scheme shall be reopened for business activities with effect from the second business day following the publication of results of the voting.
@MFU/WND/165 | 2 | 1 | Selling while it winds up
F Scheme = Winding up, redemptions stopped ; Investor = Needs cash now ; Friend = "You're stuck"
Q Is there any way to sell?
+ Yes. The units must be listed
- No. All dealing stops :: Listing gives investors a way to sell.
- Yes. The custodian buys them :: The custodian doesn't buy units.
- Yes. The trustees must redeem them :: Redemption has stopped.
W Units of a scheme being wound up must be listed on an exchange, so holders who need cash can try to sell.
S Regulation 37(d) :: list the units of mutual fund scheme under winding up on a recognised stock exchange.
@MFU/WND/166 | 3 | 1 | The bills keep coming
F Scheme = Being wound up ; Bill 1 = Custodian's fee ; Bill 2 = The asset manager's advisory fee
Q Which bill can be charged as a winding up cost?
+ Only the custodian's fee
- Both bills :: Advisory fees don't count as winding up costs.
- Only the advisory fee :: It is the other way round.
- Neither, as the scheme has closed :: The custodian's fee can't be avoided, so it counts.
W Custody, audit and investor communication costs count as winding up costs. Advisory fees and distribution commission don't.
S Regulation 38(1)(d), Explanation :: The costs related to custodian fees, audit fees and investor communication are unavoidable till the schemes are wound-up
@MFU/WND/167 | 2 | 1 | Who is paid first?
F Scheme = Sold its assets in a winding up ; Money = ₹50 crore ; Still owed = ₹3 crore to brokers and others
Q Who is paid first?
+ Those the scheme owes money to
- Unitholders, by size of holding :: They are paid after the liabilities.
- The sponsor :: The sponsor has no first claim.
- Unitholders, in the order they joined :: They share in proportion, after liabilities.
W Liabilities come first, then the winding up costs. What is left goes to unitholders in proportion to their holdings.
S Regulation 38(1)(d)(i) :: first, utilised towards discharging all liabilities that are due and payable under the scheme
@MFU/INV/168 | 2 | 1 | Unlisted, but allowed
F Scheme = Money market scheme ; Buying = Unlisted treasury bills ; Trainee = "Everything must be listed"
Q Can the scheme buy them?
+ Yes. This paper is exempt
- No. Every holding must be listed :: Government securities and most money market instruments are exempt.
- Yes, up to 5 per cent :: No such limit is in this rule.
- Only if they are rated :: The exemption doesn't depend on a rating.
W Shares and bonds must be listed or about to be. Unlisted government securities and money market instruments are exempt, except commercial papers.
S Sixth Schedule, para 1(a) :: unlisted Government Securities and money market instruments other than commercial papers
@MFU/INV/169 | 3 | 1 | The one money market exception
F Scheme = Liquid scheme ; Offered = An unlisted commercial paper ; Dealer = "Money market paper is exempt"
Q Can the scheme buy it?
+ No. Commercial papers must be listed
- Yes. It is a money market instrument :: It is, but it is the one carved out.
- Yes, if it matures in 91 days :: The term doesn't matter.
- Yes, if it is rated A1+ :: The rating doesn't matter here.
W Unlisted money market instruments are allowed, but not commercial papers. Those must be listed or about to be.
S Sixth Schedule, para 1(a) :: money market instruments other than commercial papers
@MFU/INV/170 | 2 | 1 | Charging twice
F Scheme A = Invests ₹50 crore in Scheme B ; Both = Run by the same asset manager ; Fee team = Charges a fee on it in Scheme A too
Q Can Scheme A charge fees on that money?
+ No. Such investments carry no fee
- Yes, at half the usual rate :: No fee is allowed on it.
- Yes, if B belongs to another fund :: The rule covers both cases.
- No. A scheme can't buy another :: It can, within SEBI's limits.
W A scheme can invest in another scheme, but it can't charge fees on that money. Funds of funds follow their own rule.
S Sixth Schedule, para 3 :: A scheme may invest in another scheme under the same mutual fund or any other mutual fund without charging any fees
@MFU/INV/171 | 2 | 1 | Can a scheme buy a fund of funds?
F Scheme = An ordinary equity scheme ; Wants to buy = Units of a fund of funds ; Amount = 2 per cent of assets
Q Can it?
+ No. No scheme can buy one
- Yes, up to 5 per cent :: No share is allowed.
- Yes, if both have one manager :: The manager makes no difference.
- Only funds of funds are barred :: The bar covers every scheme.
W No scheme of a mutual fund can invest in a fund of funds.
S Sixth Schedule, para 4 :: No scheme of a mutual fund shall make any investment in any fund of funds scheme.
@MFU/INV/172 | 2 | - | A tiny loan in the bond market
F Mutual fund = Debt scheme ; Law = Every such fund supports one special AIF ; Purpose = To buy bonds when markets freeze
Q What must the fund put money into?
+ The Corporate Debt Market Development Fund
- The stock exchange's Investor Protection Fund :: That one compensates investors.
- The Investor Education and Protection Fund :: That one holds government sale proceeds.
- A liquid scheme of its own :: The rule names a particular outside fund.
W Mutual funds put a set share of certain schemes' assets into this fund. Asset managers put in money too.
S Regulation 40(1) :: in the units of the Corporate Debt Market Development Fund.
@MFU/INV/173 | 2 | 1 | Waiting for the right share
F Scheme = Equity scheme ; Cash = ₹100 crore not yet invested ; Treasurer = Suggests a bank deposit
Q Where can the money wait?
+ A short-term bank deposit
- A loan to the sponsor :: A mutual fund can't give loans.
- A five-year bank deposit :: It must be short term.
- Units of a private AIF :: That isn't the parking place the rule names.
W Money waiting to be invested can sit in short-term deposits of scheduled commercial banks, under SEBI's guidelines.
S Sixth Schedule, para 8 :: a mutual fund may invest them in short term deposits of schedule commercial banks
@MFU/INV/174 | 2 | 1 | Derivatives over the counter
F Scheme = Wants a futures position ; Bank = Offers a private contract ; Exchange = Has a similar contract
Q Which contract can the scheme use?
+ The one on the exchange
- The bank's private contract :: Derivatives must be on a recognised exchange.
- Either one :: Only the exchange route is open.
- Neither. Schemes can't use derivatives :: They can, within SEBI's framework.
W A mutual fund may use derivatives on a recognised stock exchange, within SEBI's framework.
S Regulation 41(6) :: The mutual fund may enter into derivatives transactions on a recognized stock exchange
@MFU/NAV/175 | 1 | 2 | A simple sum
F Scheme's net assets = ₹200 crore ; Units outstanding = 10 crore ; Asked for = NAV per unit
Q What is the NAV?
+ ₹20
- ₹2 :: Divide ₹200 crore by 10 crore units.
- ₹200 :: That is the net assets in crore, not per unit.
- ₹10 :: That is the number of units in crore.
W NAV is the scheme's net assets divided by the units outstanding on that day.
S Regulation 43 :: by dividing the net assets of the scheme, computed in terms of valuation norms specified by the Board, by the number of units outstanding on the date of valuation.
@MFU/NAV/176 | 2 | 1 | The dividend that wasn't paid yet
F Scheme = Holds listed shares ; Dividend declared = 5 May ; Shares go ex-dividend = 20 May
Q When is the dividend booked as income?
+ 20 May, the ex-date
- 5 May, the declaration date :: That is the date for unlisted shares.
- The day the cash arrives :: Income is booked before the cash comes.
- 31 March, the year end :: It goes by the ex-dividend date.
W For listed shares, dividend income is booked when the share goes ex-dividend. For unlisted ones it is the declaration date.
S Eighth Schedule, para (b) :: on the date the share is quoted on an ex-dividend basis.
@MFU/NAV/177 | 2 | 0 | Trade day or settlement day?
F Scheme bought shares = 31 March ; Settlement = 1 April ; Financial year ends = 31 March
Q In which year is the purchase recorded?
+ The year ending 31 March
- The next year :: That would use the settlement date.
- Half in each year :: A trade is recorded once.
- Whichever suits the scheme :: The rule fixes it.
W Purchases and sales are recorded on the trade date, not the settlement date.
S Eighth Schedule, para (e) :: should be recognised as of the trade date and not as of the settlement date
@MFU/NAV/178 | 3 | 1 | The interest hidden in the price
F Scheme = Bought a bond between interest dates ; Paid to seller = Price plus interest so far ; Accountant = Adds both to cost
Q Is the interest part of the cost?
+ No. It goes to interest recoverable
- Yes. It was part of what was paid :: The rule keeps it separate.
- Yes, if it is under 1 per cent :: No such line exists.
- No. It is charged to the asset manager :: It is the scheme's money, to be recovered.
W Interest paid up to the purchase date isn't part of the bond's cost. It is booked as interest recoverable.
S Eighth Schedule, para (c) :: must not be treated as a cost of purchase but must be debited to Interest Recoverable Account.
@MFU/NAV/179 | 2 | 1 | Which cost do we use?
F Scheme = Bought the same share at three prices ; Now = Selling half ; Trainee = "Use the oldest price"
Q Which method gives the cost?
+ Weighted average cost
- First in, first out :: The rules require the weighted average.
- Last in, first out :: The rules require the weighted average.
- The highest price paid :: The rules require the weighted average.
W Holding cost and gains or losses are worked out using the weighted average cost.
S Eighth Schedule, para (d) :: the “weighted average cost” method must be followed.
@MFU/NAV/180 | 2 | 1 | Bonus shares are coming
F Company = Announced bonus shares ; Shares trade ex-bonus from = Next Monday ; Scheme = Wants to book them today
Q When can the scheme book the bonus shares?
+ When the shares trade ex-bonus
- On the day they are announced :: That is too early.
- When they reach the demat account :: The rule uses the ex-bonus date.
- At the end of the month :: The rule uses the ex-bonus date.
W Bonus shares are recorded only once the original shares trade ex-bonus on the exchange. Rights work the same way.
S Eighth Schedule, para (f) :: recognised only when the original shares on which the bonus entitlement accrues are traded on the stock exchange on an ex-bonus basis.
@MFU/VAL/181 | 2 | 1 | A brand-new instrument
F Scheme = Wants a new kind of bond ; Valuation method = Not agreed yet ; Dealer = "Buy now, value later"
Q Can the scheme buy it now?
+ No. It needs a method first
- Yes. The price paid is the value :: A method must exist before buying.
- Yes, up to 1 per cent :: No small amount is allowed.
- No. New instruments are banned :: They are fine once a method is approved.
W A scheme can buy a new type of asset only after the asset manager's board has approved how to value it.
S Seventh Schedule, para (c) :: shall be made only after the valuation methodologies for such securities are established and approved by the Board of the asset management company.
@MFU/VAL/182 | 3 | 1 | Guidelines or fairness?
F SEBI's valuation guideline = Gives one price ; Principles of fair valuation = Point to a lower one ; Asset manager = Must choose
Q Which one wins?
+ The principles of fair valuation
- SEBI's valuation guideline :: When they conflict, the principles win.
- The average of the two :: The rule picks one.
- Whichever is higher :: The rule doesn't choose by size.
W If the two conflict, the principles of fair valuation prevail.
S Seventh Schedule, para (j) :: the Principles of Fair Valuation shall prevail.
@MFU/VAL/183 | 2 | 1 | When was it last checked?
F Valuation policy = Written three years ago ; Independent auditor's last review = Three years ago ; Markets = Much changed
Q How often must the auditor review it?
+ At least once a year
- Once in every three years :: It must be yearly at least.
- Every quarter :: The minimum is once a year.
- Only when SEBI asks :: It is a regular duty.
W An independent auditor must review the valuation policy at least once every financial year.
S Seventh Schedule, para (f) :: shall be regularly reviewed (at least once in a Financial Year) by an independent auditor
@MFU/EXP/184 | 2 | 1 | Who pays for the launch?
F New scheme = Launch cost ₹80 lakh ; Units = Allotted yesterday ; Accountant = Wants to charge the scheme
Q Who pays the launch cost?
+ The asset manager, trustees or sponsor
- The scheme :: Launch costs can't be charged to it.
- The new investors, equally :: Investors can't be charged for it.
- The scheme, spread over its first five years :: Spreading the cost isn't allowed either.
W Everything spent on a new fund offer up to allotment is paid by the asset manager, trustees or sponsor.
S Regulation 66(3) :: shall be borne by the asset management company or trustees or sponsor.
@MFU/EXP/185 | 2 | 1 | Can the custodian's bill go to the scheme?
F Bill = Custodian's fee for the month ; Scheme = Open-ended equity ; Accountant = "Is this the manager's cost?"
Q Can the scheme pay it?
+ Yes. It is a scheme expense
- No. The asset manager must pay it :: Custody is on the list of scheme expenses.
- No. The trustees must pay it :: Custody is on the list of scheme expenses.
- Only while winding up :: It is a regular running cost.
W Custodian fees are on the list of recurring expenses a scheme can be charged, within the overall limit.
S Regulation 66(5)(f) :: custodian fees
@MFU/EXP/186 | 3 | 0 | The passive price cap
F Scheme = Index fund ; Base expense ratio = 1.05 per cent ; Marketing = "Still cheap"
Q Is the ratio within the limit?
+ No. The limit is 0.90 per cent
- Yes. The limit is 2.10 per cent :: 2.10 per cent is the top slab for equity schemes.
- No. The limit is 0.20 per cent :: The cap is higher than that.
- Yes. The limit is 1.85 per cent :: That is the first slab for non-equity schemes.
W The base expense ratio of an index fund or ETF can't go above 0.90 per cent of daily net assets.
S Regulation 66(7)(b) :: Index fund scheme or exchange traded fund 0.90%
@MFU/EXP/187 | 3 | 1 | The first ₹500 crore
F Scheme = Open-ended equity, actively managed ; Net assets = ₹400 crore ; Base expense ratio = 2.25 per cent
Q Is the ratio within the limit?
+ No. The limit is 2.10 per cent
- Yes. The limit is 2.25 per cent :: The first slab is now 2.10 per cent.
- No. The limit is 1.85 per cent :: That is for schemes that aren't equity oriented.
- Yes. The limit is 2.50 per cent :: The first slab is 2.10 per cent.
W On the first ₹500 crore of net assets, the base limit is 2.10 per cent for equity schemes and 1.85 per cent for others.
S Regulation 66(7)(c) :: on the first … 2.10% … 1.85% … Rs.500 crores of … the daily net … assets
@MFU/EXP/188 | 2 | 0 | The fixed-term equity scheme
F Scheme = Close-ended, equity oriented ; Question = Highest base expense ratio
Q What is the limit?
+ 1.00 per cent
- 0.80 per cent :: That is for other close-ended schemes.
- 2.10 per cent :: That is the first slab for open-ended equity schemes.
- 0.90 per cent :: That is for index funds and ETFs.
W Close-ended schemes can charge a base expense ratio of up to 1.00 per cent if equity oriented and 0.80 per cent if not.
S Regulation 66(7)(a) :: Equity oriented scheme(s) 1.00%
@MFU/EXP/189 | 3 | 1 | Brokerage on top
F Scheme = Paid brokerage of 0.10 per cent on share trades ; Market = Cash market ; Accountant = Charges it all above the base ratio
Q How much can sit above the base ratio?
+ 0.06 per cent of the trade value
- All 0.10 per cent :: Only part of it can.
- 0.02 per cent of the trade value :: That is for derivatives.
- None of it :: Up to the limit can be charged on top.
W Brokerage up to 0.06 per cent of cash trades and 0.02 per cent of derivatives can be charged above the base ratio. Anything more counts within it.
S Regulation 66(9) :: subject to a maximum of 0.06 per cent of trade value in case of cash market transactions and 0.02 per cent of trade value in case of derivatives transactions.
@MFU/EXP/190 | 2 | 1 | Over the limit
F Scheme = Spent more than its base expense limit ; Extra = ₹30 lakh ; Asset manager = "Investors can absorb it"
Q Who pays the extra?
+ The asset manager, trustees or sponsor
- The unitholders :: They can't be charged above the limit.
- The custodian :: The custodian isn't responsible for this.
- Investors who join in the next financial year :: It can't be carried forward to investors.
W Spending above the base limit falls on the asset manager, the trustees or the sponsor.
S Regulation 66(2) :: Any expenditure in excess of the base limits specified in these regulations shall be borne by the asset management company or the trustees or sponsors.
@MFU/EXP/191 | 1 | 1 | A new kind of fee
F Asset manager = Wants a "loyalty fee" from investors ; Amount = ₹100 a year ; Disclosure = Full
Q Can it charge this?
+ No. It isn't on the list
- Yes, as it is disclosed :: Disclosure doesn't create a new charge.
- Yes, as it is small :: Size doesn't matter.
- Yes, with the trustees' consent :: The trustees can't add a charge.
W Investors can be charged only the base ratio, brokerage, transaction costs, taxes and levies, and the exit load.
S Regulation 67(2) :: No charges other than the base expense ratio, brokerage cost, transaction cost, statutory levy and exit load
@MFU/REP/192 | 2 | 1 | The annual report
F Financial year ended = 31 March ; Annual report sent = 20 August ; Asset manager = "We have six months"
Q Was it sent in time?
+ No. It was due within four months
- Yes. Six months is the limit :: The limit is four months.
- No. It was due within one month :: One month is for half-yearly results.
- Yes. There is no limit :: There is one: four months.
W The scheme's annual report or its summary must reach unitholders within four months of the year end.
S Regulation 70(1)(a) :: to all unitholders within four months from the date of closure of the relevant financial year
@MFU/REP/193 | 2 | 1 | The half-year numbers
F Half-year ended = 30 September ; Results on the website = Not yet ; Today = 25 October
Q When must they be up?
+ By the end of October
- By the end of November :: The limit is one month.
- By the end of December :: The limit is one month.
- Only after an audit :: They are unaudited results.
W Unaudited half-yearly results go on the website within one month of 30 September and 31 March.
S Regulation 70(2)(a) :: within one month from the close of each half-year ending on 31st March and 30th September, host the unaudited financial results
@MFU/REP/194 | 1 | 1 | Paper, please
F Unitholder = Asks for a paper copy ; Document = The summary of the annual report ; Asset manager = Wants ₹200
Q Can it charge for the summary?
+ No. The summary is free on request
- Yes, a small fee is fine :: A small fee is allowed only for the full report.
- Yes, but only the postage :: No cost at all can be charged.
- No, and it needn't send it :: It must send it when asked.
W A paper copy of the abridged summary is free if a unitholder asks. The full report may carry a small fee.
S Regulation 70(1)(c) :: without any cost, if a request is received from a unitholder.
@MFU/REP/195 | 1 | 1 | A complaint from March
F Investor = Complained on 2 March ; Today = 30 March ; Asset manager = "We're nearly done"
Q Is the asset manager late?
+ Yes. It had 21 calendar days
- No. It has 30 calendar days :: The limit is 21.
- No. It has 21 working days :: The rule counts calendar days.
- Yes. It had 7 calendar days :: The limit is 21.
W Complaints must be settled promptly and within 21 calendar days of receipt.
S Regulation 71(1) :: not later than twenty-one calendar days from the date of receipt of the grievance
@MFU/REP/196 | 2 | 1 | Clearing the archive
F Asset manager = Clearing old scheme records ; Age = Six years ; Storage = Full
Q Can the records go?
+ No. They stay for eight years
- Yes. Five years is enough :: Five years is the usual AIF rule.
- No. They stay for ten years :: The rule says eight.
- Yes, if scanned copies exist :: The records must be kept for the full period.
W An asset manager must keep its books, records and documents for at least eight years.
S Regulation 72(5) :: for a minimum period of eight years.
@MFU/REP/197 | 3 | 1 | Two rulebooks disagree
F Accounting standard (Ind AS) = Says one thing ; Mutual Fund Regulations = Say another ; Accountant = Must pick
Q Which one does the scheme follow?
+ The Mutual Fund Regulations
- Ind AS :: The regulations win where they conflict.
- Whichever gives the higher NAV :: The NAV doesn't decide it.
- Whatever the auditor prefers :: The rule settles it.
W Scheme accounts follow Ind AS, but where the two conflict, the SEBI regulations win.
S Regulation 72(4) :: the asset management companies shall follow the requirements specified under these regulations.
@MFU/INS/198 | 2 | 1 | Notice at the door
F SEBI = Plans a normal inspection of an asset manager ; Notice given = Five calendar days ; Special order = None
Q Is the notice long enough?
+ No. It must be ten calendar days
- Yes. Five days is enough :: The minimum is ten.
- No. It must be thirty calendar days :: The minimum is ten.
- Yes. No notice is ever needed :: Skipping it needs a written order.
W SEBI gives at least ten calendar days' notice, unless it orders in writing that notice would hurt unitholders.
S Regulation 75(1) :: give notice of not less than ten calendar days’ to the mutual fund or asset management company or trustees
@MFU/SIF/199 | 2 | 1 | A small cheque for a special fund
F Product = Specialized Investment Fund ; Investor = Not accredited ; Total across its strategies = ₹6 lakh
Q Can the fund accept it?
+ No. The minimum is ₹10 lakh
- Yes. Mutual funds have no minimum :: This product has one.
- No. The minimum is ₹50 lakh :: ₹50 lakh is the PMS minimum.
- No. The minimum is ₹1 crore :: ₹1 crore is the AIF minimum.
W A Specialized Investment Fund needs at least ₹10 lakh from each investor across all its strategies. Accredited investors are exempt.
S Regulation 49(1) :: shall not accept an investment amount of less than ten lakh rupees from any investor except an accredited investor
@MFU/SIF/200 | 2 | 1 | A new trust for the new product?
F Mutual fund = Approved to launch a Specialized Investment Fund ; Lawyer = "Set up a second trust" ; Cost = High
Q Is a second trust needed?
+ No. The existing one will do
- Yes, for each strategy :: The rule says no separate trust is needed.
- Yes, one for the whole product :: The rule says no separate trust is needed.
- Only if SEBI is asked :: The rule itself settles it.
W A registered mutual fund doesn't need a separate trust to launch these strategies.
S Regulation 48(2) :: shall not be required to establish a separate trust for launching any investment strategy under the Specialized Investment Fund.
@MFU/SIF/201 | 2 | 1 | Same logo, same website
F Specialized Investment Fund = Shown on the mutual fund's page ; Label = Looks like any other scheme ; Asset manager = "It's all one family"
Q Is this presentation fine?
+ No. It needs its own clear identity
- Yes. It is run by the same company :: Investors must be able to tell them apart.
- Yes, if the risk is in small print :: The two must be clearly distinct.
- No. It can't mention the sponsor at all :: SEBI sets guidelines for using the brand name.
W The asset manager must keep this product's identity separate from the mutual fund's.
S Regulation 53(1) :: shall ensure that the Specialized Investment Fund has distinct identification, separate from that of the mutual fund
@MFU/LIT/202 | 2 | 0 | Only passive schemes
F New sponsor = Wants to run only index funds and ETFs ; Usual rules = Feel heavy ; Question = Is there a lighter licence?
Q What can the sponsor apply for?
+ A mutual fund lite registration
- An AIF registration :: AIFs raise money privately.
- A portfolio manager licence :: That is for managing clients' own portfolios.
- Nothing lighter exists :: The rules have a lighter category.
W Mutual fund lite is for sponsors who run only index funds, ETFs, funds of funds and similar schemes.
S Regulation 2(1)(hh) :: has only such index funds, exchange traded funds, fund of funds or other mutual fund schemes as may be specified by the Board
@MFU/LIT/203 | 3 | 1 | The lite trustee
F Fund = Mutual fund lite ; Proposed trustee = A SEBI-registered debenture trustee ; Already serves = Two other lite funds
Q Can it act for this fund too?
+ Yes. It can serve more than one
- No. One fund at a time :: That limit is for ordinary mutual funds.
- No. Debenture trustees don't qualify :: They are the ones named for lite funds.
- Yes, up to a limit of three :: The rule sets no number.
W A debenture trustee can be the trustee of more than one mutual fund lite.
S Regulation 61(1) :: A debenture trustee may be appointed as a trustee of more than one mutual fund lite.
@MFU/LIT/204 | 3 | 1 | Who approves a lite scheme?
F Fund = Mutual fund lite ; New index scheme = Approved by the asset manager's board ; Offer document = Filed with SEBI
Q Does it also need the trustees' approval?
+ No. The board's approval is enough
- Yes. Trustees approve every scheme :: That is the rule for ordinary mutual funds.
- Yes, and the custodian's too :: The custodian never approves schemes.
- No. It needs no approval at all :: The asset manager's board must approve it.
W A lite scheme needs approval from the asset manager's board and a filed offer document.
S Regulation 65 :: approved by the board of directors of the mutual fund lite asset management company and a copy of the offer document has been filed with the Board.
@MFU/LIT/205 | 3 | 1 | Moved out, not back
F Sponsor = Moved its index funds to its new mutual fund lite ; Old mutual fund = Wants to launch a new index fund ; Demand = High
Q Can the old mutual fund launch it?
+ No. The lite fund does that
- Yes. It is still registered :: After the move it can't launch eligible passive schemes.
- Yes, after one year :: No time limit lifts the bar.
- Yes, with the trustees' approval :: The trustees can't allow it.
W Once passive schemes move to a lite fund, the old mutual fund can't launch new ones that would qualify as lite schemes.
S Regulation 58(3) :: the existing mutual fund shall not launch any passive schemes that are eligible as mutual fund lite schemes after such transfer.
@MFU/COD/206 | 2 | 1 | Selling today, buying back tomorrow
F Date = 31 March ; Dealer = Sells a bond to a friend's fund ; Side deal = Buy it back in April
Q Is this allowed?
+ No. The code bans it
- Yes, if the price is fair :: The understanding to buy back is the problem.
- Yes, to meet redemptions :: The code names that purpose and still bars it.
- Yes, if both funds agree :: Their agreement is exactly what is banned.
W Dealers can't sell at a month or quarter end with an understanding to buy back later, whatever the purpose.
S Fourth Schedule, Part B, para 3(b)(xiii) :: not sell securities to a third party at the month/quarter end with an understanding to purchase the same at a later date for any purpose
@MFU/COD/207 | 1 | 1 | A quick call from a private phone
F Dealer = Agrees a trade during market hours ; Used = A personal phone, not recorded ; Price = Fair
Q What is wrong here?
+ The line wasn't recorded
- Trades can't be agreed by phone :: They can, on a recorded channel.
- Nothing, as the price is fair :: The channel still matters.
- Only fund managers may take calls :: Dealers can, on recorded lines.
W During market hours, fund managers and dealers must use recorded channels. Face-to-face talks are the exception.
S Fourth Schedule, Part B, para 2(b) :: conduct all communication during market hours through recorded modes and channels
@MFU/COD/208 | 2 | 1 | Why did you buy it?
F Fund manager = Bought ₹20 crore of a share ; Written record = "Bought" ; Reasons given = None
Q Is that record enough?
+ No. The reasons are missing
- Yes. The trade itself is recorded :: The rule wants the justification.
- Yes, for trades under ₹50 crore :: The rule sets no size.
- No. The trustees must sign it :: The fund manager records it. Trustees needn't sign.
W Fund managers must write down each decision to buy or sell, with detailed reasons.
S Fourth Schedule, Part B, para 3(a)(ii) :: record in writing, the decision of buying or selling specific securities together with the detailed justifications for such decisions
@MFU/FEE/209 | 2 | 0 | The entry ticket
F Applicant = New mutual fund ; SEBI = Ready to register it ; Question = Registration fee
Q How much is the registration fee?
+ ₹25 lakh
- ₹5 lakh :: That is the application fee.
- ₹15 lakh :: That is a Category III AIF's fee.
- ₹50 lakh :: That is the most a filing can cost.
W A mutual fund pays ₹5 lakh to apply and ₹25 lakh to register.
S First Schedule, Part A :: Registration fees payable by mutual Rupees twenty five lakhs
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = P(T, "MF", "SEBI (Mutual Funds) Regulations, 2026, ", "MF Regs 2026, ", "BDACCADBDBCAACBDBADC")
