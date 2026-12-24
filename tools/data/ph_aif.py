"""AIF cases for product heads, December 2026. Format: cards2.py."""
import os, runpy
TEXT = """
%aifmc para 3.2.5 :: With respect to the above investors, not more than 2 persons shall act as joint- investors in an AIF.
@2|2|T|Father and daughter, one cheque
F Fund = Category II AIF ; Minimum = ₹1 crore an investor ; Joining together = Father and daughter ; Cheque = ₹1 crore in all
Q Is the ₹1 crore enough?
+ Yes. A parent and child can meet it jointly
- No. Each of them has to bring ₹1 crore :: That is for joint investors who aren't close family.
- Yes. Any two people can share the minimum :: Right outcome, wrong reason. Only a spouse, parent or child can.
- No. They have to be accredited first :: Accreditation isn't needed for a joint holding.
W An investor can join with a spouse, a parent or a child to meet the minimum once. Not more than two people can do this.
@3|2|T|Two brothers, one cheque
F Fund = Category II AIF ; Minimum = ₹1 crore an investor ; Joining together = Two brothers ; Cheque = ₹1 crore in all
Q Is the ₹1 crore too little?
+ Yes. Each brother has to bring ₹1 crore
- No. Close family can share one minimum :: The list is spouse, parent and child. Siblings aren't on it.
- No, if both hold in one demat account :: The demat account doesn't change the minimum.
- Yes. Two people can never hold jointly :: They can. Only the shared minimum is refused here.
W Siblings aren't on the list for a shared minimum, so the full minimum applies to each of them.
@3|2|C|Three names on the form
F Fund = Category III AIF ; Joining together = Husband, wife and son ; Cheque = ₹1 crore in all
Q Can the three of them share one minimum?
+ No. At most two can be joint investors
- Yes. All three are on the family list :: The relationships are fine. The number isn't.
- Yes, as long as each puts something in :: Each must contribute, but only two can join.
- No. A son isn't on the family list :: A son or daughter is on the list.
W The family list covers spouse, parent and child, but not more than two people can act as joint investors.
%aifmc para 3.1.2 :: the manager of the AIF shall not drawdown any further capital contribution from such investor for making investment, until the investor again meets the said conditions.
@3|1|C|The home country slips
F Investor = Foreign, came in two years ago ; Event = No longer meets the country conditions ; Fund's plan = Call ₹5 crore from it for a new deal
Q What should the manager do?
+ Stop calling its money until it qualifies again
- Redeem all its units at the next valuation :: The rule stops new calls. It doesn't force an exit.
- Call the money, as it qualified on day one :: Passing at entry isn't enough for later calls.
- Call the money, but park it in a bank deposit :: No further call can be made for investment.
W An investor that stops meeting the conditions stays in the fund, but no more money can be called from it for investing until it meets them again.
%aifmc para 5.1.3 :: Such investments shall not exceed 25% of the investable funds of the scheme of the AIF.
@2|1|N|A quarter abroad
F Corpus = ₹500 crore ; Investable funds = ₹460 crore ; Plan = ₹110 crore in overseas start-ups
Q Is the plan over the limit?
+ No. The most is ₹115 crore
- No. The most is ₹125 crore :: The 25 per cent is on investable funds, not on the corpus.
- Yes. The most is ₹46 crore :: The overseas limit is 25 per cent, not 10.
- No. SEBI's approval sets the only limit :: The scheme's own 25 per cent applies too.
W 25 per cent of the investable funds of ₹460 crore is ₹115 crore.
%aifmc para 5.1.2 :: means a foreign company whose shares are not listed on any of the recognized stock exchange in India or abroad.
@3|1|C|Listed, but only in London
F Target = Overseas technology company ; Shares = Listed in London, not in India ; Fund has = SEBI's overseas limit
Q Can the AIF buy it under the overseas limit?
+ No. A listing abroad rules it out as well
- Yes. Only an Indian listing rules it out :: The test is any recognised exchange, in India or abroad.
- Yes. The company is outside India :: It must be outside India and also unlisted.
- No. Technology isn't an allowed sector :: The bar here is the listing, not the sector.
W The overseas window is for offshore venture companies, which must not be listed anywhere.
%aifmc para 5.2.4 :: In case the applicant does not utilize the limits allocated within the stipulated period, SEBI may allocate such unutilized limit to other applicants.
@2|2|C|Limit in hand, no deal yet
F SEBI's approval = USD 20 million overseas limit ; Used = USD 8 million ; Time since approval = Five months
Q What happens to the unused USD 12 million?
+ SEBI may give it to other funds
- It stays with the fund for one year :: The fund has four months from approval.
- It carries over to the fund's next scheme :: Unused limit isn't carried to another scheme.
- It has to be used in the next 30 days :: The time ran out at four months.
W The limit has to be used within four months of SEBI's approval. What is left can go to other applicants.
%aifmc para 5.2.3 :: the fresh application shall be dealt with on the basis of the date of its receipt and no preference shall be granted to it in fresh allocation of investment limit.
@3|1|C|Back for a second helping
F Fund = Already used one overseas limit in full ; Now = Applies for more ; Also waiting = A first-time applicant that applied a day earlier
Q Who is dealt with first?
+ The first-time applicant, as it applied earlier
- This fund, as it has used its limit well :: A past allocation gives no preference.
- The first-time applicant, as new funds go first :: Right fund, wrong reason. Only the date counts.
- Both together, sharing what is left :: Applications are taken one by one, by date.
W Limits go on a first come, first served basis. A fresh request gets no preference.
%aifmc para 5.3.1 :: AIFs shall report the utilization of the overseas limits within 5 working days of such utilization on SEBI Intermediary portal.
@2|1|N|Money sent on Monday
F Overseas investment made = Monday 1 June 2026 ; Holidays = Only weekends
Q What is the last day to report the use of the limit?
+ Monday 8 June
- Wednesday 3 June :: Two working days is for unused or surrendered limit.
- Thursday 4 June :: Three working days is for a sale.
- Saturday 6 June :: The five days are working days, not calendar days.
W Use of the limit is reported within five working days.
%aifmc para 5.3.3 :: AIFs shall furnish the sale/divestment details of the overseas investments to SEBI in the format given at Annexure 9 within 3 working days of the divestment
@2|1|T|Money coming back
F Overseas stake sold = Monday 1 June 2026 ; Holidays = Only weekends
Q What is the last day to send SEBI the sale details?
+ Thursday 4 June
- Wednesday 3 June :: Two working days is for unused or surrendered limit.
- Monday 8 June :: Five working days is for using the limit.
- Wednesday 1 July :: Thirty days isn't the period here.
W A sale is reported within three working days, so that the overall limit can be updated.
%aifmc para 5.2.5 :: to the extent of investment made in the said overseas investee company, shall be available to all AIFs (including the selling AIF) for reinvestment.
@3|1|N|How much limit comes back?
F Invested abroad = USD 10 million ; Sold for = USD 16 million
Q How much limit does this free up, and for whom?
+ USD 10 million, for all AIFs
- USD 16 million, for all AIFs :: The profit part doesn't free up limit.
- USD 10 million, only for this fund :: It goes back to the common pool.
- USD 16 million, only for this fund :: Both the amount and the owner are wrong.
W Only the amount first invested returns to the limit, and any AIF can use it.
%aifmc para 5.1.7 :: AIFs shall not invest in Joint venture/Wholly Owned Subsidiary while making overseas investments.
@2|1|C|All of it, please
F Fund = Category II AIF ; Overseas target = Unlisted company in Singapore ; Offer = Buy 100 per cent and run it
Q Can the fund take the offer?
+ No. It can't own a subsidiary abroad
- Yes, if it is under 25 per cent of the scheme :: Size isn't the problem. The structure is.
- Yes. The company is unlisted :: That is needed, but it isn't enough.
- No. A Singapore company isn't allowed :: A country with the right regulator link is fine.
W AIFs can't put overseas money into a joint venture or a wholly owned subsidiary.
%aifmc para 7.1.3 :: The limit for investment in listed equity shall be calculated based on the NAV of the fund on the business day immediately preceding the date on which the Category III AIF makes such investment.
@3|2|N|Whose NAV is it anyway?
F Fund = Category III AIF, limit of 10 per cent on NAV ; NAV on Tuesday = ₹200 crore ; NAV on Wednesday = ₹220 crore ; Purchase of listed shares = Wednesday
Q What is the most it can hold in one company?
+ ₹20 crore, on Tuesday's NAV
- ₹22 crore, on Wednesday's NAV :: It is the business day before the purchase.
- ₹21 crore, on the average of the two :: No average is used.
- ₹50 crore, as the limit is 25 per cent :: 25 per cent is for Category I and II.
W A Category III fund that uses NAV works from the business day before it buys.
@3|2|E|Borrowed money in the base
F Fund = Category III AIF on the NAV basis ; Own net assets = ₹300 crore ; Borrowed = ₹100 crore ; Desk's base for the limit = ₹400 crore
Q What is wrong with the desk's base?
+ It counts the borrowed ₹100 crore
- It should be the corpus, not the NAV :: The choice is between investable funds and NAV.
- It should be twice the NAV, for leverage :: Leverage doesn't enlarge this base.
- Nothing. Assets under management is right :: Borrowed funds must be left out.
W NAV for this limit leaves out any money the fund has borrowed, so the base is ₹300 crore.
%aifmc para 7.1.3(c) :: shall be rectified within 30 days from the date of the breach.
@2|2|C|The share price did it
F Fund = Category III AIF on the NAV basis ; Bought = Listed shares at 9 per cent of NAV ; Now = 12 per cent, only because the price rose
Q What must the fund do?
+ Bring it within the limit in 30 days
- Nothing, as it didn't buy any more :: A passive breach has to be put right too.
- Sell the excess by the next working day :: That is the clock for a leverage breach.
- Switch to the investable funds basis :: The basis can't change during the scheme.
W A breach caused only by market prices is rectified within 30 days.
%aifmc para 7.1.2 :: The basis for calculating investment concentration norm shall not be changed during the term of the scheme.
@2|2|C|The other base suits us better
F Fund = Category III AIF ; Basis in its placement memorandum = Investable funds ; Now wants = NAV, as it has grown
Q Can it switch?
+ No. The basis stays for the scheme's life
- Yes, with two-thirds of investors agreeing :: Investor consent doesn't open this up.
- Yes, from the next financial year :: There is no yearly choice.
- No. NAV is only for large value funds :: Any Category III fund could have chosen NAV at the start.
W The choice is disclosed up front and can't change during the term of the scheme.
%aifmc para 7.2.3 :: The leverage of a Category III AIF shall not exceed 2 times of the NAV of the fund.
@2|2|N|Longs plus shorts
F NAV = ₹100 crore ; Long positions = ₹130 crore ; Short positions = ₹90 crore ; Offsetting = None allowed
Q Is the fund over its leverage limit?
+ Yes. Its leverage is 2.2 times
- No. Its leverage is 0.4 times :: Longs and shorts are added, not netted.
- No. Its leverage is 1.3 times :: Shorts count as well as longs.
- Yes. Any leverage above 1 is barred :: The limit is 2 times the NAV.
W ₹130 crore plus ₹90 crore is ₹220 crore, or 2.2 times the NAV. The limit is 2 times.
@3|3|T|Longs, shorts and a hedge
F NAV = ₹100 crore ; Long positions = ₹130 crore ; Short positions = ₹90 crore ; Offsetting = ₹40 crore of the total, a hedge that qualifies
Q Is the fund within its leverage limit?
+ Yes. Its leverage is 1.8 times
- No. Its leverage is 2.2 times :: That is the gross figure, before the hedge is set off.
- Yes. Its leverage is 0.9 times :: Exposure after the set-off is ₹180 crore.
- No. Hedges can't be set off :: They can, when they meet the conditions.
W Exposure is ₹220 crore less the ₹40 crore that can be set off, which is ₹180 crore, or 1.8 times.
%aifmc para 7.2.6 :: Options bought = Option Premium Paid * Lot Size * Number of Contracts … Options sold = Market price of underlying * Lot size * Number of contracts
@3|1|N|Buying the option
F Share price = ₹1,000 ; Fund bought = 10 call contracts of 500 shares each ; Premium paid = ₹20 a share
Q How much exposure does this add?
+ ₹1 lakh
- ₹50 lakh :: That is the sum for options sold.
- ₹51 lakh :: The price and the premium aren't added.
- Nil, as the loss is limited :: The premium paid is counted.
W For options bought, it is premium x lot size x contracts: 20 x 500 x 10 = ₹1 lakh.
@3|1|T|Selling the option
F Share price = ₹1,000 ; Fund sold = 10 call contracts of 500 shares each ; Premium received = ₹20 a share
Q How much exposure does this add?
+ ₹50 lakh
- ₹1 lakh :: That is the sum for options bought.
- ₹49 lakh :: The premium isn't taken off.
- Nil, as the premium is income :: A sold option carries the full price risk.
W For options sold, it is the share's market price x lot size x contracts: 1,000 x 500 x 10 = ₹50 lakh.
%aifmc para 7.2.7 :: Long put positions shall be considered as short exposure and short put positions shall be considered as long exposure.
@3|1|E|Which side is it on?
F Fund's position = Has sold put options on a bank's shares ; Risk sheet says = Short exposure
Q Is the risk sheet right?
+ No. A sold put is long exposure
- Yes. Anything sold is short exposure :: Selling a put gains when the price rises.
- No. A sold put isn't exposure at all :: It counts, at the share's market price.
- Yes. All puts are short exposure :: Only a put that is bought is short exposure.
W A bought put counts as short, and a sold put counts as long.
%aifmc para 7.2.4 :: may undertake leverage not exceeding two times of the value of portfolio (NAV) after excluding the value of investment in units of other AIFs
@3|1|N|Units of other funds in the mix
F NAV = ₹200 crore ; Of which, units of other AIFs = ₹60 crore ; Fund = Category III
Q What is its largest allowed exposure?
+ ₹280 crore
- ₹400 crore :: The units of other AIFs come out of the base first.
- ₹340 crore :: The units are taken off before doubling, not after.
- ₹140 crore :: The limit is two times the base.
W Take off the ₹60 crore of AIF units, then double: 2 x ₹140 crore = ₹280 crore.
%aifmc para 7.3.2 :: All Category III AIFs shall report to the custodian the amount of leverage at the end of the day (based on closing prices), by the end of next working day
@2|1|C|The daily number
F Fund = Category III AIF that uses leverage ; Breach today = None
Q Who gets today's closing leverage figure, and when?
+ The custodian, by the end of the next working day
- SEBI, by 10 am on the next working day :: That is the custodian's report after a breach.
- The investors, by 10 am on the next working day :: Investors are told that fast only after a breach.
- Nobody, as there was no breach :: The figure is reported every day.
W The fund reports its closing leverage to the custodian by the end of the next working day, breach or not.
%aifmc para 7.3.3(b) :: The custodian shall report to SEBI providing name of the fund, the extent of breach and reasons for the same before 10 a.m. on the next working day.
@2|2|C|Over the line on Tuesday
F Fund = Category III AIF ; Breach of leverage = Tuesday ; Fund told you = Tuesday evening ; You are = Its custodian
Q What must you do?
+ Report it to SEBI before 10 am on Wednesday
- Tell the investors before 10 am on Wednesday :: That report is the fund's job.
- Wait to see if it squares off by Wednesday evening :: The report comes before the square-off is due.
- Report it to SEBI by the end of the month :: A breach is reported the next morning.
W The custodian tells SEBI before 10 am the next working day. The fund tells its investors in the same time.
@3|1|C|Back within the limit
F Breach = Tuesday ; Excess squared off = Wednesday afternoon ; You are = The fund's custodian
Q Is anything left for you to do?
+ Yes. Confirm the square-off to SEBI on Wednesday
- No. The breach report has already gone :: A second report confirms the square-off.
- Yes. Confirm it to every investor on Wednesday :: The fund confirms to investors.
- No. The fund confirms it to SEBI :: The custodian does that.
W The custodian confirms the square-off to SEBI by the end of the day it is done.
%aifmc para 7.3.3(a) :: The AIF shall square off the excess exposure and bring back the leverage within the specified limit by end of next working day.
@2|1|N|How long to fix it?
F Fund = Category III AIF ; Leverage went over 2 times = Friday ; Next working day = Monday
Q By when must the leverage be back within the limit?
+ The end of Monday
- 10 am on Monday :: That is when investors must have been told.
- The end of Friday :: The custodian is told that day, but the fix has one more working day.
- 30 days from Friday :: Thirty days is for a passive concentration breach.
W The excess is squared off by the end of the next working day.
%aifmc para 7.5.1 :: the amount of investment retained by the investor in the fund does not fall below the specified minimum limit as provided under the AIF Regulations.
@2|2|N|Taking some out
F Scheme = Open-ended, Category III ; Investor holds = ₹1.6 crore, not accredited ; Wants to redeem = ₹80 lakh
Q Can the AIF pay out ₹80 lakh?
+ No. It would leave less than ₹1 crore
- Yes. Open-ended units can be redeemed freely :: Not if what is left falls below the minimum.
- Yes. The minimum applies only at entry :: It applies after a partial redemption too.
- No. Partial redemption isn't allowed at all :: It is, up to ₹60 lakh here.
W After a partial redemption the investor must still hold the minimum. Here only ₹60 lakh can go.
%aifmc para 7.5.6 :: During the suspension of the redemptions, the Manager shall not accept new subscriptions.
@2|1|C|The door that shuts one way
F Scheme = Open-ended, Category III ; Today = Redemptions suspended in a market crisis ; New investor = Wants to buy units
Q Can the manager take the new money?
+ No. New money stops while redemptions are stopped
- Yes. Only money going out is suspended :: Both directions stop.
- Yes, as it would help to pay those leaving :: That is exactly what the rule prevents.
- No. A suspended scheme has to be wound up :: The scheme goes on, and the suspension is reviewed.
W During a suspension of redemptions, the manager can't accept new subscriptions.
%aifmc para 7.6.2 :: The AIF shall take necessary action to bring back the scheme size to INR 20 Crore within 3 months from the date of such breach.
@2|1|N|Shrinking below the line
F Scheme = Open-ended, Category III ; Size after a redemption request = ₹17 crore ; Date = 10 June 2026
Q How long does it have to get back to ₹20 crore?
+ Three months
- Two working days :: That is the time to tell SEBI.
- Thirty days :: That is for a passive concentration breach.
- Six months :: The rule gives three.
W SEBI is told in two working days, and the size has to be restored within three months. If not, the scheme is wound up.
%aifmc para 9.2 :: SSF shall accept an investment of value not less than INR 10 crore from an investor. In case of an accredited investor, the SSF shall accept an investment of value not less than INR 5 crore.
@2|2|N|Six crore for a special situation fund
F Fund = Special situation fund ; Cheque = ₹6 crore ; Investor = A company, not accredited
Q Can the fund accept it?
+ No. This investor needs ₹10 crore
- Yes. The minimum is ₹5 crore :: ₹5 crore is for an accredited investor.
- Yes. AIFs need only ₹1 crore :: Special situation funds have a higher minimum.
- No. This investor needs ₹25 crore :: ₹25 crore is for a large value fund.
W The minimum is ₹10 crore, or ₹5 crore for an accredited investor.
@2|2|T|The same six crore, accredited
F Fund = Special situation fund ; Cheque = ₹6 crore ; Investor = A company, accredited
Q Can the fund accept it?
+ Yes. This investor needs only ₹5 crore
- Yes. No minimum applies once accredited :: That is so for other AIFs. This fund still has a ₹5 crore floor.
- No. Every investor here needs ₹10 crore :: An accredited one needs ₹5 crore.
- No. This fund is closed to companies :: Companies can invest in it.
W Accreditation lowers the minimum here to ₹5 crore. It doesn't remove it.
%aifmc para 9.1 :: Each scheme of SSF shall have a corpus of at least INR 100 crore.
@2|1|T|How big must it be?
F Fund = Special situation fund ; First scheme's corpus = ₹60 crore
Q Is the scheme too small?
+ Yes. It needs at least ₹100 crore
- No. It is above ₹20 crore :: ₹20 crore is the floor for other schemes.
- No. It is above ₹50 crore :: There is no ₹50 crore test.
- Yes. It needs at least ₹500 crore :: The floor is ₹100 crore.
W A special situation fund's scheme needs a corpus of at least ₹100 crore, five times the usual floor.
%aifmc para 10.2.2 :: A determination made by a Manager shall be recognised across Managers of the same Group for AIFs, SIFs and portfolio management services during the validity period.
@3|1|T|Accredited next door
F Investor = Accredited by an AIF manager last year ; Now joining = A portfolio manager in the same group
Q Can the portfolio manager skip its own check?
+ Yes. The group can rely on the first check
- No. Each manager has to check for itself :: Managers of the same group recognise each other's check.
- No. AIF and portfolio clients are checked apart :: The check covers AIFs, specialised funds and portfolio services.
- Yes. Accreditation holds with every manager :: Right outcome, wrong reason. It travels only within the group.
W A manager's accreditation is good across its own group while it is valid.
@3|1|T|Accredited down the road
F Investor = Accredited by an AIF manager last year ; Certificate from an agency = None ; Now joining = A manager in another group
Q Can the new manager rely on last year's check?
+ No. It has to make a fresh one
- Yes. It is valid for three years :: Valid, but only inside the first manager's group.
- Yes, with a letter from the first manager :: A letter doesn't carry it to another group.
- No. Only an agency can accredit now :: Managers can still do it themselves.
W Outside the group, accreditation is determined afresh. An agency's certificate, by contrast, must be relied on.
%aifmc para 10.5.4 :: An investor who is an Accredited Investor at the time of onboarding into a scheme shall continue to be reckoned as an Accredited Investor for the remaining life of that scheme.
@3|2|C|Expired in year four
F Scheme = For accredited investors only, seven years ; Investor = Accredited when it joined ; Now = Year four, and the accreditation has lapsed
Q What is its status in this scheme?
+ Still accredited, for the life of the scheme
- Not accredited, until it renews :: It doesn't have to renew for this scheme.
- Still accredited, but only for one more year :: There is no such limit.
- Not accredited, and its units must be redeemed :: Nothing forces it out.
W Status is fixed when the investor joins the scheme and lasts for that scheme's life. A new scheme needs a valid one.
%aifmc para 10.3.3 :: the value of the primary residence of the individual, Karta of HUF and the Sole Proprietor respectively, shall not be considered for calculation of net worth.
@2|2|N|The house doesn't count
F Net worth, all in = ₹9 crore ; Financial assets = ₹4 crore ; Own home, included above = ₹2.5 crore ; Yearly income = ₹60 lakh
Q Does this person miss the ₹7.5 crore net worth test?
+ Yes. It is ₹6.5 crore without the home
- No. It is ₹9 crore, over the line :: The home the person lives in is left out.
- No. Half of it is in financial assets :: The asset split is fine, but the total falls short.
- Yes. The income is below ₹1 crore :: The net worth test stands without income.
W The main home comes out first: ₹9 crore less ₹2.5 crore is ₹6.5 crore, below ₹7.5 crore.
%aifmc para 10.3.4 :: Where the joint holders are spouses, their combined income/ net worth should meet the eligibility criteria for AI.
@3|1|T|Husband and wife together
F Joint holders = Husband and wife ; Incomes = ₹1.2 crore and ₹90 lakh ; Test used = Income of ₹2 crore
Q Do they pass as joint holders?
+ Yes. Together they earn ₹2.1 crore
- No. One of them has to earn ₹2 crore :: That is the test for a parent and child.
- No. Each of them has to earn ₹2 crore :: Spouses are looked at together.
- Yes. Joint holders need no test :: Right outcome, wrong reason. The combined figure is tested.
W Spouses add up their income or net worth.
@3|1|T|Mother and son together
F Joint holders = Mother and son ; Incomes = ₹1.2 crore and ₹90 lakh ; Test used = Income of ₹2 crore
Q Do they pass as joint holders?
+ No. One of them has to pass alone
- Yes. Together they earn ₹2.1 crore :: Only spouses add up their figures.
- No. Both of them have to pass alone :: One of the two is enough.
- Yes. Family members are counted as one :: Parent and child aren't combined.
W For a parent and child, at least one must qualify independently. Neither does here.
%aifmc para 12.1.1 :: The First Close of a scheme shall be declared not later than 12 months from the date on which the AIF becomes eligible to launch its scheme
@2|1|N|A slow fund raise
F Eligible to launch = 1 June 2026 ; First close declared = Not yet ; Today = 15 June 2027
Q What must the fund do to go on with this scheme?
+ File a fresh application and pay the fee
- Nothing. It has 18 months in all :: The limit is 12 months.
- Ask the investors for a one-year extension :: Investors can't extend this date.
- Declare a first close now, whatever its size :: The time has passed, and the minimum corpus is also needed.
W A first close has to come within 12 months. After that the scheme has to be filed again with SEBI.
%aifmc para 12.2.1 :: The tenure of close ended schemes of AIFs shall be calculated from the date of declaration of the First Close.
@3|2|N|When does the clock start?
F Placement memorandum filed = 1 March 2026 ; First close = 1 September 2026 ; Final close = 1 June 2027 ; Tenure = Seven years
Q When does the seven-year term end?
+ 31 August 2033
- 28 February 2033 :: The filing date doesn't start the term.
- 31 May 2034 :: The final close was the old starting point.
- Seven years from the first investment :: The first investment isn't the test.
W The tenure runs from the first close, so seven years from 1 September 2026.
%aifmc para 12.2.2 :: Prior to declaration of the First Close, the investor may withdraw or reduce commitment provided to such scheme of an AIF.
@3|1|T|Cold feet before the close
F Investor = Signed for ₹10 crore ; First close = Not declared yet ; Now wants = To cut it to ₹4 crore
Q Can the investor cut its commitment?
+ Yes. It is free to until the first close
- No. A signed commitment is binding :: Not before the first close.
- Yes, but only if the tenure has changed :: The right isn't tied to a change in tenure.
- No. It can withdraw in full, but not cut :: Both are allowed.
W Until the first close, an investor may withdraw or reduce its commitment.
%aifmc para 12.1.4 :: The commitment provided by sponsor or manager at the time of declaration of First Close, to the extent to meet the aforesaid minimum corpus requirement, shall not be reduced or withdrawn or transferred, post First Close.
@3|2|N|The sponsor tops it up
F Outside commitments at first close = ₹14 crore ; Sponsor's commitment = ₹9 crore ; Minimum corpus = ₹20 crore ; Later = The sponsor wants to cut its share
Q How far can the sponsor cut its ₹9 crore?
+ To ₹6 crore, the part that met the minimum
- Not at all, as all of it is locked :: Only the part needed to reach the minimum is.
- To nil, once other investors join :: The part used at first close stays, even then.
- To ₹1 crore, the usual minimum :: The usual minimum isn't the test.
W ₹14 crore needed ₹6 crore more to reach ₹20 crore. That ₹6 crore can't be cut, withdrawn or transferred.
%aifmc para 14.1.3(c) :: The amount borrowed shall not exceed twenty per cent of the investment proposed to be made in the investee company, or ten per cent of the investable funds of the scheme of AIF, or the commitment pending to be drawn down from investors other than the investor(s) who has failed to provide the drawdown amount, whichever is lower.
@3|0|N|The lowest of three
F Investment planned = ₹80 crore ; Investable funds = ₹300 crore ; Still to be called from the other investors = ₹25 crore ; Reason = One investor hasn't paid its call
Q What is the most the Category II fund can borrow?
+ ₹16 crore
- ₹30 crore :: That is 10 per cent of investable funds, but it isn't the lowest.
- ₹25 crore :: That is the money still to be called, but it isn't the lowest.
- ₹71 crore :: The three figures aren't added.
W The three limits are ₹16 crore, ₹30 crore and ₹25 crore. The lowest applies.
@3|2|T|The same deal, nearly fully called
F Investment planned = ₹80 crore ; Investable funds = ₹300 crore ; Still to be called from the other investors = ₹5 crore ; Reason = One investor hasn't paid its call
Q What is the most the Category II fund can borrow?
+ ₹5 crore
- ₹16 crore :: That is 20 per cent of the deal, but ₹5 crore is lower.
- ₹30 crore :: That is 10 per cent of investable funds, but ₹5 crore is lower.
- Nil, as the fund is nearly fully called :: Some commitment is still pending, so some room is left.
W The limits are ₹16 crore, ₹30 crore and ₹5 crore. The lowest is ₹5 crore.
%aifmc para 14.1.3(d) :: The cost of such borrowing shall be charged only to investor(s) who failed to provide the drawdown amount for making investments.
@2|1|C|Who pays the interest?
F Fund = Category II AIF ; Loan = Taken because one investor paid its call late ; Interest = ₹12 lakh
Q Who bears the ₹12 lakh?
+ The investor who paid late
- All investors, in proportion to their units :: The others didn't cause it.
- The manager, from its fee :: The rule puts it on the late investor.
- The scheme, as a fund expense :: That would spread it over everyone.
W The cost of this borrowing is charged only to the investor who failed to pay.
%aifmc para 14.1.4 :: The cooling off period of thirty days shall be calculated from the date of repayment of previous borrowing.
@3|1|N|Too soon to borrow again
F First loan taken = 1 June 2026 ; First loan repaid = 20 June 2026 ; Fund = Category I AIF
Q From when can it borrow again?
+ After 20 July
- After 1 July :: The 30 days don't run from the day the loan was taken.
- Straight away, as the first loan is repaid :: There has to be a gap.
- After 20 September :: The gap is 30 days, not three months.
W Thirty days must pass between two borrowings, counted from the date of repayment.
%aifmc para 14.2.2(f) :: shall not be interpreted as allowing schemes of Category I and II AIFs to extend any form of guarantee for investee company.
@3|2|T|A pledge, or a promise to pay?
F Fund = Category II AIF ; Company = Runs toll roads ; Lender asks for = The fund's guarantee for the company's loan
Q Can the fund give it?
+ No. It can pledge its shares, but not guarantee
- Yes. Road companies are on the approved list :: That helps with a pledge, not with a guarantee.
- Yes, if the placement memorandum says so :: Disclosure doesn't make a guarantee allowed.
- No. Category II funds can't pledge or guarantee :: A pledge is allowed in infrastructure companies.
W The fund may create a charge on its shares in an infrastructure company. It can't guarantee the loan.
%aifmc para 14.2.2(c) :: The duration of encumbrance created on the equity investments shall not be greater than the residual tenure of the scheme
@3|1|N|The pledge that outlives the fund
F Scheme's time left = Four years ; Lender's loan = Ten years ; Pledge asked for = Ten years, on the fund's shares in a power company
Q What is the longest pledge the fund can give?
+ Four years
- Ten years, to match the loan :: It can't go beyond the scheme's own life.
- Five years, with the liquidation period :: The limit is the scheme's remaining tenure.
- One year, renewed each year :: There is no yearly rule.
W The pledge can't last longer than the remaining tenure of the scheme.
%aifmc para 14.2.2(g) :: shall not create encumbrance on their investments in foreign investee companies.
@3|1|T|The same pledge, abroad
F Fund = Category I AIF ; Company = Runs a port, incorporated in Dubai ; Asked for = A pledge of the fund's shares for the port's loan
Q Can the fund give the pledge?
+ No. The company is foreign
- Yes. A port is infrastructure :: The sector is right, but foreign holdings are kept out.
- Yes, if the loan is for the port only :: The use of the loan doesn't cure it.
- No. Category I funds can't pledge at all :: They can, for Indian infrastructure companies.
W A pledge is possible only on Indian infrastructure companies, never on a foreign investee company.
%aifmc para 17.2.2 :: the custodian for a scheme of an AIF shall be appointed prior to the date of first investment of the scheme.
@2|2|T|First deal on Friday
F Scheme = New, Category II ; First close = Last month ; First investment = Friday ; Custodian = Agreement to be signed next week
Q Can the Friday deal go ahead?
+ No. The custodian has to be in place first
- Yes. It is needed only within 30 days :: There is no grace after the first investment.
- Yes. Small Category II funds are excused :: Every AIF needs one, whatever its size.
- No. It was needed before the first close :: The test is the first investment, not the first close.
W The custodian is appointed before the scheme's first investment.
%aifmc para 11.2.2(c) :: their units held in Aggregate Escrow Demat Account shall be transferred to the respective investors’ demat accounts within 5 working days.
@2|1|N|The demat details arrive
F Units = In the fund's Aggregate Escrow Demat Account ; Investor sends its demat details = Monday 1 June 2026 ; Holidays = Only weekends
Q By when must the units reach the investor's account?
+ Monday 8 June
- Wednesday 3 June :: The time is five working days, not two.
- Wednesday 1 July :: Thirty days isn't the period.
- Before the next capital call :: The date isn't tied to a call.
W The units move out of the escrow account within five working days.
@3|1|C|A sale out of the escrow account
F Units = In the Aggregate Escrow Demat Account ; Investor = Hasn't given any demat details ; Request = Transfer the units to a buyer
Q Can the transfer be made from the escrow account?
+ No. They can move only to the investor's own account
- Yes. The buyer has a demat account :: The escrow account can't be used for a sale.
- Yes, with the manager's approval :: Approval doesn't open this up.
- No. Units of an AIF can't be transferred :: They can, once they are in the investor's account.
W The escrow account has one exit: to the investor's own demat account.
%aifmc para 11.6.1 :: Any investment made by an AIF on or after July 01, 2025 shall be held in dematerialised form only, irrespective of whether the investment is made directly in the investee company or is acquired from another entity.
@2|1|T|Bought from another investor
F Shares = Unlisted, on paper ; Seller = Another fund, which has held them since 2019 ; AIF buys them = August 2026
Q Can the AIF keep them on paper?
+ No. Its own purchase came after 1 July 2025
- Yes. They were issued before 1 July 2025 :: The test is when this AIF invested.
- Yes. They weren't bought from the company :: Second-hand purchases are covered too.
- No. All AIF holdings must be in demat :: Right outcome, too wide. Some older ones are excused.
W Anything an AIF buys on or after 1 July 2025 must be in demat form, from the company or from another holder.
%aifmc para 20.7.2(b) :: details of its investment, which would result in the scheme holding 10 percent or more of equity/equity-linked securities issued by an investee company (on a fully-diluted basis), to its custodian within 30 days of investment
@3|2|N|Sixty per cent from across the border
F Scheme = 60 per cent of the corpus comes from a country sharing a land border ; Investment = 12 per cent of an Indian company, fully diluted ; Date = 1 July 2026
Q What must the scheme send its custodian?
+ Details of the deal, within 30 days
- Nothing, as 12 per cent is a small stake :: From 10 per cent the report is due.
- Details of the deal, within 10 working days :: That is the custodian's own time to report to SEBI.
- A copy of the Government's approval, that day :: The rule asks for a report on the investment.
W Above 50 per cent from such countries, a stake of 10 per cent or more is reported to the custodian in 30 days.
@3|1|T|The same scheme, a smaller stake
F Scheme = 60 per cent of the corpus comes from a country sharing a land border ; Investment = 6 per cent of an Indian company, fully diluted
Q Does the scheme report this one to its custodian?
+ No. The stake is under 10 per cent
- Yes. The scheme is over 50 per cent :: That brings the checks. The report starts at a 10 per cent stake.
- Yes. Every deal of such a scheme is reported :: Only stakes of 10 per cent or more are.
- No. Such schemes report only to SEBI :: Reports go through the custodian.
W Due diligence is still needed before investing, but the report starts at 10 per cent.
%aifmc para 20.7.2(b) :: Custodians shall compile such … information received from AIFs on a monthly basis and report to SEBI within 10 working days from the end of the month.
@2|1|N|Your turn to report
F You are = Custodian to several AIFs ; Land-border reports received = In June 2026
Q When must the compiled report reach SEBI?
+ Within 10 working days of 30 June
- Within 30 days of each investment :: That is the AIF's time to tell you.
- Within 15 days of the quarter's end :: That is the AIF's activity report.
- Within 7 working days of 30 June :: That isn't the period for this report.
W The custodian compiles these monthly and reports within 10 working days of the month's end.
%aifmc para 20.3.2(a) :: For every scheme of AIFs having an investor, or investors belonging to the same group, who contribute(s) 50 percent or more to the corpus of the scheme, necessary due diligence
@3|1|N|One group behind the scheme
F Scheme = Wants to bid as a QIB in an IPO ; Largest investors = Two companies of one group, with 30 and 22 per cent
Q Is the extra due diligence needed before the bid?
+ Yes. The group holds 52 per cent
- No. Neither company reaches 50 per cent :: Companies of the same group are added together.
- No. Every AIF is a QIB already :: It is, but the check stops others using that status.
- Yes. It is needed for every QIB bid by an AIF :: Right outcome, too wide. It starts at 50 per cent.
W Where one investor or one group gives 50 per cent or more, checks are made before QIB benefits are used.
%aifmc para 21.1.2 :: A limited Quarterly Activity Report shall be submitted by all AIFs online on the SI Portal in prescribed format within 15 calendar days from the end of each such quarter.
@2|0|N|The September quarter
F Quarter ended = 30 September 2026 ; Report = Quarterly Activity Report
Q What is the last date?
+ 15 October
- 30 October :: Thirty days is for the yearly report.
- 21 October :: It is 15 calendar days, not working days.
- 29 November :: Sixty days is the Category III report to investors.
W The quarterly report is due within 15 calendar days of the quarter's end.
@3|0|T|The March quarter
F Quarter ended = 31 March 2027 ; Report = Quarterly Activity Report
Q What must the AIF file for this quarter?
+ Only the Annual Activity Report, in 30 days
- The quarterly report in 15 days, then the annual one :: No separate quarterly report is filed for March.
- Only the quarterly report, in 15 days :: The yearly report takes its place.
- Nothing until the June quarter :: The yearly report is due by 30 April.
W The annual report already holds the quarterly data, so March has just one filing.
%aifmc para 23.1.5 :: provided that it obtains consent of at least 75% of the investors by value of their investment in the scheme of the AIF.
@3|1|C|No bid, but the investors agree
F Scheme = Has unsold shares at the end of its liquidation period ; Bids arranged = For 15 per cent of their value ; Investors in favour = 78 per cent by value
Q Can it enter a dissolution period?
+ Yes. The investors' consent is enough here
- No. Bids for 25 per cent are a must :: Falling short of that doesn't end the option.
- No. It needs 90 per cent when bids fall short :: The figure is 75 per cent.
- Yes. Any bid at all will do :: Right outcome, wrong reason. The consent carries it.
W The manager must try for a 25 per cent bid. If it can't, 75 per cent by value can still approve the dissolution period.
%aifmc para 25.2.3 :: the time period for such retention shall not exceed three years from the end of permissible fund life of the AIF/scheme of AIF.
@3|1|N|Keeping some money back
F Scheme's life ended = 30 June 2026 ; Kept back = ₹2 crore, for closing expenses with invoices
Q Until when can the ₹2 crore be kept?
+ 30 June 2029
- 30 June 2027 :: One year is the liquidation period.
- 30 June 2031 :: Five years isn't the limit here.
- Until every expense is paid, however long :: This ground has a three-year limit.
W Money kept for closing expenses can be held for up to three years from the end of the fund's life.
%aifmc para 25.4.1 :: No management fees shall be charged in respect of any of its scheme(s).
@2|1|C|A sleeping fund
F Fund = Tagged as an Inoperative Fund ; Reason = A tax case is still running ; Manager = Sends its usual fee invoice
Q Can the fee be charged?
+ No. An inoperative fund pays no such fee
- Yes. The manager is still looking after money :: The tag rules out management fees.
- Yes, at half the usual rate :: There is no reduced rate.
- No. Fees stop only after the licence goes back :: They stop with the tag.
W With this tag there are no new schemes and no management fees.
%aifmc para 13.2.1 :: The cost paid towards such fee by manager/sponsor shall not be passed on to the investors of the AIF in any manner.
@2|1|C|The change-of-manager bill
F Event = The AIF changes its manager ; SEBI's fee = Equal to the registration fee ; Draft budget = Charges it to the scheme
Q Who should pay the fee?
+ The manager or sponsor, not the investors
- The scheme, as it is a regulatory cost :: It can't be passed on to investors.
- The investors who voted for the change :: No investor bears it.
- Nobody, as the fee is only for new funds :: A change of manager carries this fee.
W The fee stays with the manager or sponsor.
%aifmc para 13.2.5 :: The prior approval granted by SEBI in this regard shall be valid for a period of 6 months from the date of SEBI communication for the approval.
@2|1|N|An approval going stale
F SEBI approved a new sponsor = 1 February 2026 ; Change made = Not yet ; Today = 20 August 2026
Q Can the fund go ahead on that approval?
+ No. It lapsed after six months
- Yes. It is valid for one year :: The period is six months.
- Yes, on paying the fee now :: The fee doesn't revive the approval.
- No. It lapsed after 15 days :: Fifteen days is the time to pay the fee.
W SEBI's approval lasts six months from its letter.
%=AIF/PHD/304
@3|1|T|Back in good standing
F Investor = Foreign, stopped meeting the country conditions last year ; Today = Meets them again ; Fund's plan = Call ₹5 crore from it for a new deal
Q Can the manager call the money?
+ Yes. The stop ends once it qualifies again
- Yes. The conditions matter only on day one :: They matter for every later call as well.
- No. Its commitment lapsed last year :: The calls were only on hold.
- No. It has to join again as a new investor :: It stayed in the fund all along.
W No money is called from the investor for investing until it meets the conditions again. Now it does.
%=AIF/PHD/305
@2|2|T|Seven crore more
F Corpus = ₹500 crore ; Investable funds = ₹460 crore ; Plan = ₹122 crore in overseas start-ups
Q Is the plan over the limit?
+ Yes. The most is ₹115 crore
- Yes. The most is ₹46 crore :: That is 10 per cent. The limit is 25.
- No. The most is ₹125 crore :: That is 25 per cent of the corpus. Investable funds count.
- No. The most is ₹230 crore :: That is half. The limit is 25 per cent.
W 25 per cent of the investable funds of ₹460 crore is ₹115 crore.
%=AIF/PHD/306
@3|1|T|Not listed anywhere
F Target = Overseas technology company ; Shares = Not listed in India or abroad ; Junior = "It isn't listed, so we can't buy it"
Q Is the junior right that being unlisted rules it out?
+ No. Being unlisted is what the rule asks for
- No. Listed or not makes no difference :: It does. A listed company is ruled out.
- Yes. It has to be listed abroad :: A listing abroad would rule it out.
- Yes. It has to be listed in India :: A listing in India would rule it out.
W The overseas window is for offshore companies whose shares aren't listed in India or abroad.
%=AIF/PHD/307
@2|2|T|Still inside the window
F SEBI's approval = USD 20 million overseas limit ; Used = USD 8 million ; Time since approval = Three months
Q Can the fund still use the other USD 12 million?
+ Yes. It has four months in all
- Yes. It has twelve months in all :: The window is four months.
- No. It had two months in all :: The window is four months.
- No. The limit has to be used in one go :: It can be used in parts, within the four months.
W The limit has to be used within four months of SEBI's approval.
%=AIF/PHD/309
@2|1|T|Reported on Wednesday
F Overseas investment made = Monday 1 June 2026 ; Use of the limit reported = Wednesday 10 June ; Holidays = Only weekends
Q Was the report late?
+ Yes. It was due by 8 June
- Yes. It was due by 4 June :: Three working days are for a sale. This has five.
- No. It was due by 15 June :: That is ten working days. It has five.
- No. It was due by 1 July :: It has five working days, not a month.
W Use of the limit is reported within five working days.
%=AIF/PHD/310
@2|1|T|Five days for a sale?
F Overseas stake sold = Monday 1 June 2026 ; Sale details sent to SEBI = Monday 8 June ; Holidays = Only weekends
Q Were the sale details late?
+ Yes. They were due by 4 June
- Yes. They were due by 2 June :: The fund has three working days, not one.
- No. They were due by 8 June :: Five working days are for an investment. A sale has three.
- No. They were due by 1 July :: The fund has three working days.
W A sale is reported within three working days, an investment within five.
%=AIF/PHD/311
@3|1|T|Sold at a loss
F Invested abroad = USD 10 million ; Sold for = USD 6 million ; Fund wants = To invest abroad again
Q Up to what amount do the sale proceeds return to the overseas limit?
+ USD 6 million, for all AIFs
- USD 6 million, only for this fund :: Any AIF can use it.
- USD 10 million, for all AIFs :: Only the proceeds received return, and those are USD 6 million.
- USD 4 million, for all AIFs :: That is the loss.
W What returns is the sale money received, up to the amount first invested. Any AIF can use it.
%=AIF/PHD/312
@2|2|T|A small stake in Singapore
F Fund = Category II AIF, with an overseas limit ; Overseas target = Unlisted start-up in Singapore ; Offer = 6 per cent of the shares, no joint venture
Q Does the bar on ventures and subsidiaries stop this deal?
+ No. It would be neither
- No. The bar is only for Category III :: It is for all AIFs.
- Yes. Any stake abroad is a joint venture :: A small stake with no joint venture isn't one.
- Yes. An AIF can't own shares abroad :: It can, within the overseas limit.
W The bar is on joint ventures and wholly owned subsidiaries, not on every stake.
%=AIF/PHD/315
@2|2|T|Back in line on day 25
F Fund = Category III AIF on the NAV basis ; One share = Went over 10 per cent of NAV, only because its price rose ; Fund = Brought it back within the limit on day 25
Q Did the fund take too long?
+ No. It had 30 days
- No. A price rise is never a breach :: It is a passive breach, and has to be put right.
- Yes. It had one working day :: That is for leverage.
- Yes. It had 15 days :: It had 30.
W A breach caused only by market prices is rectified within 30 days.
%=AIF/PHD/321
@3|0|T|Bought this time
F Fund's position = Has bought put options on a bank's shares ; Risk sheet says = Short exposure ; Trader = "But we bought them, so it's long"
Q Is the risk sheet right?
+ Yes. A bought put is short exposure
- Yes. All options are short exposure :: A sold put is long exposure.
- No. Anything bought is long exposure :: A put gains when the price falls.
- No. A bought put isn't exposure at all :: It counts, as short exposure.
W A bought put counts as short, and a sold put counts as long.
%=AIF/PHD/322
@3|2|T|Over by twenty
F NAV = ₹200 crore ; Of which, units of other AIFs = ₹40 crore ; Total exposure = ₹340 crore ; Fund = Category III
Q Is the exposure over the limit?
+ Yes. The most is ₹320 crore
- Yes. The most is ₹160 crore :: That is one time. The limit is two times.
- No. The most is ₹400 crore :: The AIF units have to come out first.
- No. The most is ₹360 crore :: The units come out before doubling.
W Take off the ₹40 crore of AIF units, then double: 2 x ₹160 crore = ₹320 crore.
%=AIF/PHD/326
@2|2|T|Fixed on Tuesday
F Fund = Category III AIF ; Leverage went over 2 times = Friday ; Back within the limit = Tuesday ; Holidays = Only weekends
Q Did it take too long?
+ Yes. It had until the end of Monday
- Yes. It had until the end of Friday :: It had until the end of the next working day.
- No. It had until the end of Wednesday :: It had one working day.
- No. It had 30 days :: That is for a passive breach of the concentration limit.
W The excess is squared off by the end of the next working day.
%=AIF/PHD/327
@2|2|T|A smaller withdrawal
F Scheme = Open-ended, Category III ; Investor holds = ₹1.6 crore, not accredited ; Wants to redeem = ₹50 lakh
Q Does the minimum investment stop this withdrawal?
+ No. ₹1.1 crore would be left
- No. The minimum counts only at entry :: It also has to be kept after a partial redemption.
- Yes. ₹1.5 crore has to be left :: ₹1 crore has to be left.
- Yes. Partial withdrawals aren't allowed :: They are, if the minimum stays in.
W After a partial redemption the investor must still hold at least ₹1 crore.
%=AIF/PHD/328
@2|1|T|Open for business again
F Scheme = Open-ended, Category III ; Redemptions = Suspended in May, open again since Monday ; New investor = Wants to buy units on Wednesday
Q Does the old suspension still bar new money?
+ No. The bar ends with the suspension
- No. New money is never barred :: It is, while redemptions are suspended.
- Yes, for 30 days after it ends :: There is no such wait.
- Yes, until the next financial year :: The bar is only during the suspension.
W New subscriptions are barred only while redemptions are suspended.
%=AIF/PHD/329
@2|2|T|Four months below the line
F Scheme = Open-ended, Category III ; Fell below ₹20 crore = 10 June 2026 ; Size on 12 October 2026 = ₹18 crore
Q What has to happen now?
+ The scheme is wound up
- The scheme gets three months more :: It had three months, and they are over.
- The sponsor pays a fine and goes on :: The rule asks for redemption of all units and winding up.
- Nothing, as ₹18 crore is close enough :: It has to be back at ₹20 crore.
W If the size isn't restored within three months, all units are redeemed and the scheme is wound up.
%=AIF/PHD/332
@2|1|T|Large enough for special situations
F Fund = Special situation fund ; First scheme's corpus = ₹120 crore ; Junior = "It needs ₹500 crore"
Q Is the scheme too small?
+ No. It needs at least ₹100 crore
- No. It needs at least ₹20 crore :: That is the usual floor. This kind needs ₹100 crore.
- Yes. It needs at least ₹150 crore :: The floor is ₹100 crore.
- Yes. It needs at least ₹200 crore :: The floor is ₹100 crore.
W A special situation fund's scheme needs a corpus of at least ₹100 crore.
%=AIF/PHD/335
@3|2|T|The next scheme
F Investor = Accredited when it joined scheme 1 ; Accreditation = Lapsed last year ; Now wants = To join scheme 2, for accredited investors only
Q Does its status in scheme 1 carry over to scheme 2?
+ No. It counts only for scheme 1
- No. It ended in scheme 1 as well :: There it lasts for the life of the scheme.
- Yes. Once accredited, always accredited :: The status is fixed scheme by scheme.
- Yes, if both schemes have the same manager :: It has to be accredited when it joins scheme 2.
W Status is fixed when the investor joins a scheme and lasts for that scheme's life, not for others.
%=AIF/PHD/336
@2|2|T|The same nine crore, a smaller house
F Net worth, all in = ₹9 crore ; Financial assets = ₹4 crore ; Own home, included above = ₹1 crore ; Yearly income = ₹60 lakh
Q Does this person miss the ₹7.5 crore net worth test?
+ No. It is ₹8 crore without the home
- No. It is ₹9 crore, home included :: The main home comes out first.
- Yes. Only the ₹4 crore in financial assets counts :: Other assets count too, except the main home.
- Yes. The income is below ₹1 crore :: The question is about the net worth test.
W The main home comes out first: ₹9 crore less ₹1 crore is ₹8 crore.
%=AIF/PHD/339
@2|1|T|Eleven months in
F Eligible to launch = 1 June 2026 ; First close planned = 30 April 2027 ; Junior = "We had six months, so we file again"
Q Is the plan in time?
+ Yes. It has 12 months
- Yes. It has 18 months :: It has 12.
- No. It had 6 months :: It has 12.
- No. It had 9 months :: It has 12.
W A first close has to come within 12 months of the date the fund may launch the scheme.
%=AIF/PHD/341
@3|1|T|Cold feet after the close
F Investor = Signed for ₹10 crore ; First close = Declared last month ; It says = "I can still cut it freely"
Q Does the free right to cut still apply?
+ No. It ended with the first close
- No. There never was such a right :: There was one until the first close.
- Yes. It lasts until the final close :: It lasts until the first close.
- Yes. It lasts for 90 days after :: It ends when the first close is declared.
W Until the first close, an investor may withdraw or reduce its commitment.
%=AIF/PHD/346
@3|2|T|Five weeks later
F First loan repaid = 20 June 2026 ; Fund = Category II AIF ; Next loan planned = 27 July 2026
Q Has enough time passed since the first loan?
+ Yes. More than 30 days have passed
- Yes. No gap is needed between loans :: Thirty days have to pass.
- No. The gap is 60 days :: It is 30.
- No. The gap is 90 days :: It is 30.
W Thirty days must pass between two borrowings, counted from the date of repayment.
%=AIF/PHD/347
@3|2|T|Shares, not a promise
F Fund = Category II AIF ; Company = Indian, runs toll roads ; Lender asks for = A pledge of the fund's shares, for the company's road loan
Q Can the fund give it?
+ Yes. A pledge isn't a guarantee
- Yes. Guarantees are allowed as well :: They aren't, for Category I and II funds.
- No. A pledge is a kind of guarantee :: The rules treat them separately.
- No. The fund can't help with any loan :: It can pledge shares of an infrastructure company.
W The fund may create a charge on its shares in an infrastructure company. It can't guarantee the loan.
%=AIF/PHD/348
@3|2|T|A pledge that fits
F Scheme's time left = Four years ; Lender's loan = Ten years ; Pledge offered = Three years, on the fund's shares in a power company
Q Can the pledge run that long?
+ Yes. It ends before the scheme does
- Yes. A pledge can run as long as the loan :: It can't outlive the scheme.
- No. It can be two years at most :: It can run for the scheme's remaining life.
- No. It can be one year at most :: It can run for the scheme's remaining life.
W The pledge can't last longer than the remaining tenure of the scheme.
%=AIF/PHD/350
@2|1|T|Signed on Thursday
F Scheme = New, Category II ; Custodian = Appointed on Thursday ; First investment = Friday ; Junior = "It had to be in place at the first close"
Q Was the custodian in place in time?
+ Yes. It was in place before the first deal
- Yes. It is needed only for listed shares :: It is needed before the first investment of any kind.
- No. It had to be there at the first close :: It has to be there before the first investment.
- No. It has to be there 30 days before a deal :: There is no such period.
W The custodian is appointed before the scheme's first investment.
%=AIF/PHD/353
@2|2|T|Bought in 2023
F Shares = Unlisted, on paper ; Company = Under no duty to go demat, not controlled by AIFs ; AIF bought them = March 2023
Q Does the 1 July 2025 rule force these into demat?
+ No. It covers later purchases
- No. AIFs can hold any shares on paper :: Not those bought on or after 1 July 2025.
- Yes. It covers all AIF holdings :: Older ones are exempt, with a few exceptions.
- Yes. It covers purchases since 2020 :: It covers those on or after 1 July 2025.
W Investments made on or after 1 July 2025 have to be in demat. Older ones are exempt, with a few exceptions that don't apply here.
%=AIF/PHD/357
@3|1|T|Two groups, not one
F Scheme = Wants to bid as a QIB in an IPO ; Largest investors = Two unrelated companies, with 30 and 22 per cent ; Others = Below 5 per cent each, all unrelated
Q Does the 50 per cent check apply before the bid?
+ No. No one group reaches it
- No. It applies only to foreign investors :: It applies whoever the investors are.
- Yes. The two add up to 52 per cent :: They are added only if they belong to one group.
- Yes. It applies above 25 per cent :: The line is 50 per cent.
W The check is for one investor, or investors of one group, with 50 per cent or more.
%=AIF/PHD/360
@3|2|T|Short of the vote
F Scheme = Has unsold shares at the end of its liquidation period ; Bids arranged = For 15 per cent of their value ; Investors in favour = 68 per cent by value
Q Can it enter a dissolution period?
+ No. It needs 75 per cent by value
- No. Bids for 25 per cent are a must :: With enough consent it can go on without them.
- Yes. More than half have agreed :: It needs 75 per cent by value.
- Yes. The bids alone are enough :: They are below 25 per cent.
W When bids fall short of 25 per cent, 75 per cent of investors by value must agree.
%=AIF/PHD/361
@3|1|T|Four years on
F Scheme's life ended = 30 June 2026 ; Kept back = ₹2 crore, for closing expenses ; Manager plans to keep it until = June 2030
Q Is that too long?
+ Yes. The most is three years
- Yes. The most is one year :: It is three years.
- No. The most is five years :: It is three years.
- No. It can be kept until it is all spent :: There is a limit of three years.
W Money kept for closing expenses can be held for up to three years from the end of the fund's life.
%=AIF/PHD/364
@2|1|T|Five months later
F SEBI approved a new sponsor = 1 February 2026 ; Change made = 1 July 2026 ; Junior = "The approval lasted only three months"
Q Had the approval lapsed?
+ No. It is valid for six months
- No. It is valid for one year :: It is six months.
- Yes. It is valid for three months :: It is six months.
- Yes. It is valid for 15 days :: 15 days is the time to pay the fee after the change.
W SEBI's approval lasts six months from its letter.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "AIF", "AIF/PHD", 301)
