"""Mutual fund cases for product heads, December 2026. Format: cards2.py."""
import os, runpy
TEXT = """
%mfmc para 3.8.1, items 2 and 3 :: cap companies- 80% of total assets … cap companies- 35% of total assets
@2|1|N|Large cap, by name
F Scheme = Large Cap Fund ; Large cap shares = 74 per cent of total assets ; Mid cap shares = 20 per cent ; Cash = 6 per cent
Q Does the scheme fall short of its label?
+ Yes. It needs 80 per cent in large caps
- No. It is above the 65 per cent floor :: 65 per cent is for a flexi cap, mid cap or small cap fund.
- No. Equity in all is above 80 per cent :: It is the large cap part that must reach 80.
- Yes. It can't hold any mid cap shares :: It can, within the other 20 per cent.
W A Large Cap Fund keeps at least 80 per cent of total assets in large cap companies.
@3|1|T|Large and mid cap, by name
F Scheme = Large & Mid Cap Fund ; Large cap shares = 62 per cent of total assets ; Mid cap shares = 31 per cent ; Cash = 7 per cent
Q Does the scheme fall short of its label?
+ Yes. Mid caps must be at least 35 per cent
- No. The two together are above 80 per cent :: Each part has its own floor of 35 per cent.
- Yes. Large caps must be at least 80 per cent :: That is the Large Cap Fund's floor.
- No. Large caps are above 35 per cent :: That half is met, but mid caps fall short.
W A Large & Mid Cap Fund needs at least 35 per cent in each. Mid caps are at 31.
%mfmc para 3.8.1, item 1 :: Minimum investment in equity & An open ended equity … equity related instruments- 75% of
@3|2|N|Three quarters, split three ways
F Scheme = Multi Cap Fund ; Large caps = 35 per cent ; Mid caps = 26 per cent ; Small caps = 29 per cent
Q Does the split break a rule?
+ No. Each part is at least 25 per cent
- No. Equity adds up to 90 per cent :: The total is fine, but each part needs 25 per cent.
- No. The manager can choose any mix :: That is a Flexi Cap Fund.
- Yes. Large caps can't go above 25 per cent :: 25 per cent is a floor, not a ceiling.
W A Multi Cap Fund holds 75 per cent in equity, with at least 25 per cent in each of large, mid and small caps.
@3|0|T|The same mix under another name
F Scheme = Flexi Cap Fund ; Large caps = 40 per cent ; Mid caps = 22 per cent ; Small caps = 28 per cent
Q Is the split allowed?
+ Yes. It only needs 65 per cent in equity
- No. Mid caps have to be at least 25 per cent :: That is the Multi Cap Fund.
- Yes. Every part is above 20 per cent :: Right outcome, wrong reason. There is no floor for each part.
- No. It needs 75 per cent in equity :: 90 per cent is above that anyway, and 65 is the floor here.
W A Flexi Cap Fund needs 65 per cent in equity and can mix company sizes freely.
%mfmc para 3.8.1, item 10 :: stocks (maximum 30)
@2|1|N|How focused is focused?
F Scheme = Focused Fund ; Shares held = 34 companies ; Equity = 92 per cent of total assets
Q What is wrong?
+ It holds more than 30 stocks
- It holds more than 25 stocks :: The ceiling is 30.
- Its equity has to be below 80 per cent :: 80 per cent is the floor, not the ceiling.
- Nothing. The number of stocks is up to the manager :: This category has a ceiling.
W A Focused Fund can hold 30 stocks at most, with at least 80 per cent in equity.
%mfmc para 3.8.1(d) :: scheme portfolio overlap between the two schemes shall not be more than 50%.
@3|2|C|Value and Contra side by side
F Fund house = Runs a Value Fund ; Wants to add = A Contra Fund ; Shared holdings between the two = About 42 per cent
Q Can it offer both?
+ Yes, while the overlap stays at 50 per cent or less
- No. A fund house has to choose one of the two :: Both are now allowed, with a limit on overlap.
- No. The two can't share any holdings :: Some overlap is allowed.
- Yes. There is no limit on overlap :: There is, at 50 per cent.
W A fund house can offer both a Value and a Contra fund if their portfolios overlap by not more than 50 per cent.
%mfmc para 3.9.1 :: Large Cap: 1st -100th entities in terms of full market capitalization … Mid Cap: 101st -250th entities in terms of full market capitalization
@2|1|N|Number 180 on the list
F Company = Listed, ranked by full market value ; Rank on the AMFI list = 180 ; Scheme = Mid Cap Fund
Q Does it count as a mid cap?
+ Yes. Mid caps run from 101 to 250
- No. Mid caps run from 101 to 150 :: The band ends at 250.
- Yes. Everything below 100 is mid cap :: From 251 on it is small cap.
- No. Rank is by free float, so it isn't known :: The list uses full market value.
W Large cap is 1 to 100, mid cap 101 to 250 and small cap 251 onwards, by full market value.
%mfmc para 3.9.3 :: Mutual Funds would have to rebalance their portfolios (if required) in line with updated list, within a period of one month.
@3|1|C|Promoted to large cap
F Scheme = Mid Cap Fund at 66 per cent in mid caps ; New AMFI list = A holding of 4 per cent is now a large cap ; Mid caps now = 62 per cent
Q How long does the fund have to put this right?
+ One month
- 30 business days :: That is for a passive breach of asset limits, not a new AMFI list.
- Until the next list, in six months :: The list changes every six months, but the fix is due sooner.
- No time limit, as it didn't trade :: The rule sets one even so.
W When the AMFI list changes, schemes rebalance within one month.
%mfmc para 3.11.2 :: can extend the timelines up to 60 business days from the date of completion of mandated rebalancing period.
@3|2|N|Still out of line
F Scheme = Corporate bond fund, open-ended ; Passive breach = Day 0 ; First 30 business days = Used up ; Investment Committee = Agrees to extend
Q How much longer can the committee give?
+ Up to 60 business days more
- Up to 30 business days more :: Thirty more is for money raised in a new fund offer.
- Up to 60 business days in all :: The 60 days start after the first 30 end.
- As long as the trustees agree to :: There is an outer limit.
W The normal time is 30 business days. The Investment Committee can add up to 60 more.
%mfmc para 3.11.3 :: not be permitted to launch any new scheme till the time the portfolio is rebalanced.
@2|1|C|Time is up, and so is the extension
F Scheme = Still outside its asset mix ; Time = Both periods are over ; Asset manager plans = A new scheme next month
Q What happens to the plan?
+ It has to wait until the portfolio is back in line
- It can go ahead, with a note in the offer document :: A disclosure doesn't lift the bar.
- It has to wait for 90 days from today :: The bar ends when the portfolio is fixed, not on a date.
- It can go ahead, as it is a different scheme :: The bar is on the asset manager, for any new scheme.
W Until the portfolio is rebalanced, the asset manager can't launch any new scheme or charge exit load on that one.
%mfmc para 5.3.1(b) :: Restrictions on redemption may be imposed for a specified period of time not exceeding 10 working days in any 90 calendar days period.
@2|1|N|Slowing the exits
F Event = A market-wide freeze in bond trading ; Redemptions restricted = 9 working days in a row
Q Does the restriction go too far?
+ No. Up to 10 working days in 90 days is allowed
- No. A crisis has no fixed limit :: Even then there is a limit.
- No. The most is 15 working days :: The limit is 10.
- Yes. Redemptions can never be restricted :: They can, in a systemic crisis.
W A restriction can last up to 10 working days in any 90 calendar days.
%mfmc para 5.3.1(a) :: restriction on redemption due to illiquidity of a specific security in the portfolio of a scheme due to a poor investment decision, shall not be allowed.
@3|1|C|One bond nobody wants
F Scheme = Credit risk fund ; Problem = One issuer's bonds can't be sold ; Rest of the market = Trading normally
Q Can the fund restrict redemptions?
+ No. One bad holding isn't a systemic event
- Yes. The scheme can't raise cash from it :: That is a problem of the scheme, not of the market.
- Yes, for up to 10 working days :: The limit applies only when there is a valid reason.
- No. It needs a vote of investors first :: The missing piece is a market-wide event, not a vote.
W Restrictions are for market-wide trouble, not for one illiquid holding.
%mfmc para 5.5.2 :: Creation of segregated portfolio shall be based on issuer level credit events
@3|2|C|Two agencies, two views
F Bond = Rated by two agencies ; Agency A = Still investment grade ; Agency B = Cut to below investment grade ; Scheme document = Allows a segregated portfolio
Q Can the fund side-pocket the bond?
+ Yes. The more cautious rating counts
- No. Both agencies have to cut it :: One is enough, as the most conservative rating is used.
- No. It has to default first :: That is the test for unrated paper.
- Yes. Any downgrade is enough :: Right outcome, wrong reason. It has to fall below investment grade.
W Where agencies differ, the most conservative rating is taken. A cut to below investment grade is a credit event.
%mfmc para 5.5.2(c) :: In case of unrated debt or money market instruments, actual default of either the interest or principal amount by the issuer
@3|0|T|The bond with no rating
F Bond = Unrated ; Issuer = Lost its largest customer, still paying on time ; Scheme document = Allows a segregated portfolio
Q Can the fund side-pocket the bond now?
+ No. It has to miss a payment first
- Yes. Its credit has clearly weakened :: For unrated paper only an actual default counts.
- No. Unrated paper can't be side-pocketed :: It can, after a default.
- Yes, if the trustees agree :: Their approval doesn't replace the credit event.
W For unrated debt, the trigger is an actual default in interest or principal.
%mfmc para 7.19.1(a) :: no single investor shall account for more than 25% of the corpus of the Scheme/Plan(s).
@2|2|N|Nineteen friends and a giant
F Scheme = Open-ended ; Investors = 24 ; Largest investor = 31 per cent, on average over the quarter
Q What does the 20/25 rule say?
+ The largest investor is over its 25 per cent
- The scheme has too few investors :: It needs 20 and has 24.
- Both tests are passed :: The size test fails.
- The scheme must be wound up at once :: First comes a month to rebalance, then 15 days' notice.
W A scheme needs at least 20 investors, and none can hold more than 25 per cent.
@3|3|C|What happens to the excess?
F Scheme = Open-ended ; One investor = 31 per cent over the quarter ; One month to rebalance = Used up ; 15 calendar days' notice = Expires today
Q The investor did nothing. What happens now?
+ The part above 25 per cent is redeemed automatically
- The whole holding is redeemed automatically :: Only the excess is.
- The scheme is wound up :: That follows when there are fewer than 20 investors.
- The investor pays a higher expense ratio :: The rules have no such charge.
W The excess over 25 per cent is redeemed at the NAV on the 15th day of the notice.
%mfmc para 7.24.1(b) :: The AMC shall deploy the funds garnered in an NFO within 30 business days from the date of allotment of units.
@2|2|N|Money raised, not invested
F New fund offer closed = 20 May 2026 ; Units allotted = 27 May 2026 ; Money invested = Not yet
Q From which date do the 30 business days run?
+ 27 May, the allotment
- 20 May, the close of the offer :: The rule counts from allotment.
- The day the scheme reopens :: Reopening isn't the starting point.
- The day SEBI cleared the document :: SEBI's clearance isn't the starting point.
W Money from a new fund offer is invested within 30 business days of allotment.
%mfmc para 13.1, item 1 :: Such limit shall not be … applicable for investment in … index fund or ETF or Sector or
@3|1|T|Twelve per cent in one bank, active fund
F Scheme = Flexi Cap Fund, actively managed ; Holding in one bank's shares = 12 per cent of NAV
Q Is this over the single-company limit?
+ Yes. The limit is 10 per cent of NAV
- No. The board can raise it to 12 per cent :: That extra 2 per cent is for debt, not equity.
- No. Banks have a limit of 15 per cent :: There is no such limit for banks.
- Yes. The limit is 5 per cent of NAV :: The limit is 10.
W An active equity scheme can hold up to 10 per cent of NAV in one company's shares.
@3|0|T|Twelve per cent in one bank, index fund
F Scheme = Index fund on a broad index ; Holding in one bank's shares = 12 per cent of NAV, as in the index
Q Is this within the single-company limit?
+ Yes. The 10 per cent limit isn't for index funds
- No. The limit is 10 per cent for every scheme :: Index funds, ETFs and sector schemes are left out.
- Yes. The limit for index funds is 12 per cent :: No such figure exists. The index norms apply.
- No. It must sell down to the limit in a month :: It should follow its index.
W An index fund follows its index, so the 10 per cent limit doesn't apply to it.
%mfmc para 13.1, item 2 :: 10% of its … 8% of its … 6% of its
@3|1|N|How much of a AA issuer?
F Scheme = Medium term debt fund ; Issuer's rating = AA ; Holding = 9 per cent of NAV ; Special approval = None
Q Is the holding over a limit?
+ Yes. For AA paper it stops at 8 per cent
- No. Any one issuer can go to 10 per cent :: That is for AAA paper.
- Yes. For AA paper it stops at 6 per cent :: 6 per cent is for A and below.
- No. AA paper can go to 12 per cent :: 12 is the overall top, for AAA with approval.
W The limits are 10 per cent for AAA, 8 for AA and 6 for A and below.
@3|3|T|The same issuer, with approval
F Scheme = Medium term debt fund ; Issuer's rating = AA ; Holding = 9 per cent of NAV ; Approval = Trustees and the asset manager's board, beforehand
Q Is the holding within limits?
+ Yes. Approval adds up to 2 per cent more
- No. AA paper stops at 8 per cent whatever happens :: The two boards can approve up to 2 per cent more.
- Yes. Approval removes the limit :: It adds 2 per cent only.
- No. SEBI has to approve the extra :: The two boards approve it.
W With prior approval of both boards, 2 per cent can be added: 10 per cent here.
%mfmc para 13.1, item 4 :: 5% of the net
@2|1|N|No rating on this one
F Scheme = Credit risk fund ; Unrated debt = 7 per cent of net assets ; Approvals = Both boards agreed beforehand
Q Is this over a limit?
+ Yes. Unrated debt stops at 5 per cent
- No. Both boards agreed beforehand :: Their approval is always needed, but it doesn't raise the limit.
- No. Unrated debt can go to 10 per cent :: 10 per cent is for simple unlisted debentures.
- Yes. A scheme can't hold unrated debt at all :: It can, up to 5 per cent with approval.
W Unrated debt is limited to 5 per cent of net assets, and needs both boards' approval as well.
%mfmc para 13.1, item 6 :: 25% of NAV
@3|1|N|Shares in the sponsor's family
F Scheme = Actively managed equity ; Listed shares of the sponsor's group = 28 per cent of NAV, in four companies
Q Is this over a limit?
+ Yes. The group limit is 25 per cent of NAV
- No. Each company is under 10 per cent :: The group has its own limit on top.
- No. The group limit is 35 per cent of NAV :: 35 per cent is the cap for some index funds and ETFs.
- Yes. It can't hold any sponsor group shares :: Listed shares are allowed up to 25 per cent.
W An active scheme can hold up to 25 per cent of NAV in listed securities of the sponsor's group.
@3|1|T|A private placement from the sponsor's family
F Scheme = Actively managed debt ; Offer = Bonds privately placed by a company in the sponsor's group ; Size = 1 per cent of NAV
Q Can the scheme buy them?
+ No. The limit for these is zero
- Yes. It is far below 25 per cent :: 25 per cent is for listed securities of the group.
- Yes, with both boards' approval :: Approval doesn't open this up.
- No. The limit for these is half a per cent :: Nothing at all is allowed.
W Unlisted or privately placed securities of the sponsor's group can't be bought in any amount.
%mfmc para 13.1, item 8 :: 20% of net assets
@3|2|N|Heavy on housing finance
F Scheme = Short term debt fund ; Financial services sector = 27 per cent of net assets ; Of which, housing finance companies = 9 per cent, AA rated and registered
Q Is the sector within limits?
+ Yes. Housing finance gives 10 per cent more room
- No. A sector stops at 20 per cent :: There is extra room for housing finance companies.
- Yes. Financial services has no sector limit :: It has, at 20 per cent before the extra.
- No. Housing finance adds 5 per cent of room :: 5 per cent is for securitised home loans.
W A debt scheme can hold 20 per cent in a sector, plus up to 10 per cent in housing finance companies rated AA and above.
%mfmc para 13.7.2(a) :: No mutual fund scheme shall park more than 15% of their net assets in STDs across all scheduled commercial banks.
@2|1|N|Parking the cash
F Scheme = Balanced hybrid ; Bank deposits, all banks = 18 per cent of net assets ; Trustees = Haven't been asked
Q Is this allowed?
+ No. Beyond 15 per cent the trustees must approve
- Yes. The limit is 20 per cent :: 20 needs the trustees' prior approval.
- No. Deposits can't go above 10 per cent :: 10 per cent is the limit for one bank.
- Yes. Deposits aren't investments :: They have their own limits.
W The limit across all banks is 15 per cent, or 20 with the trustees' prior approval.
@2|1|T|All at one bank
F Scheme = Balanced hybrid ; Deposits with one bank = 12 per cent of net assets ; Deposits elsewhere = None ; Trustees = Approved up to 20 per cent in all
Q Is this allowed?
+ No. One bank can't hold more than 10 per cent
- Yes. The total is under 15 per cent :: The limit for one bank applies too.
- Yes. The trustees approved 20 per cent :: That lifts the total, not the limit for one bank.
- No. One bank can't hold more than 5 per cent :: The limit is 10.
W One bank, with its subsidiaries, can hold up to 10 per cent of the scheme's net assets.
%mfmc para 13.7.1(a) :: "Short Term" shall be treated as a period not exceeding 91 calendar days.
@2|0|C|Six months at a better rate
F Deposit offered = 180 days ; Reason = Money waiting to be invested ; Rate = Higher than for 90 days
Q Is the term too long?
+ Yes. The longest is 91 days
- No. The better rate helps investors :: The rate doesn't matter. The term does.
- No. The longest is one year :: The cap is 91 days.
- Yes. Waiting money can't go into deposits :: It can, for a short term.
W Deposits for money waiting to be invested can't run beyond 91 days.
%mfmc para 13.7.4 :: Trustees/AMCs shall ensure that no funds of a scheme is parked in STD of a bank which has invested in that scheme.
@3|1|C|You scratch my back
F Scheme = Liquid fund ; Bank = Has put ₹200 crore into the scheme ; Fund manager's plan = Place a deposit with the same bank
Q Can the scheme place the deposit?
+ No. That bank is an investor in the scheme
- Yes, up to 10 per cent of net assets :: The size isn't the problem here.
- Yes, if the bank isn't an associate :: The bar isn't limited to associates.
- No. A liquid fund can't use deposits :: The reason is the bank's investment in the scheme.
W A scheme can't place deposits with a bank that has invested in that same scheme.
%mfmc para 13.7.5 :: AMCs shall not be permitted to charge investment management and advisory fees for parking of funds in STDs of Scheduled Commercial banks.
@2|1|N|A fee on idle money
F Net assets = ₹1,000 crore ; Of which, deposits waiting to be invested = ₹80 crore ; Management fee = 1 per cent a year
Q On what amount can the fee be charged?
+ ₹920 crore
- ₹1,000 crore :: The money in deposits is left out.
- ₹960 crore :: There is no half-rate for deposits.
- ₹80 crore :: That is the part that is fee-free.
W No management fee can be charged on money parked in short-term bank deposits.
%mfmc para 13.2.1 :: shall make investment in /purchase debt and money market securities with maturity of upto 91 days only.
@2|1|N|Eighty-eight days to go
F Buyer = Liquid fund ; Offered = A treasury bill with 88 days left ; Seller = Another scheme of the same fund house
Q Is the bill too long for the liquid fund?
+ No. It has to be 91 days or less
- No. Treasury bills have no credit risk :: The limit is on time, not on credit.
- No. Moves between schemes are let off :: The rule covers those as well.
- Yes. It has to be 30 days or less :: 30 days is for overnight funds' collateral.
W Liquid funds buy paper of up to 91 days, even from a sister scheme.
%mfmc para 3.8.2, item 1 :: Overnight funds can deploy, … assets of the scheme in G-secs
@3|2|T|Collateral for the overnight fund
F Scheme = Overnight fund ; Holds = 4 per cent in treasury bills with 28 days left ; Purpose = Margin and collateral
Q Is this allowed?
+ Yes. Up to 5 per cent is allowed for this
- No. It can hold only one-day paper :: There is a small exception for collateral.
- Yes. Anything up to 91 days is allowed :: 91 days is for liquid funds.
- No. Collateral has to be in cash :: Short government paper is allowed.
W An overnight fund can keep up to 5 per cent in government paper of up to 30 days, for margin and collateral.
%mfmc para 9.3.4 :: All Mutual Fund schemes except for ones 11 PM on T day … For schemes having exposure to ETCDs 9 AM on T+1 day … Fund of Fund (FOFs) Schemes 10 AM on T+1 day
@2|0|N|When is tonight's NAV due?
F Scheme = Large Cap Fund ; Trade date = Monday
Q By when must Monday's NAV be out?
+ 11 pm on Monday
- 9 am on Tuesday :: That is for schemes holding commodity derivatives.
- 10 am on Tuesday :: That is for funds of funds and overseas schemes.
- 11 pm on Tuesday :: The time is the same night.
W Most schemes put out the day's NAV by 11 pm the same day.
@3|0|T|The scheme with commodity contracts
F Scheme = Multi asset fund with exchange traded commodity derivatives ; Trade date = Monday
Q By when must Monday's NAV be out?
+ 9 am on Tuesday
- 11 pm on Monday :: That is for schemes without commodity contracts.
- 10 am on Tuesday :: That is for funds of funds.
- 9 am on Wednesday :: It is the next business day, not the one after.
W Commodity markets close late, so these schemes have until 9 am the next business day.
@3|0|T|The fund of funds
F Scheme = Fund of funds investing in domestic schemes ; Trade date = Monday
Q By when must Monday's NAV be out?
+ 10 am on Tuesday
- 9 am on Tuesday :: That is for schemes with commodity derivatives.
- 11 pm on Monday :: It must first know its underlying funds' NAVs.
- 3 pm on Tuesday :: 3 pm is a cut-off for orders, not for the NAV.
W Funds of funds have until 10 am the next business day.
%mfmc para 9.4.2(e) :: The NAV shall be assigned if both the application of purchase, including application of switch in and sweep, is received and the funds are credited to the respective scheme’s bank account and are available for utilization by the scheme before the cut-off time.
@3|2|N|Form in on time, money a day late
F Scheme = Small Cap Fund ; Application = Tuesday, 11 am ; Money in the scheme's account = Wednesday, 2 pm
Q Which NAV does the investor get?
+ Wednesday's closing NAV
- Tuesday's closing NAV :: The money hadn't come in by then.
- Thursday's closing NAV :: The money came before Wednesday's 3 pm cut-off.
- The average of the two days :: No average is used.
W The NAV follows the money. It was usable before 3 pm on Wednesday, so Wednesday's NAV applies.
@3|2|T|The same form, a slower bank
F Scheme = Small Cap Fund ; Application = Tuesday, 11 am ; Money in the scheme's account = Wednesday, 3:40 pm
Q Which NAV does the investor get?
+ Thursday's closing NAV
- Wednesday's closing NAV :: The money missed the 3 pm cut-off.
- Tuesday's closing NAV :: The application alone doesn't fix the NAV.
- Friday's closing NAV :: The money is usable on Thursday.
W Money that lands after 3 pm counts for the next business day.
%mfmc para 9.4.3(a) :: Upto 1.30 p.m. on Upto 1:30 p.m. on day of receipt of
@3|2|N|A liquid fund before lunch
F Scheme = Liquid fund ; Application = Tuesday, 12 noon ; Money in the scheme's account = Tuesday, 1 pm
Q Which NAV does the investor get?
+ Monday's closing NAV
- Tuesday's closing NAV :: That is how other schemes work. Liquid funds look back a day.
- Wednesday's closing NAV :: That would be too late.
- Tuesday's NAV as it stood at 1 pm :: No intraday NAV is used here.
W For liquid funds, an order and money in by 1:30 pm get the closing NAV of the day before.
%mfmc para 9.4.3(b) :: day, in case application is … received through online mode … for overnight fund schemes
@3|1|T|A late exit from an overnight fund
F Scheme = Overnight fund ; Redemption request = Tuesday, 5 pm ; Sent = Online
Q Was it in time for Tuesday?
+ Yes. Online requests here have until 7 pm
- No. Every redemption stops at 3 pm :: Online requests in overnight funds get longer.
- Yes. Online requests have until midnight :: The cut-off is 7 pm.
- No. It had to come by 1:30 pm :: 1:30 pm is for buying these units.
W Overnight fund redemptions sent online have until 7 pm. Other routes close at 3 pm.
@3|0|T|A late exit from a liquid fund
F Scheme = Liquid fund ; Redemption request = Tuesday, 5 pm ; Sent = Online
Q Was it in time for Tuesday?
+ No. It missed the 3 pm cut-off
- Yes. Online requests have until 7 pm :: Only for overnight funds.
- No. It missed the 1:30 pm cut-off :: 1:30 pm is for buying these units.
- Yes. Liquid funds have no cut-off for exits :: They have one, at 3 pm.
W The 7 pm window is only for overnight funds. A liquid fund's exits close at 3 pm.
%mfmc para 15.3.1 :: The transfer of redemption or repurchase proceeds to the unitholders shall be made within 3 working days from the date of redemption or repurchase.
@2|1|N|When is the money due?
F Scheme = Indian equity fund ; Units redeemed = Monday 1 June 2026 ; Holidays = Only weekends
Q What is the last day to pay?
+ Thursday 4 June
- Monday 8 June :: Five working days is for schemes invested mainly overseas.
- Wednesday 10 June :: Seven working days is for income distribution.
- Tuesday 2 June :: One working day isn't the limit.
W Redemption money is paid within three working days.
%mfmc para 15.3.2 :: For schemes investing at least 80% of total assets in permissible overseas investments as per Paragraph 13.11.1, the transfer of redemption or repurchase proceeds to the unitholders shall be made within 5 working days
@3|0|T|The fund that invests abroad
F Scheme = 88 per cent in overseas shares ; Units redeemed = Monday 1 June 2026 ; Holidays = Only weekends
Q What is the last day to pay?
+ Monday 8 June
- Thursday 4 June :: Three working days is for most other schemes.
- Wednesday 10 June :: Seven working days is for income distribution.
- Monday 15 June :: Ten working days isn't the limit.
W A scheme with at least 80 per cent in overseas investments has five working days.
%mfmc para 15.4.1 :: shall be payable to unitholders at the rate of 15% per annum … Such Interest shall be borne by AMCs.
@2|1|C|Two days late
F Redemption money = Paid two days late ; Interest = 15 per cent a year for the delay ; Accounts team = Books it to the scheme
Q Is the booking right?
+ No. The asset manager bears the interest
- Yes. It is a cost of running the scheme :: That would make the other investors pay.
- No. The registrar bears the interest :: The rule names the asset manager.
- No. No interest is due for just two days :: It is due for any delay.
W Interest for late payment is paid by the asset manager, not by the scheme.
%mfmc para 15.3.4 :: AMCs shall ensure there is no early payouts made during processing of redemption requests on the basis of early payout requests of few investors
@2|1|C|A favour for a large investor
F Requests = 400 investors redeemed on Monday ; Planned payout = Wednesday, for all ; One large investor = Asks for Tuesday
Q Can this investor be paid first?
+ No. All must be paid on the same day
- Yes. Tuesday is within three working days :: The time limit is met, but the treatment isn't equal.
- Yes, if it pays an extra charge :: No charge buys an earlier payout.
- No. It has to wait until the third day :: The day can be earlier if it is the same for everyone.
W Payouts for the same requests are made on one day for all investors.
%mfmc para 13.11.2 :: Overseas US $ 1 Billion US $ 7 Billion … Overseas ETFs US $ 300 Million US $ 1 Billion
@2|1|N|How much can one fund house send abroad?
F Fund house = All its schemes together ; Overseas shares held = USD 1.2 billion ; Industry total = USD 5 billion
Q Is the fund house over its overseas limit?
+ Yes. One mutual fund stops at USD 1 billion
- No. The industry is under USD 7 billion :: Each mutual fund has its own limit too.
- Yes. One mutual fund stops at USD 300 million :: That is the limit for overseas ETFs.
- No. The limit applies to each scheme :: It applies to the whole mutual fund.
W Overseas securities: USD 1 billion for one mutual fund and USD 7 billion for the industry.
@3|1|T|The same question for overseas ETFs
F Fund house = All its schemes together ; Overseas ETFs held = USD 400 million ; Industry total = USD 800 million
Q Is the fund house within its overseas ETF limit?
+ No. One mutual fund stops at USD 300 million
- Yes. One mutual fund can hold USD 1 billion :: That is for overseas securities, not ETFs.
- Yes. The industry is under USD 1 billion :: The fund house's own limit is crossed.
- No. One mutual fund stops at USD 50 million :: That is the reserved share for overseas securities.
W Overseas ETFs: USD 300 million for one mutual fund and USD 1 billion for the industry.
%mfmc para 13.11.1 :: Derivatives traded on recognized stock exchanges overseas only for hedging and portfolio balancing with underlying as securities.
@3|1|C|A view on an overseas index
F Scheme = Invests in US shares ; Trade = Index futures on a US exchange ; Purpose = To gain from a rise it expects
Q Is the trade allowed?
+ No. Overseas futures are only to hedge or rebalance
- Yes. The futures are on a recognised exchange :: That is needed, but the purpose must fit too.
- Yes, within the overseas limit :: The limit doesn't cure the purpose.
- No. Overseas derivatives aren't allowed at all :: They are, for hedging and balancing.
W Overseas derivatives have to trade on a recognised exchange and be used only for hedging or portfolio balancing.
%mfmc para 13.13.1 :: Any investment made by Mutual Funds and SIFs in REITs shall be considered as investment in equity related instruments.
@3|1|T|Is a REIT equity?
F Scheme = Aggressive hybrid ; Holding = 6 per cent in listed REIT units
Q Where does the 6 per cent count?
+ In the equity part
- In the debt part :: REITs aren't debt.
- In neither, as REITs are hybrids :: That was so earlier. Now it is infrastructure trusts that are hybrid.
- Half in each part :: There is no split.
W REIT units count as equity-related. Units of an InvIT are still hybrid.
@3|1|T|Is an InvIT equity?
F Scheme = Aggressive hybrid ; Holding = 6 per cent in listed InvIT units ; Analyst's sheet = Adds it to the equity part, "like REITs"
Q Is the sheet right?
+ No. InvITs are still treated as hybrid
- Yes. Both trusts are treated alike :: Only REITs moved to equity.
- No. InvITs are treated as debt :: They are hybrid.
- Yes. Listed units are always equity :: Listing doesn't settle the class.
W From 2026 REITs count as equity-related, while InvITs stay hybrid.
%mfmc para 13.13.5 :: 5% of NAV of
@3|1|N|One infrastructure trust
F Scheme = Multi asset fund ; Units of one InvIT = 7 per cent of NAV ; Units of other InvITs = None
Q Is this over a limit?
+ Yes. One issuer stops at 5 per cent of NAV
- No. The scheme can hold up to 10 per cent :: That is for all InvITs taken together.
- Yes. The scheme can hold none :: It can, within the limits.
- No. The limit is 10 per cent of the units issued :: That is a third limit, for the whole mutual fund.
W For InvITs the limits are 5 per cent of NAV in one issuer and 10 per cent in all.
%mfmc para 13.16.2 :: For Gold and Silver: - 180 calendar days from the date of holding of physical goods
@3|1|N|Silver in the vault
F Scheme = Multi asset fund ; Received = Silver bars, when a futures contract settled ; Date = 1 March 2026
Q By when must it sell the bars?
+ Within 180 calendar days
- Within 30 calendar days :: 30 days can apply to other goods.
- By the next expiry of the contract :: That is for goods other than gold and silver.
- It can keep them, as silver is an asset class :: Only a silver ETF can hold the metal itself.
W Gold and silver received on settlement have to be sold within 180 calendar days.
%mfmc para 13.16.3 :: No mutual fund scheme shall have net short positions in ETCDs on any particular good, considering its positions in physical goods as well as ETCDs, at any point of time.
@3|2|N|Short, or only hedged?
F Scheme = Gold ETF ; Gold in the vault = 500 kg ; Gold futures sold = 450 kg
Q Is the futures position allowed?
+ Yes. Counting the metal, it is still net long
- No. A scheme can't sell commodity futures :: It can, as long as it isn't net short.
- No. Futures sold must be under half the metal :: There is no such ratio.
- Yes. Gold ETFs can be net short :: No scheme can.
W The physical metal and the contracts are looked at together. The scheme is net long by 50 kg.
%mfmc para 13.16.6(b) :: Appoint a custodian registered with the Board for custody of the underlying goods, arising due to physical settlement of contracts.
@2|1|C|Contracts only, we promise
F Scheme = About to start in commodity derivatives ; Manager says = "We'll always close out before delivery" ; Custodian for goods = None
Q Can it start trading?
+ No. A custodian for goods has to come first
- Yes. No goods will ever arrive :: The rule doesn't depend on the plan.
- Yes, if it appoints one before the first delivery :: It is needed before the first trade.
- No. Mutual funds can't trade commodity derivatives :: They can, in the permitted schemes.
W A registered custodian for goods is appointed before the scheme starts in commodity derivatives.
%mfmc para 4.3.1(a) :: The index shall have a minimum of 10 stocks as its constituents
@2|1|N|An index of twelve
F Planned ETF = Tracks a thematic index ; Stocks in the index = 12 ; Largest weight = 20 per cent
Q Is the index too narrow for the ETF?
+ No. It needs at least 10 stocks
- No. No stock is above 35 per cent :: Weight is a separate test. The number of stocks counts too.
- Yes. It needs at least 30 stocks :: 30 is the ceiling for a focused fund.
- No. Thematic indices are let off :: They get a higher weight limit, not fewer stocks.
W An index for an ETF or index fund needs at least 10 stocks.
%mfmc para 4.3.1(b) :: Weight of single 25% of index … Weight of single 35% of index
@3|2|T|Thirty per cent in one name
F Planned index fund = Tracks a broad market index ; Stocks = 50 ; Largest weight = 30 per cent
Q Does the index fail the test?
+ Yes. One stock can't pass 25 per cent here
- No. One stock can go to 35 per cent :: That is for sector and thematic indices.
- No. The top three are under 65 per cent :: That test is separate.
- Yes. One stock can't pass 10 per cent :: 10 per cent is for active schemes.
W In a broad index one stock can weigh up to 25 per cent. In a sector or thematic index, 35.
@3|0|T|Thirty per cent in a banking index
F Planned index fund = Tracks a banking index ; Stocks = 12 ; Largest weight = 30 per cent ; Top three together = 71 per cent
Q Does the index pass?
+ No. The top three can't pass 65 per cent
- Yes. One stock can go to 35 per cent here :: That test is passed, but the top three are too heavy.
- No. One stock can't pass 25 per cent :: For a sector index the limit is 35.
- Yes. Sector indices have no top-three test :: The 65 per cent test applies to all.
W The single stock passes at 30 per cent, but the top three together are above 65.
%mfmc para 13.19.2(a) :: IST purchases would be allowed within 3 business days of allotment pursuant to NFO and thereafter, no ISTs shall be permitted to/from Close Ended Schemes.
@3|1|N|A transfer into a fixed term plan
F Buyer = Close-ended debt scheme ; Units allotted = Monday 1 June 2026 ; Transfer from a sister scheme = Monday 8 June 2026
Q Is the transfer allowed?
+ No. It had only three business days
- Yes, at the day's market price :: The price is right, but the time has passed.
- Yes. Close-ended schemes have 30 days :: The window is three business days.
- No. Sister schemes can never trade :: They can, under conditions.
W A close-ended scheme can take transfers only in the first three business days after allotment.
%mfmc para 21.4.5 :: if the total investment value falls below the threshold due to a passive breach, the investor shall only be permitted to redeem the entire remaining investment amount from the SIF
@3|1|T|The market pulled it below ten lakh
F Investor = Put ₹10.5 lakh into a specialised investment fund ; Value now = ₹9.2 lakh, as prices fell ; Asks to redeem = ₹2 lakh
Q What can the investor do?
+ Redeem everything, or leave it all in
- Redeem the ₹2 lakh, as the fall wasn't its doing :: Below the line, a part can't be taken out.
- Add ₹80,000 within 30 days, or be frozen :: That is for a breach the investor caused.
- Nothing, until the value is back above ₹10 lakh :: It can always take out the whole amount.
W A fall in prices isn't a violation. But below ₹10 lakh the investor can only redeem the whole amount.
@3|1|T|The investor pulled it below ten lakh
F Investor = Held ₹11 lakh in a specialised investment fund ; Then = Sold units worth ₹3 lakh on the exchange ; Value now = ₹8 lakh
Q What must the asset manager do?
+ Freeze the units and give 30 days to fix it
- Nothing, as a fall below the line is allowed :: That is so only when prices cause it.
- Redeem all the units the same day :: First comes the 30-day notice.
- Move the units to a regular scheme :: There is no such switch.
W When the investor's own trade causes the breach, the units are frozen and a 30-day notice is given.
%mfmc para 21.4.2 :: shall apply exclusively to investments under SIF and shall not include investments made by the investor in regular MF schemes of the same AMC.
@2|1|C|Counting the other funds
F Investor = Has ₹25 lakh in the fund house's regular schemes ; Now wants = ₹4 lakh in its specialised investment fund
Q Is ₹4 lakh too little?
+ Yes. Regular schemes don't count to the ₹10 lakh
- No. The total is above ₹10 lakh :: Only money in the specialised fund counts.
- No. Existing clients have a lower minimum :: There is no such rule.
- Yes. The minimum is ₹25 lakh :: The minimum is ₹10 lakh.
W The ₹10 lakh is counted only across the specialised fund's own strategies.
@3|1|T|Split over two strategies
F Investor = Not in this fund house before ; Now puts = ₹6 lakh in one specialised strategy and ₹5 lakh in another ; Both = Under the same specialised investment fund
Q Is the minimum met?
+ Yes. The two strategies are added up
- No. Each strategy needs ₹10 lakh :: The minimum is across all strategies.
- Yes. The minimum is ₹5 lakh for each :: There is no minimum for each strategy.
- No. The total has to be ₹25 lakh :: The total needed is ₹10 lakh.
W The ₹10 lakh is measured at PAN level across all strategies of the specialised fund.
%mfmc para 21.6.1(a) :: This provision allows an investment strategy under the SIF to take unhedged short exposure through derivative instruments of up to 25% of net assets
@2|1|N|How short can it go?
F Vehicle = Specialised investment fund ; Net assets = ₹400 crore ; Unhedged short futures = ₹90 crore
Q Is the short position too large?
+ No. It can go up to ₹100 crore
- No. It can go up to ₹200 crore :: 50 per cent isn't the limit.
- Yes. It can't take unhedged shorts at all :: It can, up to 25 per cent. That is its special feature.
- No. It can go up to twice its net assets :: That is a Category III AIF.
W Unhedged short exposure can reach 25 per cent of net assets: ₹100 crore here.
%mfmc para 21.7.2 :: Maximum duration of notice period shall not exceed 15 working days.
@2|1|C|Twelve days' notice, please
F Vehicle = Specialised investment fund ; Redemptions = Once a week ; Notice period planned = 12 working days
Q Is the notice period too long?
+ No. The longest is 15 working days
- No. The fund sets its own terms :: It can, but only up to the limit.
- Yes. The longest is 10 working days :: 10 working days is the limit on restricting redemptions.
- No. Weekly redemption allows any notice :: The limit applies to all strategies.
W Notice for redemption can't be longer than 15 working days.
%=MFU/PHD/305
@2|1|T|Twenty-eight and careful
F Scheme = Focused Fund ; Shares held = 28 companies ; Equity = 74 per cent of total assets
Q What is wrong?
+ It has too little in equity
- It holds too many stocks :: The most is 30. It has 28.
- It holds too few stocks :: There is a maximum, not a minimum, in this rule.
- Nothing. Both figures are fine :: Equity has to be at least 80 per cent.
W A Focused Fund can hold 30 stocks at most, with at least 80 per cent in equity.
%=MFU/PHD/306
@3|1|T|Too much alike
F Fund house = Runs a Value Fund and a Contra Fund ; Shared holdings between the two = 57 per cent ; Manager = "Good ideas suit both"
Q Is the overlap too large?
+ Yes. It can be 50 per cent at most
- Yes. It can be 25 per cent at most :: The limit is 50.
- No. It can be 60 per cent at most :: The limit is 50.
- No. There is no limit on overlap :: There is one for these two: 50 per cent.
W A fund house can offer both a Value and a Contra fund if their portfolios overlap by not more than 50 per cent.
%=MFU/PHD/307
@2|1|T|Number 262 on the list
F Company = Listed, ranked by full market value ; Rank on the AMFI list = 262 ; Scheme = Mid Cap Fund
Q Does it count as a mid cap?
+ No. Mid caps stop at 250
- No. Mid caps stop at 200 :: They stop at 250.
- Yes. Mid caps stop at 300 :: They stop at 250.
- Yes. Mid caps stop at 500 :: They stop at 250. From 251 it is a small cap.
W Large cap is 1 to 100, mid cap 101 to 250 and small cap 251 onwards, by full market value.
%=MFU/PHD/308
@3|2|T|Six weeks after the new list
F Scheme = Mid Cap Fund ; New AMFI list = Pushed it out of line on 1 July ; Back in line = 14 August
Q Did it take too long?
+ Yes. It had one month
- Yes. It had 15 days :: It had one month.
- No. It had two months :: It had one month.
- No. It had 60 business days :: That is the longest extension for other passive breaches.
W When the AMFI list changes, schemes rebalance within one month.
%=MFU/PHD/309
@3|2|T|Ninety more days, please
F Scheme = Corporate bond fund, open-ended ; First 30 business days = Used up ; Investment Committee = Wants to give 90 business days more
Q Is that too much?
+ Yes. It can give 60 at most
- Yes. It can give 30 at most :: It can give up to 60.
- No. It can give 120 at most :: It can give up to 60.
- No. It can give as many as it likes :: Its limit is 60 business days.
W The normal time is 30 business days. The Investment Committee can add up to 60 more.
%=MFU/PHD/310
@2|0|T|Back in line on Monday
F Scheme = Went past both time limits, but back in its asset mix since Monday ; Asset manager plans = A new scheme next month ; Junior = "We are barred for a year"
Q Does the old breach still bar the new scheme?
+ No. The bar ended with the rebalancing
- No. A breach never bars new schemes :: It does, once both time limits have passed.
- Yes. The bar lasts one year :: It lasts until the portfolio is rebalanced.
- Yes. The bar lasts 90 days :: It lasts until the portfolio is rebalanced.
W The asset manager can't launch a new scheme until the portfolio is rebalanced. Now it is.
%=MFU/PHD/311
@2|1|T|Two weeks and two days
F Event = A market-wide freeze in bond trading ; Redemptions restricted = 12 working days in a row ; Approvals = Both boards
Q Does the restriction go too far?
+ Yes. The most is 10 working days
- Yes. The most is 5 working days :: It is 10, in any 90 calendar days.
- No. The most is 15 working days :: It is 10, in any 90 calendar days.
- No. The boards can set any period :: The limit is 10 working days.
W A restriction can last up to 10 working days in any 90 calendar days.
%=MFU/PHD/312
@3|1|T|Nobody can sell anything
F Scheme = Credit risk fund ; Problem = The whole bond market has frozen ; Approvals = Boards of the asset manager and the trustees
Q Does the bar on restrictions for one bad holding apply?
+ No. The whole market is the problem
- No. A fund can always restrict redemptions :: Only in market-wide trouble.
- Yes. Any illiquid bond brings it in :: Here it isn't one bond, but the market.
- Yes. Credit risk funds can never restrict :: They can, in market-wide trouble.
W The bar is for the illiquidity of one security after a poor decision, not for market-wide trouble.
%=MFU/PHD/313
@3|2|T|A cut, but not deep enough
F Bond = Rated by two agencies ; Agency A = Still AA ; Agency B = Cut from AA to A ; Scheme document = Allows a segregated portfolio
Q Can the fund side-pocket the bond for this cut?
+ No. It is still investment grade
- No. Both agencies have to cut it :: The more cautious rating counts.
- Yes. Any cut is enough :: It has to fall below investment grade.
- Yes. The agencies differ :: A difference isn't the trigger.
W The more cautious rating counts, and the trigger is a cut to below investment grade.
%=MFU/PHD/314
@3|1|T|The payment that didn't come
F Bond = Unrated ; Issuer = Failed to pay the interest due on Monday ; Scheme document = Allows a segregated portfolio
Q Is this a trigger for a side pocket?
+ Yes. It is an actual default
- Yes. Any bad news on the issuer is enough :: For unrated debt it takes an actual default.
- No. The principal has to be missed too :: Interest or principal is enough.
- No. Unrated paper can't be side-pocketed :: It can, after an actual default.
W For unrated debt, the trigger is an actual default in interest or principal.
%=MFU/PHD/317
@2|1|T|Four weeks after allotment
F New fund offer closed = 20 May 2026 ; Units allotted = 27 May 2026 ; All money invested = 24 June 2026
Q Was the money invested too late?
+ No. The limit is 30 business days
- No. The limit is 90 business days :: It is 30, counted from allotment.
- Yes. The limit is 10 business days :: It is 30, counted from allotment.
- Yes. The limit is 15 business days :: It is 30, counted from allotment.
W Money from a new fund offer is invested within 30 business days of allotment. Four weeks is about 20.
%=MFU/PHD/322
@2|1|T|Four per cent unrated
F Scheme = Credit risk fund ; Unrated debt = 4 per cent of net assets ; Approvals = Both boards agreed beforehand
Q Is this over a limit?
+ No. Unrated debt can go to 5 per cent
- No. Unrated debt can go to 10 per cent :: The limit is 5.
- Yes. Unrated debt can go to 3 per cent :: The limit is 5.
- Yes. Unrated debt can go to 2 per cent :: The limit is 5.
W Unrated debt is limited to 5 per cent of net assets, and needs both boards' approval as well.
%=MFU/PHD/325
@3|2|T|No housing finance in it
F Scheme = Short term debt fund ; Financial services sector = 27 per cent of net assets ; Of which, housing finance companies = None
Q Is the sector over its limit?
+ Yes. It can be 20 per cent here
- Yes. It can be 15 per cent here :: The limit is 20.
- No. It can be 30 per cent here :: The extra 10 is only for housing finance companies.
- No. It can be 35 per cent here :: The limit is 20.
W A debt scheme can hold 20 per cent in a sector. The extra 10 per cent is for housing finance companies rated AA and above.
%=MFU/PHD/328
@2|0|T|Three months, to the day
F Deposit offered = 90 days ; Reason = Money waiting to be invested ; Junior = "The longest is a month"
Q Is the term too long?
+ No. The longest is 91 days
- No. The longest is 180 days :: It is 91.
- Yes. The longest is 30 days :: It is 91.
- Yes. The longest is 60 days :: It is 91.
W Deposits for money waiting to be invested can't run beyond 91 days.
%=MFU/PHD/329
@3|1|T|The bank came second
F Scheme = Liquid fund ; Its deposit = With bank A, running for two more months ; Bank A = Now wants to invest in the same scheme
Q Can the bank invest while the deposit runs?
+ No. It has to wait until the deposit ends
- No. A bank can never invest in a liquid fund :: It can, if the scheme has no deposit with it.
- Yes. Only the deposit came first :: The bar works in both directions.
- Yes, up to 10 per cent of the scheme :: No share is allowed while the deposit runs.
W A scheme and a bank can't be in each other at once: no deposit with a bank that invests in the scheme, and no investment while the deposit runs.
%=MFU/PHD/331
@2|1|T|Just over the line
F Buyer = Liquid fund ; Offered = A treasury bill with 97 days left ; Seller = Another scheme of the same fund house
Q Is the bill too long for the liquid fund?
+ Yes. It can be 91 days at most
- Yes. It can be 60 days at most :: The limit is 91.
- No. It can be 120 days at most :: The limit is 91.
- No. Moves between schemes are let off :: The limit applies to them too.
W Liquid funds buy paper of up to 91 days, even from a sister scheme.
%=MFU/PHD/332
@3|1|T|Too much collateral
F Scheme = Overnight fund ; Holds = 8 per cent in treasury bills with 28 days left ; Purpose = Margin and collateral
Q Is this over the limit?
+ Yes. It can be 5 per cent at most
- Yes. It can be 2 per cent at most :: The limit is 5.
- No. It can be 10 per cent at most :: The limit is 5.
- No. Treasury bills have no limit here :: They do in an overnight fund, as they run beyond a day.
W An overnight fund can keep up to 5 per cent in government paper of up to 30 days, for margin and collateral.
%=MFU/PHD/338
@3|1|T|A liquid fund after lunch
F Scheme = Liquid fund ; Application = Tuesday, 12 noon ; Money in the scheme's account = Tuesday, 3 pm ; Holidays = None
Q Does the investor get Monday's closing NAV?
+ No. The money came after 1:30 pm
- No. Liquid funds always use the same day's NAV :: By 1:30 pm they use the NAV of the day before.
- Yes. The application came in time :: The money has to be there by 1:30 pm too.
- Yes. The cut-off is 3 pm :: For liquid funds it is 1:30 pm.
W For liquid funds, both the order and the money have to be in by 1:30 pm to get the NAV of the day before.
%=MFU/PHD/341
@2|2|T|Paid on Friday
F Scheme = Indian equity fund ; Units redeemed = Monday 1 June 2026 ; Paid = Friday 5 June 2026 ; Holidays = Only weekends
Q Was the payment late?
+ Yes. It was due by Thursday
- Yes. It was due by Tuesday :: It has three working days, not one.
- No. It was due by the next Monday :: Five working days are for schemes that invest mostly abroad.
- No. It was due in ten working days :: It has three working days.
W Redemption money is paid within three working days.
%=MFU/PHD/342
@3|0|T|Mostly at home
F Scheme = 35 per cent in overseas shares, the rest in India ; Units redeemed = Monday 1 June 2026 ; Manager plans to pay = Monday 8 June 2026 ; Holidays = Only weekends
Q Does the scheme get the longer time for overseas funds?
+ No. It needs 80 per cent abroad
- No. There is no longer time for any fund :: There is, with at least 80 per cent abroad.
- Yes. It needs 25 per cent abroad :: The line is 80.
- Yes. It needs 10 per cent abroad :: The line is 80.
W Only a scheme with at least 80 per cent in overseas investments has five working days.
%=MFU/PHD/347
@3|2|T|Guarding against a fall
F Scheme = Invests in US shares ; Trade = Index futures on a recognised US exchange ; Purpose = To protect the shares it holds from a fall
Q Does the purpose of this trade fit the rule?
+ Yes. It is a hedge
- Yes. Any purpose is fine on an exchange :: Only hedging and portfolio balancing are.
- No. It has to be for profit :: Trading for profit is what isn't allowed.
- No. Overseas futures are never allowed :: They are, to hedge or rebalance.
W Overseas derivatives have to trade on a recognised exchange and be used only for hedging or portfolio balancing.
%=MFU/PHD/350
@3|1|T|Three trusts, twelve per cent
F Scheme = Multi asset fund ; Units held = 4 per cent of NAV in each of three InvITs ; Total = 12 per cent of NAV
Q Which limit does it break?
+ The one for all InvITs together
- The one for a single issuer :: That is 5 per cent. Each is at 4.
- Both of them :: Each issuer is within its 5 per cent.
- Neither of them :: The total can't be above 10 per cent.
W For InvITs the limits are 5 per cent of NAV in one issuer and 10 per cent in all.
%=MFU/PHD/351
@3|2|T|The bars are still here
F Scheme = Multi asset fund ; Received = Gold bars, when a futures contract settled ; Held since = 1 March 2026 ; Today = 1 October 2026
Q Has it kept the bars too long?
+ Yes. It had 180 days
- Yes. It had 30 days :: That is for some other goods. Gold and silver have 180 days.
- No. It had 365 days :: It had 180.
- No. Gold can be kept for good :: Bars received this way have to be sold.
W Gold and silver received on settlement have to be sold within 180 calendar days. This is 214.
%=MFU/PHD/352
@3|2|T|Fifty kilos too many
F Scheme = Gold ETF ; Gold in the vault = 500 kg ; Gold futures sold = 550 kg
Q Is the futures position allowed?
+ No. It is net short by 50 kg
- No. A gold ETF can't sell futures at all :: It can, while it isn't net short.
- Yes. It is within 20 per cent of the metal :: No net short position is allowed.
- Yes. Futures aren't added to the metal :: The two are looked at together.
W The physical metal and the contracts are looked at together, and the scheme can't be net short.
%=MFU/PHD/354
@2|1|T|An index of eight
F Planned ETF = Tracks a thematic index ; Stocks in the index = 8 ; Largest weight = 20 per cent
Q Is the index too narrow for the ETF?
+ Yes. It needs at least 10 stocks
- Yes. It needs at least 20 stocks :: It needs 10.
- No. It needs at least 5 stocks :: It needs 10.
- No. Thematic indices are let off :: They have their own weight limit, but need 10 stocks too.
W An index for an ETF or index fund needs at least 10 stocks.
%=MFU/PHD/357
@3|2|T|Two days after allotment
F Buyer = Close-ended debt scheme ; Units allotted = Monday 1 June 2026 ; Transfer from a sister scheme = Wednesday 3 June 2026
Q Is the transfer too late?
+ No. It had three business days
- No. It had 30 business days :: It had three.
- Yes. It had to be on the day of allotment :: It had three business days.
- Yes. It had one business day :: It had three.
W A close-ended scheme can take transfers in the first three business days after allotment.
%=MFU/PHD/362
@2|2|T|Shorter than allowed
F Vehicle = Specialised investment fund ; Net assets = ₹400 crore ; Unhedged short futures = ₹130 crore
Q Is the short position too large?
+ Yes. It can go up to ₹100 crore
- Yes. It can go up to ₹40 crore :: That is 10 per cent. The limit is 25.
- No. It can go up to ₹200 crore :: That is half. The limit is 25 per cent.
- No. It can go up to ₹400 crore :: The limit is 25 per cent.
W Unhedged short exposure can reach 25 per cent of net assets: ₹100 crore here.
%=MFU/PHD/363
@2|2|T|A month's notice
F Vehicle = Specialised investment fund ; Redemptions = Once a week ; Notice period planned = 20 working days
Q Is the notice period too long?
+ Yes. The longest is 15 working days
- Yes. The longest is 5 working days :: It is 15.
- No. The longest is 30 working days :: It is 15.
- No. The fund sets any notice it likes :: The limit is 15 working days.
W Notice for redemption can't be longer than 15 working days.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "MF", "MFU/PHD", 301)
