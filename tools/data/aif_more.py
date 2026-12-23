"""More AIF cases (chapter AIF), December 2026, from the SEBI (AIF) Regulations 2012, amended to 15 October 2026. Card format: see cards.py.
Every quote is verbatim with amendment-footnote markers removed; tools/check_quotes.py aif_more DIR compares them. Merge with tools/add_cases.py."""
import os, runpy
T = """
@AIF/ACC/101 | 2 | 1 | Rich in shares, not in salary
F Investor = An individual ; Yearly income = ₹60 lakh ; Net worth = ₹8 crore, ₹5 crore of it in financial assets
Q Can this person be an accredited investor?
+ Yes. The net worth test is met
- No. Income must also be ₹2 crore :: The ₹2 crore income test is a separate way in. Either one is enough.
- No. Net worth must be ₹50 crore :: ₹50 crore is the test for companies and LLPs.
- Yes, whatever the financial assets :: At least ₹3.75 crore must be in financial assets. Here it is ₹5 crore.
W A person can qualify on net worth alone: at least ₹7.5 crore, with at least ₹3.75 crore of it in financial assets.
S Regulation 2(1)(ab)(i)(B) :: net worth of at least seven crore fifty lakh rupees, out of which not less than three crores seventy-five lakh rupees is in the form of financial assets
@AIF/ACC/102 | 1 | 1 | The high earner
F Investor = An individual ; Yearly income = ₹2.4 crore ; Net worth = ₹3 crore
Q Does the income alone qualify them as an accredited investor?
+ Yes. ₹2 crore a year is enough
- No. Net worth must reach ₹5 crore too :: That pairing is for people earning ₹1 crore or more.
- No. Income must be ₹5 crore :: The line is ₹2 crore.
- No. Only companies can be accredited :: Individuals, families, firms and trusts can be too.
W Yearly income of at least ₹2 crore is enough by itself.
S Regulation 2(1)(ab)(i)(A) :: annual income of at least two crore rupees
@AIF/ACC/103 | 3 | 2 | A bit of both
F Investor = An individual ; Yearly income = ₹1.2 crore ; Net worth = ₹5.5 crore, ₹2 crore of it in financial assets
Q Do they pass on the mixed income and net worth test?
+ No. Financial assets are too low
- Yes. Both headline figures are met :: The test has a third part: ₹2.5 crore must be in financial assets.
- No. Income is too low :: ₹1 crore is enough for the mixed test.
- No. Net worth is too low :: ₹5 crore is enough for the mixed test.
W The mixed test needs income of ₹1 crore, net worth of ₹5 crore and at least ₹2.5 crore of that in financial assets. ₹2 crore falls short.
S Regulation 2(1)(ab)(i)(C) :: annual income of at least one crore rupees and minimum net worth of five crore rupees, out of which not less than two crore fifty lakh rupees is in the form of financial assets
@AIF/ACC/104 | 2 | 1 | The company with a big balance sheet
F Investor = An Indian company, not an LLP ; Net worth = ₹35 crore ; Securities market exposure = ₹22 crore
Q Can the company be an accredited investor?
+ Yes, on its market exposure
- No. Net worth must be ₹50 crore :: ₹50 crore is one way in. ₹20 crore of market exposure is another.
- Yes, on its net worth :: ₹35 crore is below the ₹50 crore line.
- No. Exposure must be ₹50 crore :: The exposure line is ₹20 crore.
W A company qualifies with net worth of ₹50 crore or securities market exposure of ₹20 crore. It needs only one.
S Regulation 2(1)(ab)(iii) :: in case of a body corporate other than a limited liability partnership, has net worth of at least fifty crore rupees or securities market exposure of at least twenty crore rupees
@AIF/ACC/105 | 2 | 0 | The overseas investor
F Investor = A company resident outside India ; Accreditation certificate = None ; Net worth = Not checked
Q How is it treated for accreditation?
+ It is deemed accredited
- It needs a certificate first :: Persons resident outside India are on the deemed list.
- It can never be accredited :: The rules treat it as accredited automatically.
- It needs net worth of ₹50 crore :: The test isn't applied to deemed accredited investors.
W Persons resident outside India are treated as accredited investors, alongside governments, qualified institutional buyers and multilateral agencies.
S Regulation 2(1)(ab), proviso :: Persons Resident Outside India as defined under Foreign Exchange Management Act, 1999
@AIF/ACC/106 | 3 | 1 | One partner short
F Investor = A partnership firm under the 1932 Act ; Partners = Three; two are accredited-level, one is not ; Firm's net worth = ₹80 crore
Q Is the firm an accredited investor?
+ No. Every partner must qualify
- Yes. The firm's net worth passes :: For a partnership firm the test looks at each partner.
- Yes. Two of three is a majority :: A majority isn't enough. Each partner must qualify.
- No. Firms can never be accredited :: They can, if each partner meets the test.
W A partnership firm qualifies only if each partner independently meets the conditions.
S Regulation 2(1)(ab)(v) :: in case of a partnership firm set up under the Indian Partnership Act, 1932, each partner independently meets the eligibility criteria for accreditation
@AIF/ACC/107 | 2 | 2 | Everyone in the room is accredited
F Scheme = Every outside investor is accredited ; Also invested = Two employees of the manager ; The employees = Not accredited
Q Can it still be an "Accredited Investors only fund"?
+ Yes. The manager's staff don't count
- No. Every single investor must be accredited :: The manager, sponsor, and their staff and directors are left out of the test.
- Yes, if the staff hold under 5 per cent :: The rule sets no percentage.
- No. Staff can't invest in such a fund :: They can. The definition allows for them.
W The test looks at each investor other than the manager, the sponsor, and the fund's or manager's employees and directors.
S Regulation 2(1)(ac) :: in which each investor other than the Manager, Sponsor, employees or directors of the Alternative Investment Fund or employees or directors of the Manager, is an Accredited Investor
@AIF/ACC/108 | 2 | 2 | How large is a large value fund?
F Fund = "Large value fund for accredited investors" ; Investor = Accredited ; Cheque = ₹20 crore
Q Is the cheque big enough?
+ No. It must be at least ₹25 crore
- Yes. ₹20 crore is the minimum :: ₹20 crore is the smallest size for a whole ordinary scheme.
- No. It must be at least ₹70 crore :: ₹70 crore was the older line, now ₹25 crore for this fund.
- Yes. Accredited investors have no minimum :: That holds for ordinary schemes, not for a large value fund.
W In a large value fund each investor must be accredited and put in at least ₹25 crore. The manager, sponsor and their staff are left out.
S Regulation 2(1)(pa) :: is an accredited investor and invests not less than twenty-five crore rupees
@AIF/DEF/109 | 2 | 0 | The family trust
F Pool = A trust set up for the settlor's relatives ; Invests in = Unlisted shares ; Outside investors = None
Q Does it have to register as an AIF?
+ No. Family trusts are left out
- Yes. It invests in unlisted shares :: What it buys doesn't matter. Family trusts for relatives are excluded.
- Yes, once it crosses ₹20 crore :: There is no size line for this exclusion.
- Only if a manager is paid :: The exclusion doesn't turn on fees.
W A family trust for relatives isn't an AIF. Neither are ESOP trusts, employee welfare trusts and holding companies.
S Regulation 2(1)(b), proviso (i) :: family trusts set up for the benefit of ‘relatives’ as defined under Companies Act, 2013
@AIF/DEF/110 | 2 | 1 | Is it an associate?
F Company = Runs a warehouse ; Shares = The fund's manager holds 18 per cent ; Fund = Wants to invest in it
Q Is the company an associate for the AIF rules?
+ Yes. The holding is above 15 per cent
- No. The line is 20 per cent :: The AIF rules use more than 15 per cent.
- No. It must be a subsidiary :: Control isn't needed. Holding more than 15 per cent is enough.
- Yes, at any holding above zero :: It has to be more than 15 per cent.
W A company is an associate if the manager, sponsor, or their directors or partners hold more than 15 per cent of it, alone or together. Buying into one needs investor approval.
S Regulation 2(1)(c) :: holds, either individually or collectively, more than fifteen percent of its paid-up equity share capital or partnership interest, as the case may be
@AIF/DEF/111 | 1 | 0 | What does corpus mean?
F Investors have signed for = ₹300 crore ; Money received so far = ₹90 crore ; Investments made = ₹70 crore
Q What is the fund's corpus?
+ ₹300 crore
- ₹90 crore :: Corpus is what investors have committed, not what has been paid in.
- ₹70 crore :: That is only what has been invested.
- ₹210 crore :: That is the part still to be paid in.
W Corpus is the total amount investors have committed in writing, whether or not the money has come in yet.
S Regulation 2(1)(h) :: “corpus” means the total amount of funds committed by investors to the Alternative Investment Fund by way of a written contract or any such document as on a particular date
@AIF/DEF/112 | 2 | 1 | Before you work out the limit
F Corpus = ₹500 crore ; Estimated running costs over the term = ₹40 crore ; Task = Work out the investment limits
Q What figure do the limits use?
+ ₹460 crore, the investable funds
- ₹500 crore, the corpus :: The limits use the corpus after running costs.
- ₹540 crore, corpus plus costs :: Costs are taken off, not added.
- The money received so far :: Investable funds start from commitments, not cash received.
W Investable funds are the corpus less the estimated cost of running and managing the fund over its whole term.
S Regulation 2(1)(p) :: “investable funds” means corpus of the scheme of Alternative Investment Fund net of expenditure for administration and management of the fund estimated for the tenure of the fund.
@AIF/DEF/113 | 1 | - | Trust, company or LLP
F Team = Starting an AIF ; Lawyer asks = "Which legal form will you use?"
Q Which forms are allowed?
+ Trust, company, LLP or body corporate
- Only a trust registered under a deed :: Most Indian AIFs are trusts, but it isn't the only form.
- Only a company :: A company is one of several choices.
- Trust or partnership firm :: An ordinary partnership firm isn't on the list.
W An AIF can be a trust, a company, a limited liability partnership or a body corporate set up in India.
S Regulation 2(1)(b) :: any fund established or incorporated in India in the form of a trust or a company or a limited liability partnership or a body corporate
@AIF/CAT/114 | 1 | 0 | A fund for start-ups
F Invests in = Early-stage start-ups ; Leverage = None ; Goal = Growth over seven years
Q Which category does it belong to?
+ Category I
- Category II :: That is for funds that fit neither Category I nor III, such as private equity.
- Category III :: That is for complex trading strategies and leverage.
- No category. It is a mutual fund :: It is privately pooled, so it is an AIF.
W Funds for start-ups, small businesses, social ventures and infrastructure are Category I. The government sees them as good for the economy.
S Regulation 3(4)(a) :: which invests in start-up or early stage ventures or social ventures or SMEs or infrastructure or other sectors or areas which the government or regulators consider as socially or economically desirable
@AIF/CAT/115 | 1 | 0 | The private equity house
F Fund = Buys stakes in growing private companies ; Government incentives = None ; Leverage = None
Q Which category is this?
+ Category II
- Category I :: Category I is for sectors the government wants to encourage.
- Category III :: It doesn't trade with complex strategies or leverage.
- It can pick any category :: What the fund does decides its category.
W Private equity and debt funds that get no special government incentive are Category II.
S Regulation 3(4)(b) :: Alternative Investment Funds such as private equity funds or debt funds for which no specific incentives or concessions are given by the government or any other Regulator shall be included.
@AIF/CAT/116 | 2 | 1 | A change of heart
F Fund = Registered as Category II ; New plan = Move to Category III ; Manager says = "We'll just tell the investors"
Q Can the fund switch category?
+ Only with SEBI's approval
- Yes, once investors are told :: Telling investors isn't enough. SEBI must approve.
- Yes, with two-thirds of investors :: That vote is for changing the strategy. A category change needs SEBI.
- No. A category can never change :: It can, if SEBI approves.
W After registration, the category can change only with SEBI's approval.
S Regulation 7(2) :: cannot change its category subsequent to registration, except with the approval of the Board.
@AIF/REG/117 | 1 | - | Does the licence run out?
F Fund = Registered in 2019 ; Compliance diary = "Renew registration?" ; Fund = Still running
Q When does the registration expire?
+ When the fund is wound up
- Every three years :: Three years is the FPI fee cycle. An AIF's registration doesn't work that way.
- After five years :: There is no fixed term.
- Every year, with the audit :: The yearly audit has nothing to do with registration.
W An AIF's certificate stays valid until the fund is wound up.
S Regulation 3(7) :: the certificate of registration shall be valid till the Alternative Investment Fund is wound up.
@AIF/REG/118 | 2 | 1 | Approved in principle
F Fund = Trust deed not yet registered ; SEBI = Has given in-principle approval ; Investor = Wants to pay ₹5 crore today
Q What can the fund take now?
+ Commitments, but not money
- Both commitments and money :: Money has to wait for the registration.
- Money, held in escrow :: No money at all can be taken at this stage.
- Nothing at all :: It can sign up commitments.
W With in-principle approval a fund can accept commitments. It can't take any money until it is registered.
S Regulation 6(5) :: may accept commitments from investors but shall not accept any monies till it is granted registration
@AIF/REG/119 | 2 | 1 | The clock on the trust deed
F SEBI = Gave in-principle approval ; Date = 10 January ; Still to do = Register the trust deed
Q By when must the deed be registered?
+ Within six months
- Within thirty days :: Thirty days is SEBI's time to tell an applicant it was rejected.
- Within twelve months :: The limit is six months.
- Before the first scheme :: The rule sets a fixed limit, not an event.
W The applicant has six months from the in-principle approval to register the trust deed or file the LLP deed.
S Regulation 6(4), proviso :: within six months from the date of grant of in-principle approval
@AIF/REG/120 | 2 | - | Turned down
F Applicant = AIF application rejected by SEBI ; Before that = It had begun talking to investors
Q What must it do now?
+ Stop all AIF activity
- Carry on while it appeals :: A rejected applicant must stop acting as an AIF.
- Finish deals already lined up :: The rule makes no exception for deals in progress.
- Reapply within thirty days :: Reapplying isn't required. Stopping is.
W Once rejected, the applicant must stop any activity as an AIF. It still owes its existing investors whatever law or contract says.
S Regulation 8(3) :: Where an application for a certificate is rejected by the Board, the applicant shall cease to carry on any activity as an Alternative Investment Fund
@AIF/REG/121 | 1 | 1 | Something changed
F Fund = Registered AIF ; Since registration = A key detail given to SEBI has changed ; Manager = "We'll mention it next year"
Q When should SEBI be told?
+ Straight away, in writing
- In the next yearly report :: The rule says forthwith.
- Only if SEBI asks :: The fund must speak up by itself.
- Within 180 days :: 180 days is for the yearly report to investors.
W The fund must tell SEBI in writing at once if anything it submitted was wrong or has materially changed.
S Regulation 7(1)(c) :: shall forthwith inform the Board in writing, if any information or particulars previously submitted to the Board are found to be false or misleading in any material particular or if there is any material change in the information already submitted.
@AIF/REG/122 | 2 | 0 | One person, two boxes
F Manager's team = One key person holds both the certification and an MBA in finance ; Other staff = No relevant qualification
Q Does the team meet the two key-person requirements?
+ Yes. One person can meet both
- No. It needs two people :: The rules let the same person cover both.
- No. All staff must be certified :: At least one key person is enough.
- Yes, but only for Category I :: The rule is the same across categories.
W The team needs one certified key person and one with a professional qualification. They can be the same person.
S Regulation 4(g), proviso :: may also be fulfilled by the same key personnel.
@AIF/REG/123 | 1 | 1 | The billboard
F Fund = Newly registered AIF ; Marketing plan = Public advertisement: "Units open to all" ; Minimum = ₹1 crore
Q Is the plan allowed?
+ No. Only private placement is allowed
- Yes, as the minimum is stated :: Stating the minimum doesn't make a public offer legal.
- Yes, with SEBI's approval of the advert :: No approval route exists for a public offer.
- Yes, for the first scheme only :: The ban covers every scheme.
W An AIF can raise money only by private placement. It can't invite the public.
S Regulation 10(g) :: the fund shall not solicit or collect funds except by way of private placement.
@AIF/FEE/124 | 2 | 0 | The registration bill
F Applicant = Category II AIF ; SEBI = Ready to register it ; Question = Registration fee
Q How much is the fee?
+ ₹10 lakh
- ₹5 lakh :: That is Category I.
- ₹15 lakh :: That is Category III.
- ₹2 lakh :: That is for angel funds.
W Registration costs ₹5 lakh for Category I, ₹10 lakh for Category II and ₹15 lakh for Category III. Angel funds pay ₹2 lakh.
S Second Schedule, Part A :: Registration fee for Category II Alternative `10,00,000 Investment Funds
@AIF/FEE/125 | 2 | 1 | The first one is free
F Fund = Newly registered Category II AIF ; Launching = Its very first scheme ; Finance team = Sets aside a scheme fee
Q What scheme fee is due?
+ None for the first scheme
- ₹1 lakh :: That is due from the second scheme on.
- ₹10 lakh :: That is the Category II registration fee.
- 0.5 per cent of the corpus :: The fee isn't based on size.
W Each new scheme costs ₹1 lakh, but the fund's first scheme is free of this fee.
S Regulation 12(1), proviso :: payment of scheme fees shall not apply in case of launch of first scheme by the Alternative Investment Fund.
@AIF/SKN/126 | 2 | 1 | Skin in the game
F Fund = Category II, corpus ₹400 crore ; Sponsor = Puts in ₹5 crore of its own ; Investor asks = "Is that enough?"
Q Is the sponsor's stake enough?
+ Yes. ₹5 crore is enough
- No. It needs ₹10 crore :: 2.5 per cent of ₹400 crore is ₹10 crore, but the rule takes the lower of that and ₹5 crore.
- No. It needs 5 per cent :: 5 per cent is the Category III rule.
- Yes. Any amount will do :: There is a minimum.
W In Categories I and II the manager or sponsor keeps 2.5 per cent of the corpus or ₹5 crore, whichever is lower.
S Regulation 10(d) :: not less than two and half percent of the corpus or five crore rupees, whichever is lower
@AIF/SKN/127 | 3 | 0 | The hedge fund's own money
F Fund = Category III, corpus ₹120 crore ; Sponsor = Invests ₹4 crore ; Analyst = "2.5 per cent is only ₹3 crore"
Q Is the sponsor's stake enough?
+ No. It needs ₹6 crore
- Yes. It is over 2.5 per cent :: 2.5 per cent is for Categories I and II.
- No. It needs ₹10 crore :: The rule takes the lower figure: 5 per cent, or ₹6 crore here.
- Yes. ₹4 crore is over 3 per cent :: The line is 5 per cent.
W Category III needs 5 per cent of the corpus or ₹10 crore, whichever is lower. Here 5 per cent is ₹6 crore.
S Regulation 10(d), proviso :: the continuing interest shall be not less than five percent of the corpus or ten crore rupees, whichever is lower.
@AIF/SKN/128 | 2 | 1 | Paying with a discount
F Sponsor = Must keep a stake in the fund ; Idea = Give up part of its management fee instead of paying cash ; Value = The same amount
Q Does giving up fees count as the stake?
+ No. It must be a real investment
- Yes. The value is the same :: The rules rule out a fee waiver, whatever its value.
- Yes, with investors' consent :: Consent doesn't change the rule.
- Only for the first year :: No part of the stake can come from a fee waiver.
W The sponsor's or manager's stake must be invested in the fund. Giving up management fees doesn't count.
S Regulation 10(d) :: such interest shall not be through the waiver of management fees
@AIF/STR/129 | 2 | 1 | Changing the plan
F Fund = Told investors it would buy consumer companies ; New plan = Move into defence technology ; In favour = Holders of 60 per cent by value
Q Can the fund change its strategy?
+ No. It needs two-thirds by value
- Yes. 60 per cent is a majority :: A simple majority isn't enough.
- No. It needs 75 per cent by value :: 75 per cent is for deals with associates and for winding up.
- Yes, after telling SEBI :: Unit holders must agree first.
W A material change to the fund's strategy needs the consent of at least two-thirds of unit holders by value.
S Regulation 9(2) :: Any material alteration to the fund strategy shall be made with the consent of atleast two-thirds of unit holders by value of their investment
@AIF/PPM/130 | 2 | 1 | Friday's launch
F Fund = Ordinary Category II AIF ; Placement memorandum = Filed with SEBI on Monday ; Launch planned = This Friday
Q Can the scheme launch on Friday?
+ No. It must wait ten working days
- Yes. Filing first is enough :: It must be filed at least ten working days before launch.
- No. It must wait thirty working days :: The rule says ten working days.
- Yes, if SEBI hasn't replied :: Silence doesn't shorten the wait.
W The placement memorandum goes to SEBI, through a merchant banker, at least ten working days before the launch.
S Regulation 12(2) :: ten working days prior to launch of scheme
@AIF/PPM/131 | 1 | 1 | Who files it?
F Fund = Launching its second scheme ; Placement memorandum = Ready to send to SEBI ; Investors = Not all accredited
Q Who files the memorandum with SEBI?
+ A merchant banker
- The custodian :: The custodian keeps the securities. It doesn't file this.
- The trustee, on its own :: It goes through a merchant banker.
- The stock exchange :: AIF schemes aren't filed through an exchange.
W The memorandum is filed with SEBI through a merchant banker.
S Regulation 12(2) :: through a merchant banker
@AIF/PPM/132 | 3 | 0 | The accredited shortcut
F Scheme = Accredited Investors only fund ; Placement memorandum = Not sent through a merchant banker ; Launch = Tomorrow
Q Does the ten-day filing step apply?
+ No. This type of fund is excused
- Yes. It applies to every AIF scheme :: Accredited Investors only funds are carved out.
- Yes, but only five days :: There is no shorter version. The step is dropped.
- Yes, unless SEBI waives it :: The carve-out is in the rule itself, so no waiver is needed.
W The merchant banker filing, SEBI's comments and the ten working days don't apply to an Accredited Investors only fund.
S Regulation 12(3A), proviso :: shall not apply to Accredited Investors only fund
@AIF/PPM/133 | 1 | - | What goes in the document?
F Draft memorandum = Covers strategy, team and term ; Missing = Fees and conflicts of interest ; Manager = "They can ask us"
Q Is the draft complete?
+ No. Fees and conflicts must be in it
- Yes. Fees can be shared on request :: They have to be in the memorandum.
- Yes, if the website shows them :: The memorandum itself must carry them.
- No, but only the fees matter :: Conflicts of interest are on the list too.
W The memorandum must hold everything an investor needs to decide, including fees and expenses, conflicts of interest and how the fund will be wound up.
S Regulation 11(2) :: fees and all other expenses proposed to be charged
@AIF/TEN/134 | 2 | 0 | Five more years
F Fund = Accredited Investors only fund ; Extension asked for = Five years ; In favour = Two-thirds by value
Q Can the term be extended by five years?
+ Yes. This type can go up to five
- No. Two years is the most for any AIF :: Two years is for other funds.
- No. It needs 75 per cent in favour :: Two-thirds by value is enough.
- Yes, and it needs no vote :: The two-thirds vote is still needed.
W Most close-ended AIFs can extend by up to two years. An Accredited Investors only fund can extend by up to five. Both need two-thirds by value.
S Regulation 13(5), proviso :: may be permitted to extend its tenure up to five years subject to the approval of two-thirds of the unit holders by value
@AIF/TEN/135 | 1 | 0 | The open-ended question
F Fund = Category III AIF ; Plan = Let investors come and go each month ; Colleague = "AIFs are always closed"
Q Can the scheme be open-ended?
+ Yes. Category III has the choice
- No. All AIFs are close-ended :: Only Categories I and II must be.
- Yes, but only with SEBI's approval :: The regulation itself allows it.
- Only after three years :: Three years is the minimum term for Categories I and II.
W Category III schemes may be open-ended or close-ended. Categories I and II must be close-ended.
S Regulation 13(3) :: Schemes of Category III Alternative Investment Fund may be open ended or close ended.
@AIF/TEN/136 | 2 | 1 | The vote that failed
F Fund = Category II, term ends this month ; Extension vote = 50 per cent in favour ; Holdings = Three unsold companies
Q What happens next?
+ The fund is wound up
- It gets one automatic extra year :: There is no automatic extension without the vote.
- SEBI decides whether to extend :: The unit holders decide, by two-thirds.
- It carries on until everything is sold :: It must wind up. Selling happens in the liquidation period.
W Without two-thirds in favour, the fund or scheme is wound up.
S Regulation 13(6) :: In the absence of consent of unit holders under sub-regulation (5) or upon expiry of the extended tenure, the Alternative Investment Fund or the scheme of the Alternative Investment Fund shall be wound up
@AIF/LST/137 | 2 | 1 | Trading a small slice
F Scheme = Listed close-ended AIF ; Seller = Wants to trade ₹40 lakh of units ; Broker = Checks the lot size
Q Is ₹40 lakh a tradable lot?
+ No. The minimum lot is ₹1 crore
- Yes. Listed units trade in any size :: AIF units have a minimum lot.
- Yes. The minimum lot is ₹25 lakh :: ₹25 lakh is the minimum for the manager's staff to invest.
- No. The minimum lot is ₹10 crore :: It is ₹1 crore.
W Units of a close-ended AIF can be listed, but the smallest tradable lot is ₹1 crore.
S Regulation 14(1) :: may be listed on stock exchange subject to a minimum tradable lot of one crore rupees.
@AIF/LIM/138 | 3 | 0 | The big-ticket fund's limit
F Scheme = Category II large value fund ; Investable funds = ₹1,000 crore ; Deal = ₹450 crore in one company
Q Is the deal within the limit?
+ Yes. This type can go to 50 per cent
- No. The limit is 25 per cent :: That is for ordinary Category I and II funds.
- No. The limit is 20 per cent :: That is for Category III large value funds.
- Yes. This type has no limit :: There is one: 50 per cent.
W Large value funds in Categories I and II can put up to 50 per cent of investable funds in one company. ₹450 crore is within ₹500 crore.
S Regulation 15(1)(c), proviso :: may invest up to fifty percent of the investable funds in an investee company directly or through investment in the units of other Alternative Investment Funds
@AIF/LIM/139 | 3 | 0 | Double for the few
F Scheme = Category III large value fund ; Investable funds = ₹600 crore ; Deal = ₹110 crore in one company
Q Is the deal within the limit?
+ Yes. The limit here is ₹120 crore
- No. The limit here is ₹60 crore :: 10 per cent is for ordinary Category III funds.
- Yes. The limit here is ₹300 crore :: 50 per cent is for Category I and II large value funds.
- No. The limit here is ₹90 crore :: The rule is 20 per cent, not 15.
W A Category III large value fund can put up to 20 per cent of investable funds in one company.
S Regulation 15(1)(d) :: the large value funds for accredited investors of Category III Alternative Investment Funds may invest up to twenty per cent of the investable funds in an Investee Company
@AIF/LIM/140 | 3 | 1 | Which number do I use?
F Fund = Category III AIF ; Buying = Listed shares of one company ; Investable funds = ₹200 crore ; NAV = ₹260 crore
Q What is the most it can choose to work with?
+ ₹26 crore, using NAV
- ₹20 crore, investable funds only :: For listed shares it can use NAV instead.
- ₹46 crore, adding both :: It picks one base. It can't add them.
- ₹65 crore, 25 per cent of NAV :: The Category III limit is 10 per cent.
W For listed shares, a Category III fund can apply its 10 per cent limit to investable funds or to NAV, under SEBI's conditions.
S Regulation 15(1)(d), proviso :: may calculate the investment limit of ten per cent of either the investable funds or the net asset value of the scheme
@AIF/LIM/141 | 3 | 1 | Going round the houses
F Fund = Category II, investable funds ₹400 crore ; Holds directly = ₹80 crore of Company Z ; Also wants = ₹40 crore more of Z through another AIF's units
Q Is the plan within the limit?
+ No. Both parts count together
- Yes. Units of an AIF don't count :: Investment through another AIF's units counts too.
- Yes. Each part is under ₹100 crore :: They are added: ₹120 crore against ₹100 crore.
- No. It can't hold units of another AIF :: It can, if its documents allow it.
W The 25 per cent limit covers money put in directly and through units of other AIFs. ₹120 crore is over ₹100 crore.
S Regulation 15(1)(c) :: shall invest not more than twenty five per cent of the investable funds in an Investee Company directly or through investment in the units of other Alternative Investment Funds
@AIF/LIM/142 | 2 | 0 | A fund of funds selling to funds
F Fund = Its documents let it invest in other AIFs ; New subscriber = Another AIF ; Cheque = ₹10 crore
Q Can it sell units to that AIF?
+ No. It can't take money from AIFs
- Yes. An AIF is an investor like any other :: Not for a fund that itself invests in AIFs.
- Yes, up to 25 per cent :: No slice is allowed.
- Only if both have one manager :: The manager makes no difference.
W A fund that can invest in other AIFs can't sell its own units to AIFs. This avoids layers of funds.
S Regulation 15(1)(da) :: authorised under the fund documents to invest in units of Alternative Investment Funds shall not offer their units for subscription to other Alternative Investment Funds
@AIF/LIM/143 | 2 | 1 | Investing in a sister fund
F Fund = Category II ; Target = Units of an AIF run by the same manager ; Investors in favour = 70 per cent by value
Q Can the fund go ahead?
+ No. It needs 75 per cent
- Yes. Two-thirds is enough :: Two-thirds is for the strategy and the term.
- Yes. No vote is needed for AIF units :: It is needed when the same manager runs both.
- No. This is banned outright :: It is allowed with 75 per cent approval.
W Investing in associates, or in AIFs run by the same manager or sponsor, needs approval from investors holding 75 per cent by value.
S Regulation 15(1)(e) :: units of Alternative Investment Funds managed or sponsored by its Manager, Sponsor or associates of its Manager or Sponsor
@AIF/LIM/144 | 3 | 1 | The seller has a vote
F Scheme = Wants to buy shares from one of its investors ; That investor = Committed 55 per cent of the corpus ; Vote = Investor approval is being taken
Q Does the seller's vote count?
+ No. It is left out of the vote
- Yes. Every unit holder votes :: Not when the holder is on the other side of the deal.
- Yes, but only half its weight :: It is left out altogether.
- No vote is needed at all :: Deals with an investor holding half the corpus need 75 per cent approval.
W A deal with an investor who committed 50 per cent or more needs 75 per cent approval, and that investor can't vote on it.
S Regulation 15(1)(ea), proviso :: shall be excluded from the voting process.
@AIF/LIM/145 | 2 | 1 | Shares in a Singapore company
F Fund = Category II AIF ; Target = A company incorporated in Singapore ; Analyst = "AIFs can only buy Indian companies"
Q Can the fund invest?
+ Yes, under RBI's and SEBI's conditions
- No. Only Indian companies are allowed :: Companies outside India are allowed on conditions.
- Yes, with no conditions :: RBI and SEBI set conditions and guidelines.
- Only through a mutual fund :: The AIF can invest itself.
W An AIF may invest in companies incorporated outside India, within the conditions RBI and SEBI set.
S Regulation 15(1)(a) :: may invest in securities of companies incorporated outside India subject to such conditions or guidelines that may be stipulated or issued by the Reserve Bank of India and the Board
@AIF/BOR/146 | 2 | 1 | The late cheque
F Fund = Category I, investable funds ₹300 crore ; Need = ₹20 crore for ten days, an investor's payment is late ; Loans this year = One so far
Q Can the fund borrow for this?
+ Yes. It is a short, small gap
- No. Category I can never borrow :: It can cover short temporary needs.
- No. The amount is too large :: The limit is 10 per cent, or ₹30 crore here.
- Yes, for as long as it takes :: The limit is thirty days.
W Category I and II funds can borrow for temporary needs: up to 10 per cent of investable funds, thirty days at a time, four times a year.
S Regulation 16(1)(c) :: borrowing funds to meet temporary funding requirements and day-to-day operational requirements for not more than thirty days, on not more than four occasions in a year and not more than ten percent of the investable funds
@AIF/BOR/147 | 2 | 1 | The fifth loan
F Fund = Category II AIF ; This year = Has borrowed four times, all repaid ; Now = Needs cash for a week
Q Can it borrow again this year?
+ No. Four times is the limit
- Yes. The earlier loans were repaid :: The rule counts occasions, not what is still owed.
- Yes, if it is under 10 per cent :: The size limit doesn't lift the count.
- No. The limit is two times :: The limit is four.
W A Category II fund can borrow on no more than four occasions in a year.
S Regulation 17(c) :: on not more than four occasions in a year
@AIF/BOR/148 | 2 | 0 | Borrowed firepower
F Fund = Category III hedge fund ; Plan = Use leverage to increase its positions ; Investors = Not asked yet
Q What does it need first?
+ The investors' consent
- Nothing. Category III can always borrow :: It can, but only with consent and up to SEBI's limit.
- RBI's approval :: The rule doesn't ask for RBI's approval.
- A change to Category II :: Category II can't use leverage to invest.
W Category III funds can use leverage or borrow if investors consent, up to the limit SEBI sets.
S Regulation 18(c) :: may engage in leverage or borrow subject to consent from the investors in the fund and subject to a maximum limit
@AIF/BOR/149 | 3 | 1 | Pledging the road company
F Fund = Category II, owns shares of a toll road company ; Lender = Wants those shares as security ; Loan is for = The toll road company
Q Can the fund give the shares as security?
+ Yes, as the loan is the company's own
- No. AIFs can never pledge shares :: There is an exception for infrastructure companies.
- Yes, for any loan the fund likes :: The loan must be to that company.
- Only if the fund gets the money :: It is the other way round: the company must be the borrower.
W Category I and II funds may use an infrastructure company's shares as security, but only for that company's own borrowing.
S Regulation 17(c), proviso :: only for the purpose of borrowing by such investee company
@AIF/VCF/150 | 2 | 1 | How much must be venture?
F Fund = Venture capital fund, Category I ; Investable funds = ₹100 crore ; Term = About to end ; In unlisted start-ups = ₹70 crore
Q Has it met its investment condition?
+ No. It needed ₹75 crore
- Yes. Two-thirds is enough :: Two-thirds is the older line for migrated venture funds.
- Yes. Half is enough :: The line is 75 per cent.
- No. It needed ₹90 crore :: The line is 75 per cent.
W A venture capital fund must put at least 75 per cent of investable funds in unlisted shares of venture companies, or SME-exchange companies, by the end of its life.
S Regulation 16(2)(a) :: at least seventy-five percent of the investable funds shall be invested in unlisted equity shares or equity linked instruments of a venture capital undertaking or in companies listed or proposed to be listed on a SME exchange or SME segment of an exchange
@AIF/VCF/151 | 3 | 1 | Year two, still at half
F Fund = Venture capital fund, eight-year term ; Now = End of year two ; In venture companies = 50 per cent of investable funds
Q Is the fund in breach today?
+ No. It has until the end of its life
- Yes. The 75 per cent applies every day :: The rule tests it by the end of the fund's life.
- Yes. It had to be met in year one :: No such first-year test exists.
- No. The rule applies only at launch :: It applies, and must be met by the end.
W The 75 per cent must be reached by the end of the fund's life cycle, not from the start.
S Regulation 16(2)(a), proviso :: shall be achieved by the fund by the end of its life cycle.
@AIF/SME/152 | 3 | 1 | Knowing before buying
F Fund = Venture capital fund ; Did due diligence on = A company listed on an SME exchange ; Then = Bought its shares
Q When must it disclose the trade to the exchange?
+ Within two trading days
- Within seven working days :: The rule gives two trading days.
- At the end of the quarter :: That is far too late.
- It needn't, as it is exempt :: The exemption from insider trading rules comes with this duty.
W The fund is let off some insider trading rules here, but it must disclose the trade within two trading days and hold the shares for a year.
S Regulation 16(2)(d)(i) :: the fund shall disclose any trading in securities pursuant to such due- diligence, within two trading days of such trading, to the stock exchanges where the investee company is listed
@AIF/SME/153 | 2 | 1 | Selling in six months
F Fund = SME fund ; Bought = Shares of an SME-exchange company after due diligence ; Wants = To sell after six months
Q Can it sell?
+ No. The shares are locked in for a year
- Yes. The lock-in is six months :: It is one year from the investment.
- Yes, after telling the exchange :: Telling the exchange doesn't end the lock-in.
- No. The lock-in is three years :: It is one year.
W Shares bought this way are locked in for one year from the date of investment.
S Regulation 16(3)(c)(ii) :: such investment shall be locked in for a period of one year from the date of investment.
@AIF/SOC/154 | 2 | 0 | A smaller start for good causes
F Fund = Social impact fund ; Scheme corpus = ₹8 crore ; Checklist = "₹20 crore minimum"
Q Is the scheme big enough?
+ Yes. It needs only ₹5 crore
- No. It needs ₹20 crore :: That is for other AIF schemes.
- No. It needs ₹10 crore :: The figure is ₹5 crore.
- Yes. It has no minimum at all :: There is one: ₹5 crore.
W A social impact fund's scheme needs a corpus of at least ₹5 crore instead of ₹20 crore.
S Regulation 10(b), proviso :: each scheme of the social impact fund shall have a corpus of at least five crore rupees
@AIF/SOC/155 | 3 | 0 | A thousand rupees
F Fund = Social impact fund, buys only non-profits' securities listed on a social stock exchange ; Investor = An individual ; Cheque = ₹2,000
Q Can the fund take it?
+ Yes. The minimum here is ₹1,000
- No. The minimum is ₹1 crore :: That is the general rule. This kind of fund has its own.
- No. The minimum is ₹2 lakh :: The figure is now ₹1,000.
- No. Individuals can't invest here :: They can, from ₹1,000.
W If a social impact fund invests only in non-profits registered or listed on a social stock exchange, an individual can start with ₹1,000.
S Regulation 10(c), proviso :: in case of a social impact fund which invests only in securities of not for profit organizations registered or listed on a social stock exchange, the minimum value of investment by an individual investor shall be one thousand rupees
@AIF/SOC/156 | 2 | 1 | No money back, by choice
F Fund = Social impact fund ; Investor = Agrees to receive only social returns, no money ; Question = What units does it get?
Q What are these units called?
+ Social units
- Partly paid units :: Those are units not yet fully paid for.
- Zero-coupon units :: The AIF rules have no such unit.
- Class B units :: The rules have a specific name for these.
W Social units go to investors who have agreed to social returns only, with no financial return.
S Regulation 2(1)(td) :: to investors who have agreed to receive only social returns or benefits and no financial returns against their contribution
@AIF/SOC/157 | 3 | 1 | The grant with strings
F Fund = Social impact fund ; Grant offered = ₹4 lakh from a donor who isn't accredited ; Donor wants = Nothing back
Q Can the fund accept the grant?
+ No. The minimum grant is ₹10 lakh
- Yes. Grants have no minimum :: They do, unless the giver is accredited.
- No. AIFs can't take grants :: Social impact funds can.
- Yes, as the donor wants nothing :: That is also required, but the size still falls short.
W A social impact fund can take grants of ₹10 lakh or more. Accredited investors can give less. The giver can't earn any profit from it.
S Regulation 16(4)(b), proviso :: the amount of grant that may be accepted by the fund from any person shall not be less than ten lakh rupees
@AIF/INF/158 | 1 | 1 | Roads and ports
F Fund = Infrastructure fund, Category I ; Investable funds = ₹800 crore ; Question = How much must go into infrastructure?
Q What is the minimum?
+ ₹600 crore
- ₹400 crore :: The line is 75 per cent, not half.
- ₹528 crore :: 66 per cent isn't the rule here.
- ₹800 crore :: Up to a quarter can go elsewhere.
W At least 75 per cent of investable funds must go into unlisted securities of infrastructure companies or projects, directly or through some Category II funds.
S Regulation 16(5)(a) :: engaged in or formed for the purpose of operating, developing or holding infrastructure projects
@AIF/CT2/159 | 3 | 1 | The highly rated bond
F Fund = Category II ; Plan = Put most of its money in listed bonds ; Rating = AAA
Q Do these bonds count as its main kind of investment?
+ No. Only bonds rated A or below do
- Yes. Any listed bond counts :: Only listed debt rated A or below counts.
- Yes, as AAA is safer :: Safety isn't the test. The rule steers the fund to lower-rated debt.
- No. Listed bonds never count :: They do if rated A or below.
W A Category II fund must invest mainly in unlisted securities and in listed debt rated A or below.
S Regulation 17(a), Explanation :: shall invest primarily in unlisted securities and/or listed debt securities (including securitised debt instruments) which are rated ‘A’ or below
@AIF/CT3/160 | 1 | 0 | Derivatives desk
F Fund = Category III AIF ; Wants to trade = Derivatives and structured products ; Colleague = "Isn't that banned for AIFs?"
Q Can the fund trade them?
+ Yes. Category III can use both
- No. AIFs can't use derivatives :: Category III is built for this.
- Only to hedge its shares :: That limit is for Categories I and II.
- Only on a foreign exchange :: No such rule exists.
W Category III funds can invest in listed or unlisted companies, derivatives, other AIFs' units and complex or structured products.
S Regulation 18(a) :: may invest in securities of listed or unlisted investee companies, derivatives, units of other Alternative Investment Funds or complex or structured products
@AIF/CT3/161 | 2 | 1 | How much of it is borrowed?
F Fund = Category III, uses leverage ; Investor asks = "How much, and from where?" ; Manager = "That's our secret"
Q Can the manager keep it private?
+ No. It must be disclosed
- Yes. Strategy is confidential :: The level and source of leverage must be shared.
- Yes, but SEBI must be told :: Investors must be told as well.
- Only at the end of the term :: It is a regular disclosure.
W The fund must tell investors and SEBI its overall leverage, how much comes from borrowing and from derivatives, and its main source.
S Regulation 18(c), proviso :: such funds shall disclose information regarding the overall level of leverage employed
@AIF/ANG/162 | 2 | 1 | Who can back an angel fund?
F Fund = Angel fund ; New investor = A well-off friend, not accredited ; Cheque = ₹50 lakh
Q Can the fund take the money?
+ No. Angel investors must be accredited
- Yes. ₹25 lakh is the minimum :: There is no minimum amount now. The test is accreditation.
- Yes. Friends and family are welcome :: The only exception is the fund's or manager's key people.
- No. The minimum is ₹1 crore :: No minimum applies. Accreditation does.
W An angel fund raises money only from accredited investors. The key people of the fund or its manager may also invest.
S Regulation 19D(1) :: Angel funds shall raise funds only from accredited investors by way of issue of units
@AIF/ANG/163 | 2 | 1 | How small can the cheque be?
F Fund = Angel fund ; Accredited investor = Offers ₹3 lakh ; Manager's notes = "₹25 lakh minimum"
Q Is there a minimum?
+ No. There isn't one
- Yes, ₹25 lakh :: That was the old rule for angel funds.
- Yes, ₹1 crore :: That is for ordinary AIFs, and not for accredited investors.
- Yes, ₹10 lakh :: ₹10 lakh is the least the fund can put in one company.
W No minimum investment applies to an angel investor in an angel fund.
S Regulation 19D(2) :: No minimum value of investment shall be applicable for investment in an angel fund by an angel investor.
@AIF/ANG/164 | 2 | 1 | Four friends and a fund
F Fund = New angel fund ; Accredited investors on board = Four ; Plan = Declare the first close
Q Can it declare its first close?
+ No. It needs at least five
- Yes. Two is enough :: Two is the least for each investment, not for the first close.
- No. It needs at least twenty :: Twenty isn't in the angel fund rules.
- Yes. No number is set :: A number is set: five.
W An angel fund needs at least five accredited investors before its first close.
S Regulation 19D(6) :: An angel fund shall on-board at least five accredited investors before declaring its first close
@AIF/ANG/165 | 2 | 1 | Too big a bet for an angel
F Fund = Angel fund ; Deal = ₹30 crore in one start-up ; Investors = Ten accredited investors approve
Q Is the deal within the limit?
+ No. The most is ₹25 crore
- Yes. Enough investors approved :: Approval doesn't lift the ₹25 crore limit.
- No. The most is ₹10 crore :: ₹25 crore is the current limit.
- Yes. Angel funds have no upper limit :: They have one.
W An angel fund puts between ₹10 lakh and ₹25 crore in any one company.
S Regulation 19F(2) :: shall not be less than ten lakh rupees and shall not exceed twenty five crores rupees.
@AIF/ANG/166 | 2 | 1 | Only one taker
F Fund = Angel fund ; Start-up deal = ₹2 crore ; Investors who said yes = One
Q Can the fund make the investment?
+ No. It needs at least two investors
- Yes. One willing investor is enough :: Each deal needs at least two accredited investors.
- No. It needs at least five :: Five is for the fund's first close.
- Yes, if the manager joins in :: The two must be accredited investors contributing.
W Every angel fund investment must have money from at least two accredited investors.
S Regulation 19F(5) :: Each investment of an angel fund in an investee company shall have contribution from at least two accredited investors.
@AIF/ANG/167 | 3 | 1 | The conglomerate's start-up
F Fund = Angel fund ; Start-up = Promoted by a corporate group ; Group turnover = ₹450 crore
Q Can the angel fund invest?
+ No. The group is too large
- Yes. It is still a start-up :: It must not belong to a group with turnover above ₹300 crore.
- Yes, up to ₹10 crore :: No amount is allowed here.
- No. Any corporate group rules it out :: Only groups above ₹300 crore turnover do.
W Angel funds invest only in start-ups that aren't tied to a corporate group with turnover above ₹300 crore.
S Regulation 19F(1) :: not promoted or sponsored by or related to a corporate group whose group turnover exceeds three hundred crore rupees
@AIF/ANG/168 | 2 | 1 | The founder's cousin
F Fund = Angel fund ; Deal = A start-up ; One investor = Is a related party of that start-up
Q Can that investor put money into this deal?
+ No. Related parties are kept out
- Yes, if it is disclosed :: Disclosure doesn't cure it.
- Yes, up to 25 per cent of the deal :: No share is allowed.
- Yes. Only the manager is restricted :: Investors who are related are barred too.
W The fund can't accept money for a deal from an angel investor who is a related party of that company.
S Regulation 19F(6) :: Angel funds shall not accept contribution for investment in an investee company, from those angel investors who are a related party to such investee company.
@AIF/ANG/169 | 2 | 1 | The quiet deal
F Manager = Runs an angel fund ; Hot start-up deal = Offered only to three favourite investors ; Others = Not told
Q Is this allowed?
+ No. Every angel investor must get the offer
- Yes. The manager picks who joins :: The manager must offer each deal to all of them.
- Yes, if the three are accredited :: They all are. That isn't the test.
- Yes, if others are told later :: The offer itself must go to all.
W Each deal must be disclosed and offered to all angel investors. A method set out in the memorandum decides how it is shared among those who say yes.
S Regulation 19G(3) :: The manager shall disclose and offer each investment opportunity to all the angel investors of the angel fund.
@AIF/ANG/170 | 3 | 1 | The manager's own coin
F Fund = Angel fund ; Investment = ₹60 lakh in a start-up ; Manager's share = ₹30,000
Q Is the manager's share enough?
+ No. It needs ₹50,000
- Yes. It is half a per cent :: Half a per cent is ₹30,000, but the rule takes the higher figure.
- No. It needs ₹1.5 lakh :: 2.5 per cent is the rule for other AIFs.
- Yes. No share is needed :: A share is needed in every investment.
W In each angel deal the manager or sponsor keeps half a per cent of the amount or ₹50,000, whichever is higher.
S Regulation 19G(1) :: half percent of the amount invested or fifty thousand rupees, whichever is higher
@AIF/ANG/171 | 1 | 0 | An angel on the exchange
F Fund = Angel fund ; Investor = Wants to sell units on a stock exchange ; Fund's age = Five years
Q Can the units be listed?
+ No. Listing isn't allowed
- Yes, after the final close :: That is the rule for other close-ended AIFs.
- Yes, after three years :: Age makes no difference.
- Yes, in lots of ₹1 crore :: That is for other AIFs.
W Angel fund units can't be listed on any recognised exchange.
S Regulation 19H :: Units of angel funds shall not be listed on any recognised stock exchange.
@AIF/ANG/172 | 2 | 0 | Scheme two for the angels
F Fund = Angel fund ; Plan = Launch a new scheme for each deal ; Colleague = "Other AIFs have many schemes"
Q Can the angel fund launch schemes?
+ No. It invests at the fund level
- Yes, one for each deal :: Angel funds no longer launch schemes.
- Yes, if each has ₹5 crore :: Size doesn't matter. No schemes are allowed.
- Yes, with SEBI's approval :: The rule gives no approval route.
W An angel fund can't launch schemes to raise money or invest. It takes investors' approval deal by deal instead.
S Regulation 19E :: An angel fund shall not launch any schemes for soliciting funds from angel investors or making any investments.
@AIF/SSF/173 | 2 | 0 | Buying trouble
F Fund = Buys stressed loans and shares of companies in insolvency ; Category = I ; Question = What is it called?
Q What type of fund is this?
+ A special situation fund
- An angel fund :: Angel funds back start-ups.
- A hedge fund :: Hedge funds trade with complex strategies, in Category III.
- An infrastructure fund :: It doesn't target infrastructure.
W A special situation fund is a Category I AIF that invests in stressed assets. It can also bid for companies in insolvency.
S Regulation 19I(3) :: means a Category 1 Alternative Investment Fund that invests in special situation assets in accordance with its investment objectives
@AIF/SSF/174 | 3 | 1 | One fund feeding another
F Fund = Special situation fund ; New subscriber = A private equity AIF ; Cheque = ₹50 crore
Q Can it accept the money?
+ No. Only another special situation fund could
- Yes. AIFs may invest in any AIF :: This type takes money only from its own kind.
- Yes, up to 25 per cent of the corpus :: No share is allowed.
- No. It can't take money from any AIF :: Another special situation fund is allowed.
W A special situation fund can't take money from an AIF unless that AIF is also a special situation fund.
S Regulation 19L(3) :: shall not accept investments from any other Alternative Investment Fund other than a special situation fund.
@AIF/SSF/175 | 2 | 1 | A healthy company
F Fund = Special situation fund ; Deal = Shares of a profitable company with no defaults ; Return = Attractive
Q Can the fund invest?
+ No. It can buy only special situation assets
- Yes, up to a quarter of its money :: No part can go elsewhere.
- Yes. Unlisted shares are always fine :: The company must be under stress.
- Yes, with 75 per cent approval :: Investors can't vote this rule away.
W A special situation fund may invest only in special situation assets, such as stressed loans or companies in insolvency.
S Regulation 19M(1) :: Special situation funds shall invest only in special situation assets
@AIF/CDM/176 | 2 | 0 | The bond market's safety net
F Fund = Corporate Debt Market Development Fund ; Market = Bond buyers have vanished ; Sellers = Debt mutual funds needing cash
Q What does this fund do?
+ Buys bonds from those mutual funds
- Lends money to the bond issuers :: It buys bonds from funds. It doesn't lend to companies.
- Buys shares to calm the market :: It deals in debt, not shares.
- Guarantees the mutual funds' returns :: It gives no guarantee. It buys at a fair price.
W In a market dislocation this fund buys investment-grade corporate bonds from debt mutual funds, so they can raise cash.
S Regulation 19Q(1) :: During periods of market dislocation, the Corporate Debt Market Development Fund shall purchase corporate debt securities from the specified debt-oriented schemes of mutual funds
@AIF/CDM/177 | 3 | 1 | Eight years is a long time
F Buyer = Corporate Debt Market Development Fund, in a dislocation ; Bond = Listed, investment grade, eight years left ; Seller = A debt mutual fund
Q Can the fund buy this bond?
+ No. It has too long left to run
- Yes. It is listed and investment grade :: It must also have five years or less to run.
- No. It can't buy listed bonds :: The bonds must be listed.
- Yes, at a distress price :: It must buy at a fair price, and the term is still too long.
W The bonds it buys must be listed, investment grade and have no more than five years left.
S Regulation 19Q(1)(b) :: the residual maturity of such securities shall not exceed five years on the date of purchase
@AIF/CDM/178 | 2 | 1 | How often do we see it?
F Fund = Corporate Debt Market Development Fund ; Unitholder asks = "How often is the NAV shared?" ; Portfolio = Shared every fortnight
Q How often is the NAV disclosed?
+ Every day
- Every fortnight :: That is the portfolio, not the NAV.
- Every month :: The rule is daily.
- Every quarter :: That is for other close-ended Category III funds.
W Its NAV is disclosed daily and its portfolio every fortnight.
S Regulation 19R(2) :: The Net Asset Value of the Corporate Debt Market Development Fund shall be disclosed to the unitholders on a daily basis.
@AIF/COI/179 | 2 | 1 | A seat beside the fund
F Fund = Category II ; Investor = Wants to put extra money straight into one of its companies ; Investor's status = Not accredited
Q Can it join a co-investment scheme?
+ No. It must be accredited
- Yes. Any investor of the fund can :: Only accredited investors can.
- Yes, if it puts in ₹1 crore :: The amount doesn't replace accreditation.
- No. Co-investment is banned :: It is allowed for accredited investors.
W Only accredited investors of a Category I or II fund can invest through a co-investment scheme.
S Regulation 17A(4) :: Only accredited investors of the Category I or Category II Alternative Investment Fund shall be eligible to invest in a co-investment scheme.
@AIF/COI/180 | 2 | 1 | Out the door first
F Co-investment scheme = Holds shares beside the main fund ; Plan = Sell now, while the main fund waits ; Price = Very good
Q Can the scheme sell first?
+ No. Both must exit together
- Yes. It is a separate scheme :: Its exit is tied to the main fund's.
- Yes, if the price is fair :: The timing must match, whatever the price.
- Only with 75 per cent approval :: The rule has no such vote.
W A co-investment can't get better terms than the main fund, and it must exit at the same time.
S Regulation 17A(8), proviso :: the timing of exit from the co-investment in an investee company shall be identical to the exit of the scheme of the Alternative Investment Fund
@AIF/COI/181 | 2 | 0 | Angels side by side
F Fund = Angel fund ; Plan = Launch a co-investment scheme ; Investors = All accredited
Q Can it?
+ No. Angel funds can't launch one
- Yes. The investors are accredited :: That doesn't open this route to angel funds.
- Yes, after filing the shelf document :: The filing route isn't open to angel funds.
- Yes, one a year :: No number is allowed.
W Co-investment schemes are for Category I and II funds, but angel funds are left out.
S Regulation 17A(3), proviso :: an Angel fund shall not launch a co-investment scheme.
@AIF/COI/182 | 3 | - | Paperwork before the offer
F Fund = Category II ; Plan = Offer co-investment to its accredited investors ; Filed with SEBI so far = Nothing on this
Q What must be filed before the offer?
+ A shelf placement memorandum
- A fresh AIF registration :: The fund uses its own registration.
- A prospectus with the exchange :: Nothing here is offered to the public.
- Nothing until the deal closes :: It must be filed before the opportunity is offered.
W The fund files a shelf placement memorandum with SEBI, through a merchant banker, before it offers any co-investment. Each deal then gets its own scheme.
S Regulation 17A(2) :: A shelf placement memorandum shall be filed with the Board
@AIF/COI/183 | 1 | 1 | The job is done
F Co-investment scheme = Held one company ; Event = Has sold its whole stake ; Manager = "Let's find it another company"
Q What happens to the scheme?
+ It is wound up
- It can buy another company :: Each scheme is for one company only.
- It waits three years :: It ends on exit.
- It merges into the main fund :: The rule says it is wound up.
W A co-investment scheme ends when it exits its one investment.
S Regulation 17A(9) :: The co-investment scheme shall be wound up on exit from the co-investment
@AIF/MVF/184 | 2 | 0 | The old venture fund
F Fund = Venture fund under the 1996 rules, now migrated to the AIF rules ; Plan = Launch a new scheme ; Demand = Strong
Q Can it launch a new scheme?
+ No. Migrated funds can't
- Yes. It is now an AIF :: It moved over only to finish what it has.
- Yes, with a corpus of ₹20 crore :: Size doesn't matter. New schemes are barred.
- Yes, after three years :: Three years is about listing its units.
W A migrated venture capital fund can run its existing schemes but can't launch new ones.
S Regulation 19AE :: A migrated venture capital fund shall not launch any new scheme.
@AIF/MVF/185 | 3 | 0 | Eight years in the archive
F Fund = Migrated venture capital fund, now wound up ; Wound up = Six years ago ; Request = Shred its records
Q Can the records go?
+ No. They stay for eight years
- Yes. Five years is enough :: Five years is for other AIFs.
- No. They stay for ten years :: The rule says eight.
- Yes. A closed fund has no duty :: The duty runs on after winding up.
W Migrated venture funds keep records for eight years after winding up. Other AIFs keep them for five.
S Regulation 19AH :: for a period of eight years after the winding up of the fund.
@AIF/CUS/186 | 1 | 1 | A small fund with no custodian
F Fund = Category I AIF ; Corpus = ₹60 crore ; Manager = "We're too small to need a custodian"
Q Is the manager right?
+ No. Every AIF needs one
- Yes. The line is ₹500 crore :: That size test has gone from the rule.
- Yes. Only Category III needs one :: The duty covers all categories.
- Yes, if holdings are in demat :: Demat holdings still need a custodian.
W The sponsor or manager must appoint a SEBI-registered custodian to keep the fund's securities, whatever its size.
S Regulation 20(11) :: shall appoint a Custodian registered with the Board for safekeeping of the securities of the Alternative Investment Fund
@AIF/CUS/187 | 3 | 2 | One shared director
F Custodian = An associate of the manager ; Sponsor's net worth = ₹30,000 crore ; Directors = One person sits on both boards
Q Can this custodian serve the fund?
+ No. They can't share a director
- Yes. The net worth test is met :: That is only one of five conditions.
- Yes. One director is a minority :: Even one common director breaks the condition.
- No. An associate can never be custodian :: It can if it meets all five conditions.
W An associate can be custodian only if every condition is met. One of them is that the custodian and the sponsor or manager have no common directors.
S Regulation 20(11A)(d) :: do not have common directors
@AIF/CUS/188 | 2 | - | A promise in writing
F Custodian = Associate of the manager, meets the net worth and board tests ; Not signed yet = An undertaking of independence ; Fund = Wants to start today
Q Can the custodian start?
+ No. The undertaking comes first
- Yes. The board tests are enough :: All five conditions must be met.
- Yes. It can sign within a year :: The rule gives no grace period.
- No. SEBI must approve it first :: The conditions don't include SEBI's approval.
W The custodian and the manager must sign an undertaking to act independently of each other. It is one of the five conditions.
S Regulation 20(11A)(e) :: sign an undertaking that they shall act independently of each other in their dealings of the schemes of the Alternative Investment Fund
@AIF/CUS/189 | 2 | 1 | SEBI wants the numbers
F Custodian = Holds an AIF's securities ; SEBI = Has set a format for reporting the fund's investments ; Manager = "Ask me, not the custodian"
Q Does the custodian have its own reporting duty?
+ Yes. It reports as SEBI specifies
- No. Only the manager reports :: The rule puts a duty on the custodian too.
- Only if the manager agrees :: The manager's consent isn't needed.
- Only for Category III funds :: It covers custodians of all AIFs.
W The custodian must report or disclose information on the AIF's investments in the way SEBI sets.
S Regulation 20(11), proviso :: shall report or disclose such information regarding investments of the Alternative Investment Fund in such manner as may be specified by the Board
@AIF/GOV/190 | 1 | 1 | A new owner for the manager
F Fund = Category II AIF ; Event = A bank is buying control of its manager ; Deal date = Next week
Q What is needed before the deal?
+ SEBI's prior approval
- A letter to investors only :: Investors are told too, but SEBI must approve first.
- Nothing until the yearly report :: Approval must come before the change.
- RBI's prior approval :: The AIF rules ask for SEBI's approval.
W A change of sponsor or manager, or in who controls them or the fund, needs SEBI's approval first.
S Regulation 20(13) :: prior approval from the Board shall be taken by the Alternative Investment Fund
@AIF/GOV/191 | 2 | 1 | The compliance officer finds something
F Compliance officer = Found a breach today ; Manager = "Let me check it first, then we'll see" ; Question = SEBI's deadline
Q How long does the officer have to tell SEBI?
+ Seven working days at most
- Twenty-one calendar days :: That is for investor complaints.
- Until the manager agrees :: The officer reports independently.
- Thirty days :: The limit is seven working days.
W The compliance officer reports breaches to SEBI independently, as soon as possible and within seven working days.
S Regulation 20(19) :: as soon as possible but not later than seven working days from the date of observing such non-compliance.
@AIF/GOV/192 | 2 | 1 | A new face on the committee
F Fund = Has an investment committee ; New outside member = Not named in any fund document ; Investors in favour = 80 per cent by value
Q Can the outside member join?
+ Yes. 75 per cent is needed
- No. It must be unanimous :: 75 per cent by value is enough.
- Yes. No vote was needed :: It was, as the member wasn't named to investors.
- No. Outsiders can't sit on it :: They can, once disclosed or approved.
W An outside member who wasn't named when investors joined needs consent from at least 75 per cent of investors by value.
S Regulation 20(10) :: only with the consent of at least seventy five percent of the investors by the value of their investment
@AIF/GOV/193 | 1 | 1 | The yearly check
F Fund = Small Category I AIF ; Books = Kept in-house ; Manager = "We'll audit at the end of the term"
Q How often are the books audited?
+ Every year
- Once, at the end of the term :: It is a yearly duty.
- Every three years :: The rule says annually.
- Only if SEBI asks :: The audit isn't on request.
W An AIF's books must be audited every year by a qualified auditor.
S Regulation 20(14) :: The books of accounts of the Alternative Investment Fund shall be audited annually by a qualified auditor.
@AIF/GOV/194 | 2 | 1 | A special deal for one investor
F Scheme = Ordinary Category II scheme ; Large investor = Wants a bigger share of profits than its commitment ; Others = Would get less
Q Can the scheme agree?
+ No. Profits follow each commitment
- Yes. Large investors can negotiate :: Rights in investments and proceeds are pro rata.
- Yes, if it is in the documents :: The documents can't override the rule.
- Yes, with the manager's consent :: The manager can't waive it.
W Investors share each investment and its proceeds in line with what they committed, except where SEBI specifies otherwise.
S Regulation 20(21) :: shall have rights, pro-rata to their commitment to the scheme, in each investment of the scheme and in the distribution of proceeds of such investment
@AIF/GOV/195 | 2 | 1 | Who takes the blame?
F Fund = Has an investment committee ; Decision = Broke the placement memorandum ; Manager = "The committee decided, not us"
Q Is the manager off the hook?
+ No. It answers for every decision
- Yes. The committee takes over the duty :: The committee has its own duty, but the manager's stays.
- Yes, if it voted against :: The rule makes no such exception.
- Only the trustee is responsible :: The rule names the manager.
W The manager is responsible for every decision of the fund, including keeping to the regulations and the memorandum.
S Regulation 20(5) :: The Manager shall be responsible for every decision of the Alternative Investment Fund
@AIF/GOV/196 | 3 | 0 | No trustee's desk
F Fund = Accredited Investors only fund, set up as a trust ; Task = A duty the rules give to the trustee ; Question = Who does it?
Q Who carries out that duty?
+ The manager
- The custodian :: The custodian's role is safekeeping.
- The largest investor :: Investors don't take on this duty.
- SEBI appoints someone :: The rule already names who does it.
W In an Accredited Investors only fund, the manager carries out the trustee's duties under these rules.
S Regulation 20(24) :: shall, in case of an Accredited Investors only fund, be carried out by the manager
@AIF/REP/197 | 2 | 1 | The annual letter
F Fund = Category II AIF ; Financial year ended = 31 March ; Investors ask = "When do we get the yearly report?"
Q By when must the report go out?
+ Within 180 days of year end
- Within 60 days of year end :: 60 days is for Category III quarterly reports.
- Within 21 days of year end :: 21 days is for complaints.
- Within a year of year end :: The limit is 180 days.
W Investors get a yearly report within 180 days of the year end. It covers the companies' finances and the main risks.
S Regulation 22(g) :: Alternative Investment Fund shall provide at least on an annual basis, within 180 days from the year end, reports to investors
@AIF/REP/198 | 2 | 0 | Once a year isn't enough
F Fund = Category III AIF ; Manager = Sends one report a year ; Investor = Wants more
Q How often must this fund report?
+ Every quarter, within 60 days
- Once a year, within 180 days :: That is for Categories I and II.
- Every month, within 10 days :: The rule is quarterly.
- Every six months, within 60 days :: Six months is the valuation cycle for Categories I and II.
W Category III funds report to investors every quarter, within 60 days of the quarter's end.
S Regulation 22(h) :: Category III Alternative Investment Fund shall provide quarterly reports to investors in respect of clause (g) within 60 days of end of the quarter
@AIF/REP/199 | 1 | 1 | The regulator's letter
F Fund = Category II ; Event = A foreign regulator opened an inquiry against it ; Manager = "Put it in the yearly report"
Q When should investors be told?
+ As and when it happens
- In the yearly report :: This one can't wait for the yearly report.
- Only if it is found guilty :: The inquiry itself must be disclosed.
- Only if it is in India :: Inquiries in any jurisdiction count.
W Inquiries and legal actions in any country must be disclosed to investors as they occur.
S Regulation 22(c) :: any inquiries/ legal actions by legal or regulatory bodies in any jurisdiction, as and when occurred
@AIF/VAL/200 | 3 | 1 | Less often, please
F Fund = Category I, values its holdings every six months ; Request = Move to once a year ; In favour = 72 per cent by value
Q Can it move to yearly valuation?
+ No. It needs 75 per cent in favour
- Yes. Two-thirds is enough :: This change needs 75 per cent.
- No. Six months can never change :: It can go to one year with approval.
- Yes. The manager can decide :: Investors must approve.
W Categories I and II value holdings every six months. This can stretch to one year if 75 per cent of investors by value approve.
S Regulation 23(2), proviso :: such period may be enhanced to one year on approval of atleast seventy- five percent of the investors by value
@AIF/VAL/201 | 2 | 0 | NAV for an open fund
F Fund = Category III, open-ended ; Last NAV given = Six weeks ago ; Manager = "We're within the quarter"
Q Is the NAV late?
+ Yes. It is due at least monthly
- No. Quarterly is enough :: Quarterly is for close-ended Category III funds.
- No. Six-monthly is enough :: That is the valuation cycle for Categories I and II.
- Yes. It is due every day :: Daily isn't required here.
W A Category III fund shares its NAV at least every month if open-ended, and every quarter if close-ended.
S Regulation 23(3) :: at intervals not longer than a quarter for close ended Funds and at intervals not longer than a month for open ended funds
@AIF/VAL/202 | 2 | 1 | The manager marks its own homework
F Fund = Category III ; NAV worked out by = The same team that picks the investments ; Audit = Yearly
Q Is this arrangement fine?
+ No. NAV work must be independent
- Yes. The yearly audit covers it :: The audit doesn't replace independence.
- Yes, if a director signs it :: A signature doesn't make it independent.
- No. SEBI must work out the NAV :: The fund does it, but separately from its managers.
W In a Category III fund, working out the NAV must be independent of the people managing the money.
S Regulation 23(3) :: shall ensure that calculation of the net asset value (NAV) is independent from the fund management function
@AIF/VAL/203 | 3 | 1 | When the method gives a silly answer
F Fund = Category II ; Valuation policy = Gives a clearly unfair value for one company ; Manager = Must decide what to do
Q What should the manager do?
+ Use a fair value and record why
- Follow the policy anyway :: Fair value comes first.
- Leave that company out :: Every investment must be valued.
- Ask SEBI for the right value :: The manager is responsible for fair valuation.
W If the policy gives an unfair result, the manager must depart from it, record the reason and report it to the trustee and investors.
S Regulation 23(6), proviso :: shall deviate from the established policies and procedures in order to value the assets or securities at a fair value and document the rationale for such deviation
@AIF/GRV/204 | 1 | 1 | The unhappy investor
F Investor = Complained on 1 June ; Today = 20 June ; Manager = Still looking into it
Q What is the outer limit for settling it?
+ 21 calendar days
- 30 calendar days :: The limit is shorter.
- 21 working days :: The rule counts calendar days.
- 90 calendar days :: The limit is 21 days.
W The manager must settle a complaint promptly and within twenty-one calendar days of getting it.
S Regulation 24A(1) :: not later than twenty-one calendar days from the date of receipt of the grievance
@AIF/GRV/205 | 2 | 1 | Who pays for the fight?
F Dispute = An investor against the manager ; Manager's legal costs = ₹40 lakh ; Idea = Charge them to the fund
Q Can the fund pay the manager's costs?
+ No. They can't come from the fund
- Yes. It is a fund expense :: The rule bars it.
- Yes, if the manager wins :: The result makes no difference.
- Yes, up to 1 per cent of the corpus :: No amount is allowed.
W In a dispute with investors, the manager's losses and costs can't be met from the fund's property.
S Regulation 25(2) :: shall not be met out of property of the Alternative Investment Fund
@AIF/REC/206 | 1 | 1 | How long is long enough?
F Fund = Category II AIF ; Wound up = Three years ago ; Old records = Filling a storeroom
Q Can the records be destroyed?
+ No. They stay for five years
- Yes. The fund is closed :: The duty runs on after winding up.
- Yes. Two years is enough :: The rule is five years.
- No. They stay for eight years :: Eight is for migrated venture funds.
W The manager or sponsor keeps the fund's records for five years after it is wound up.
S Regulation 27(2) :: shall be maintained for a period of five years after the winding up of the fund.
@AIF/END/207 | 2 | 1 | Voting to close
F Fund = Category II, set up as a trust ; Investors for closing = 78 per cent by value ; Term left = Four years
Q Can the investors close the fund early?
+ Yes. 75 per cent is enough
- No. They must wait for the term :: A 75 per cent vote can end it early.
- No. Only the trustee can decide :: The trustee can too, but so can investors.
- Yes. A simple majority would do :: It takes 75 per cent by value.
W A fund set up as a trust is wound up if 75 per cent of investors by value pass a resolution at a meeting.
S Regulation 29(1)(c) :: if seventy five percent of the investors by value of their investment in the Alternative Investment Fund pass a resolution at a meeting of unitholders
@AIF/END/208 | 2 | 1 | One more deal before we go
F Fund = Winding up ; SEBI and investors = Told last week ; Manager = Has found one last bargain
Q Can the fund buy it?
+ No. New investments have stopped
- Yes, during the liquidation year :: That year is for selling, not buying.
- Yes, with money already called :: Having the cash doesn't change it.
- Yes, with 75 per cent approval :: The rule gives no such vote.
W From the date SEBI and investors are told of the winding up, the fund can make no more investments.
S Regulation 29(6) :: no further investments shall be made on behalf of the Alternative Investment Fund so wound up.
@AIF/END/209 | 3 | 1 | How long can dissolution last?
F Scheme = Original term was seven years ; After liquidation period = Enters a dissolution period ; Manager = Wants nine years
Q Can the dissolution period be nine years?
+ No. Seven years is the most
- Yes, with 75 per cent approval :: Approval gets it into dissolution. It doesn't stretch the limit.
- No. One year is the most :: One year is the liquidation period.
- Yes. There is no limit :: It can't be longer than the original term.
W A dissolution period can't be longer than the scheme's original term, and it can't be extended.
S Regulation 29B(3) :: shall not be more than the original tenure of the scheme and shall not be extended in any manner
@AIF/END/210 | 3 | 1 | The very last shares
F Scheme = Dissolution period ends today ; Still held = Shares nobody will buy ; Investors = Would rather have cash
Q What happens to the shares?
+ They are handed to the investors
- The period is extended :: It can't be extended.
- The manager buys them :: The rule doesn't say that.
- They are written off by the custodian :: They still belong to the investors.
W Whatever is unsold when the dissolution period ends must be passed to investors as it is.
S Regulation 29(10) :: such investments shall be mandatorily distributed in-specie to the investors
@AIF/END/211 | 1 | 1 | Handing back the licence
F Fund = Wound up, all money paid out ; SEBI certificate = Still framed on the wall ; Manager = "We may need it later"
Q What happens to the certificate?
+ It is surrendered to SEBI
- It can be used for a new fund :: Each fund needs its own registration.
- It lapses after five years :: Five years is for records.
- It is sold with the manager :: A certificate can't be sold.
W Once an AIF is wound up, its certificate goes back to SEBI.
S Regulation 29(11) :: Upon winding up of the Alternative Investment Fund, the certificate of registration shall be surrendered to the Board.
@AIF/END/212 | 3 | 1 | A liquidation scheme in 2026
F Scheme = Term over, some shares unsold ; Idea = Launch a new liquidation scheme to hold them ; Date = December 2026
Q Can the fund do this?
+ No. New liquidation schemes have ended
- Yes, with 75 per cent approval :: That route was closed in 2024.
- Yes, through a merchant banker :: Filing doesn't reopen the route.
- Yes, once for each scheme :: None can be launched now.
W Since the 2024 changes no new liquidation scheme can be launched. The dissolution period does that job now.
S Regulation 29A(8) :: No Alternative Investment Fund shall launch any new liquidation scheme under this regulation
@AIF/INS/213 | 2 | 1 | Ten days' warning
F SEBI = Plans an ordinary inspection of an AIF ; Risk to investors = None seen ; Question = How much notice?
Q How much notice will the fund get?
+ At least ten days
- At least thirty days :: The rule is ten days.
- At least two days :: The rule is ten days.
- None. Inspections are always a surprise :: Surprise visits need a written order that investors' interests call for it.
W SEBI gives at least ten days' notice, unless it records in writing that investors' interests call for none.
S Regulation 31(1) :: the Board shall give not less than ten days notice to the Alternative Investment Fund.
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = P(T, "AIF", "SEBI (Alternative Investment Funds) Regulations, 2012, ", "AIF Regs 2012, ", "CADBBDACDBCAACBDABDC")
