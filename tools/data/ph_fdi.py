"""FDI cases for product heads, December 2026. Format: cards2.py."""
import os, runpy
TEXT = """
%=FDI/DEF/002
@2|1|N|Nine point nine per cent today
F Buyer = Foreign manufacturer ; Target = Listed Indian company ; Holding = 9.9 per cent of today's shares, 10.4 per cent fully diluted
Q What is the holding?
+ FDI, as the diluted figure counts
- Portfolio, as it is under 10 per cent today :: Today's shares aren't the base.
- Portfolio, as the company is listed :: Listed or not, 10 per cent or more is FDI.
- FDI, as any stake in a company is FDI :: Right outcome, wrong reason. In a listed company the size matters.
W The 10 per cent test uses the fully diluted capital.
@2|0|T|The same three per cent, twice
F Buyer = Foreign company ; Company A = Unlisted, 3 per cent ; Company B = Listed, 3 per cent
Q Which holding is FDI?
+ Only A
- Only B :: In a listed company FDI starts at 10 per cent.
- Both :: B is listed and the stake is small.
- Neither :: Any size counts in an unlisted company.
W Unlisted: any equity stake is FDI. Listed: only 10 per cent or more.
%=FDI/DEF/003
@3|2|T|Down to eight, then up to nine
F Investor = Foreign company ; Once held = 14 per cent of a listed company, as FDI ; Holds now = 8 per cent
Q It wants to hold the 8 per cent as portfolio investment. Is it that already?
+ No. It stays FDI after the fall
- Yes. It is below 10 per cent again :: Falling below the line doesn't change what it was.
- Yes, after a year below 10 per cent :: No waiting time changes it.
- No. It has to go to zero in 60 days :: Nothing forces a sale.
W FDI that drops below 10 per cent is still treated as FDI.
%fimd para 4.3.2 :: Twenty five percent of the total consideration amount (including share premium, if any), has to be received upfront and the balance consideration towards fully-paid equity shares should be received within a period of twelve months
@3|2|T|Partly paid shares, month fifteen
F Instrument = Partly paid shares, unlisted company ; Paid at issue = 25 per cent ; Rest paid = After 15 months ; Monitoring agency = None
Q Was the balance late?
+ Yes. It had 12 months
- No. It had 18 months :: 18 months is for share warrants.
- Yes. It had 6 months :: 12 is the period.
- No. The company sets the time :: Only if a monitoring agency has been appointed.
W Partly paid shares are paid up within 12 months, unless there is a monitoring agency.
@3|0|T|Warrants, month fifteen
F Instrument = Share warrants ; Paid at issue = 25 per cent ; Rest paid = After 15 months
Q Was the balance in time?
+ Yes. It had 18 months
- No. It had 12 months :: 12 months is for partly paid shares.
- No. It had 60 days :: 60 days is for issuing shares after money comes in.
- Yes. Warrants have no time limit :: They have 18 months.
W The balance on share warrants is due within eighteen months.
@3|2|N|A quarter of what?
F Partly paid shares = Face value ₹10, premium ₹90 ; Paid at issue = ₹30 a share ; Company = "That's more than the face value"
Q Is too little paid?
+ No. ₹25 would have been enough
- No. ₹2.50 would have been enough :: The premium counts too.
- No. The face value is paid in full :: The quarter is of the total price.
- Yes. At least ₹50 is needed :: A quarter is enough.
W A quarter of the total price, premium included: 25 per cent of ₹100.
%fimd para 4.3.4 :: In case of an unlisted Indian company too, the balance consideration amount can be received after 12 months
@3|1|C|Paying for shares over two years
F Company = Unlisted ; Monitoring agency = Appointed, an authorised dealer bank ; Plan = Partly paid shares, balance after 24 months
Q Can the balance come after 24 months?
+ Yes. The monitoring agency makes it possible
- Yes. Unlisted companies have no limit :: Without the agency it is 12 months.
- No. 12 months is the limit for all :: There is a way past it.
- No. Only listed companies can do this :: Unlisted ones can too, with an agency.
W The balance can come after 12 months if a monitoring agency has been appointed, listed or not.
%=FDI/INS/004
@3|1|T|Must convert, but only half of it
F Issuer = Unlisted Indian company ; Instrument = Debentures, half must convert into shares, half is repaid ; Buyer = Foreign company
Q Is it an equity instrument?
+ No. It has to convert in full
- Yes. Half of it must convert :: Partly convertible debentures are debt.
- Yes, for the half that converts :: It isn't split.
- No. Debentures are never equity :: Fully and compulsorily convertible ones are.
W Only debentures that are fully and compulsorily convertible, and fully paid, are equity instruments.
%=FDI/INS/118
@3|1|T|A preference share that must convert
F Instrument = Preference shares, fully paid ; Terms = All convert into equity shares in year seven ; Price formula = Fixed at issue
Q How are they treated?
+ As equity instruments
- As debt until year seven :: They must convert, so they are equity from the start.
- As debt, as they pay a fixed dividend :: The dividend isn't the test.
- As neither, until converted :: They have to be one or the other.
W Fully, compulsorily and mandatorily convertible preference shares are equity instruments.
%=FDI/INS/121
@3|2|C|A price to be set in year five
F Instrument = Compulsorily convertible debentures ; Fair value now = ₹300 a share ; Conversion price = "Market price in year five, but at least ₹300"
Q Is anything wrong with this clause?
+ No. A formula with that floor is enough
- Yes. An exact price is needed now :: A formula fixed at issue is enough.
- Yes. The floor should be the price in year five :: The floor is today's fair value.
- Yes. The price can only be set in year five :: It has to be set, or its formula, at issue.
W A price or formula is fixed at issue, and it can't end below the fair value on that day.
%=FDI/INS/122
@3|2|T|Fair value has gone up
F Instrument = Compulsorily convertible debentures ; Fair value at issue = ₹200 a share ; Fair value today = ₹500 ; Formula fixed at issue = ₹220
Q Can they convert at ₹220?
+ Yes. ₹200 is the floor
- No. ₹500 is the floor :: Today's value isn't the test.
- No. ₹350, the average, is the floor :: The two aren't averaged.
- Yes. There is no floor on conversion :: There is: fair value at issue.
W Conversion can't be below the fair value worked out when the instrument was issued. Today's value doesn't matter.
%=FDI/INS/120
@3|2|C|Out after 38 months
F Exit option used = Month 38 ; Sector rule = A lock-in of three years ; Price = Fair value on that day
Q Is it too early to exit?
+ No. The sector's three years are over
- No. One year is over :: The longer lock-in applies.
- No. The price isn't an assured one :: Price is a separate test. The lock-in still has to be over.
- Yes. An exit option is never allowed :: It is, without an assured price.
W The lock-in is one year or the sector's own, whichever is longer.
%=FDI/PRI/020
@2|1|T|An exit at the day's price
F Clause = Founders must buy the shares back in year three ; Price = Fair value at that time ; Investor = Foreign, unlisted company
Q Is the clause allowed?
+ Yes. No exit price is assured
- No. A foreign investor can't have an exit right :: It can, after the lock-in.
- No. The price must be fixed at the start :: That is what isn't allowed.
- Yes, as founders may promise any price :: They can't promise a fixed gain.
W An option to exit is fine if the price is the one ruling at the time of exit.
%fimd para 5.2.4 :: Foreign investment in financial services other than those indicated under serial number “F” of table under Para (3)(b) of Schedule I of the NDI Rules would require prior Government approval.
@3|1|T|Not on the list, but it's finance
F Indian company 1 = Makes toys, not on the sector list ; Indian company 2 = Offers a new financial service, not on the list either ; Regulator of company 2 = None
Q Which can take 100 per cent without prior approval?
+ Only company 1
- Both, as neither is on the list :: Unlisted financial services are the exception.
- Only company 2 :: It is the other way round.
- Neither, as neither is on the list :: Being off the list normally means 100 per cent automatic.
W Off the list means 100 per cent automatic, except in financial services.
%fimd para 5.2.6.3 :: Foreign investment in investing companies registered as Non-Banking Financial Companies (NBFCs) with the RBI , will be under 100% automatic route.
@3|1|T|An investing company with a licence
F Indian company = Invests in other Indian companies ; RBI registration = NBFC, not a core investment company ; Foreign investor wants = 60 per cent
Q Which route applies?
+ The automatic route
- The Government route :: That is for investing companies without NBFC registration, and core investment companies.
- Automatic up to 49 per cent :: The limit here is 100.
- None. Investing companies are closed :: They are open.
W An investing company registered with RBI as an NBFC is on the 100 per cent automatic route.
@3|1|T|A core investment company
F Indian company = Invests in its own group's companies ; RBI registration = Core investment company ; Foreign investor wants = 30 per cent
Q Which route applies?
+ The Government route
- The automatic route, as it is registered :: Core investment companies need approval even so.
- The automatic route, as it is under 49 per cent :: The size doesn't change it.
- None. It is closed to foreigners :: It is open, with approval.
W Core investment companies need prior Government approval. Other registered NBFCs don't.
%=FDI/RTE/127
@3|2|T|An empty company with bigger plans
F Indian company = No business and no investments yet ; Plans = A business in a Government route sector ; Foreign money = Ready
Q Can it take the money now without approval?
+ No. The planned business needs approval
- Yes. An empty company has no sector yet :: The planned activity decides.
- Yes, if it gets approval within a year :: Approval comes first.
- No. Empty companies can't take FDI :: They can, if the plan is on the automatic route.
W For a company with no operations, the route follows the business it plans.
%fimd para 5.2.7, Note :: such investment shall only be used to comply with the minimum NOF criteria and shall not be used for any other purpose/activity.
@3|2|C|Capital for a licence not yet given
F Indian company = Has applied to be an NBFC ; Foreign money = Brought in to meet the minimum net owned funds ; Meanwhile = It uses a part to buy an office
Q What is the problem?
+ The money is only for the minimum funds test
- Foreign money can't come in before the licence :: It can, to meet this test.
- An NBFC can't own an office :: That isn't the point.
- Nothing, if the licence comes later :: The use is wrong either way.
W Money brought in to meet a regulator's minimum can't be used for anything else.
@3|2|T|The licence is refused
F Indian company = Took foreign money to meet the minimum net owned funds ; Regulator = Refused the licence ; New plan = None
Q What happens to the money?
+ It goes back abroad
- It stays as ordinary FDI :: Only if the company meets the rules for a company with no operations.
- It becomes a loan :: Shares don't turn into a loan.
- It goes to the regulator :: The regulator doesn't get it.
W Without the licence the money is repatriated, unless the company fits the rule for companies with no operations.
%=FDI/RTE/129
@3|2|N|Counting minimum capital
F Sector rule = Minimum capital of ₹50 crore ; New shares issued = Face value ₹5 crore, premium ₹50 crore ; Bought from a founder = ₹20 crore
Q Is it short of the minimum?
+ No. ₹55 crore counts
- No. ₹75 crore counts :: What a founder received doesn't count.
- Yes. Only ₹5 crore counts :: The premium counts too.
- No. ₹70 crore counts, without face value :: Face value counts, and the founder's sale doesn't.
W What the company received on issue counts, premium included. Money paid to a seller doesn't.
%=FDI/RTE/128
@2|1|T|The investor who names no one
F Foreign investor = Has no view on the auditor ; Indian company picks = A firm with an international network ; Joint audit = Not planned
Q Is a joint audit needed?
+ No. The investor didn't ask for that firm
- Yes. The firm has an international network :: That matters only if the investor specifies it.
- Yes. Every company with FDI needs two auditors :: There is no such rule.
- No. Joint audits are never needed :: They are when the investor names such a firm.
W The joint audit rule starts when the foreign investor specifies a firm with an international network.
%=FDI/CAP/009
@3|1|C|Who answers for the breach?
F Sector cap = 49 per cent ; Total now = 51 per cent ; Last buyer = A foreign fund that took it from 47 to 51 ; Its custodian = Settled the trade
Q Who is answerable for the sectoral cap?
+ The Indian company
- The last buyer :: The direction puts the duty on the investee.
- The custodian :: It has its own duties, but not this one.
- The oldest foreign holder :: Order of entry doesn't matter.
W The company receiving the foreign investment must comply with the cap.
%=FDI/DEF/104
@3|2|N|Three layers, one cap
F Cap = 74 per cent ; Direct foreign holding = 45 per cent ; Indirect foreign holding = 26 per cent ; New foreign investor wants = 2 per cent
Q Would the 2 per cent break the cap?
+ No. The total would be 73
- No. Direct holding would be only 47 :: Indirect holding is added.
- No. Indirect holding isn't counted :: The cap is a composite one.
- Yes. The cap is already crossed :: 71 per cent is still inside it.
W 45 + 26 + 2 = 73, inside 74. Up to 3 per cent would fit.
%fimd para 2.27.1 :: FCCBs and DRs having underlying of instruments being in the nature of debt shall not be included in the sectoral cap.
@3|2|N|What counts towards the cap?
F Cap = 49 per cent ; Foreign equity = 44 per cent ; Depository receipts on debt = Worth 7 per cent more
Q Has the company crossed the cap?
+ No. Only 44 per cent counts
- Yes. The total is 51 per cent :: Receipts on debt are left out.
- No. Depository receipts never count :: Those on shares do.
- Yes, from the day the receipts were issued :: They don't count while they rest on debt.
W Depository receipts on debt instruments aren't counted in the sectoral cap.
%fimd para 2.27.2 :: Any equity held by a person resident outside India resulting from conversion of any debt instrument under any arrangement shall be reckoned under the sectoral cap.
@3|2|T|When the lender becomes a shareholder
F Cap = 49 per cent ; Foreign equity = 44 per cent ; Foreign lender = Turns its loan into 7 per cent of the shares
Q Has the company crossed the cap?
+ Yes. Shares from a loan count
- No. It began as a debt :: Once it is equity it counts.
- No. A lender isn't an investor :: The holder is a foreign shareholder now.
- Yes. The loan counted all along :: It counts from conversion.
W Equity that comes from converting debt is counted in the cap.
%=FDI/LBC/007
@3|1|T|A small stake from a border country
F Investor = Company in the Netherlands ; A citizen of a land-border country owns = 25 per cent of it ; Others own = 75 per cent ; Target = Open sector, automatic route
Q Which route applies?
+ The Government route
- Automatic, as the investor is Dutch :: Its beneficial owner matters too.
- Automatic, as 25 per cent isn't control :: Ownership above the threshold is enough.
- None, as such money is barred :: It can come with approval.
W A beneficial owner from a land-border country brings the Government route, even through a third country.
%fimd para 3.2.1 :: where such investment does not require government approval under the provisions of para 3.2, shall be subject to reporting requirements specified by the Reserve Bank.
@3|1|T|A very small stake from a border country
F Investor = Company in the Netherlands ; A citizen of a land-border country owns = 4 per cent of it, no control, no other rights ; Target = Open sector, automatic route
Q What does this 4 per cent bring?
+ Reporting, but no approval
- Government approval :: That starts above the beneficial ownership threshold.
- Nothing at all :: Even a small holding has to be reported.
- A bar on the investment :: It isn't barred.
W Ownership below the threshold, without control, doesn't need approval. It does have to be reported.
@3|2|C|Several small stakes
F Investor = Company in Singapore ; Owners from a land-border country = Four citizens, 4 per cent each ; Desk = "Each one is far below 10 per cent"
Q What did the desk miss?
+ Their stakes are added together
- The line is 25 per cent for each :: The point is the total, not each stake.
- Singapore is itself on the list :: It has no land border with India.
- Nothing. Each one is below the line :: The rule counts holdings cumulatively.
W Holdings of citizens and entities of land-border countries are counted cumulatively, acting together or not.
%=FDI/LBC/008
@3|1|T|A new owner from elsewhere
F Indian company = Owned by a Dutch company since 2019, automatic route sector ; Now = The Dutch company is sold to a listed company in Canada ; Canadian owners = None from a land-border country
Q Does the sale abroad need approval in India?
+ No. The new owner isn't covered
- Yes. Any change of owner needs approval :: Only a change that brings in the restricted countries.
- Yes. Canada has to be approved first :: There is no such step.
- No. Sales abroad never matter in India :: They do when the new owner is covered.
W Approval for a change of beneficial owner is needed when the new one falls under the land-border rule.
%=FDI/PRO/115
@3|1|T|Two neighbours, two rules
F Investor 1 = Company in Pakistan ; Investor 2 = Company in Nepal ; Target of both = A space company in India ; Both offer = To seek Government approval
Q Who can be considered?
+ Only investor 2
- Both, with approval :: Pakistan stays barred from space.
- Neither, as both share a border :: Sharing a border means approval, not a bar.
- Only investor 1 :: It is the other way round.
W Land-border investors need approval. Pakistani investors are also shut out of defence, space and atomic energy.
%=FDI/PRO/109
@3|1|T|Land today, land tomorrow
F Company 1 = Builds housing townships ; Company 2 = Buys plots to resell at a profit ; Foreign investor = Wants both
Q Which can it invest in?
+ Only company 1
- Both, as both deal in property :: Dealing in land for profit is closed.
- Only company 2 :: It is the other way round.
- Neither, as real estate is closed :: Building townships isn't "real estate business".
W Trading in land for profit is closed. Developing townships isn't.
%fimd para 2.26, Explanation (ii) :: Earning of rent income on lease of the property, not amounting to transfer, shall not amount to real estate business.
@3|1|C|Living off the rent
F Indian company = Owns an office tower and rents it out ; Leases = Ordinary, for three years ; Sells = Nothing
Q Is it closed as "real estate business"?
+ No. Earning rent isn't that
- Yes. It makes money from property :: Dealing in property is what is closed.
- Yes, unless it built the tower itself :: Who built it doesn't matter here.
- No. All property business is open :: Trading in land isn't.
W Rent from a lease that isn't a transfer isn't real estate business.
%=FDI/PRO/112
@3|1|T|A brand for a toy shop
F Company 1 = Runs a casino ; Company 2 = Runs toy shops ; Foreign group = Won't invest, but will license its brand to both
Q Which licence is barred by the FDI rules?
+ Only the casino's
- Both, as no money comes in :: Licensing is normally fine.
- Neither, as neither is an investment :: For betting and lotteries even licences are barred.
- Only the toy shops' :: It is the other way round.
W For lotteries, gambling and betting, foreign brand, franchise and management deals are barred too.
%=FDI/PAY/011
@3|2|N|Which day is too late?
F Money received = 1 April 2026 ; Shares not issued by = 31 May 2026 ; Today = 10 June 2026
Q By when must the money be back?
+ 15 June 2026
- 31 May 2026 :: That is the end of the 60 days for issuing shares.
- 30 June 2026 :: 30 days isn't the period.
- 30 July 2026 :: 60 more days isn't the period.
W 60 days from 1 April end on 31 May. The refund is due within 15 days after that.
%=FDI/REP/012
@3|2|N|Thirty days from what?
F Money received = 2 June ; Shares issued = 20 July ; Form FC-GPR filed = 12 August
Q Was the form in time?
+ Yes. It was within 30 days of issue
- No. It was over 30 days from the money :: The clock starts with the issue.
- No. It had 15 days from the issue :: It has 30.
- Yes. It has 60 days from the issue :: Right outcome, wrong reason. 60 days is for FC-TRS.
W FC-GPR is due within 30 days of the issue: by 19 August.
%=FDI/REP/013
@3|1|T|Who files this time?
F Seller = An NRI, shares held on a non-repatriation basis ; Buyer = A foreign company, repatriable ; Sale = Off the exchange
Q Who files Form FC-TRS?
+ The NRI
- The foreign company :: The side without repatriation reports.
- The Indian company whose shares are sold :: It isn't a party to the sale.
- No one, as neither is a resident :: This sale is reported.
W The duty falls on the resident, or on the holder without repatriation.
%=FDI/REP/014
@3|2|N|Money first, shares later
F Money received = 5 March ; Shares transferred = 20 April ; Form FC-TRS filed = 28 April
Q Was the form late?
+ No. It was due by 4 May
- No. It was due by 19 June :: The earlier event starts the clock.
- Yes. It was due by 4 April :: It has 60 days, not 30.
- No. It was due by 20 May :: 30 days from the transfer isn't the rule.
W 60 days run from whichever comes first, here the money on 5 March.
%=FDI/REP/016
@2|1|N|The yearly return
F Company = Received FDI in 2019, none since ; Foreign holding = Still there ; Return filed = 31 July
Q Was the yearly return in time?
+ No. It was due by 15 July
- Yes. It is due by 31 July :: 15 July is the date.
- It wasn't needed, as no new money came :: Earlier FDI counts too.
- Yes. It is due by 30 September :: 15 July is the date.
W The FLA return is due by 15 July every year.
%=FDI/PRI/018
@3|2|T|Same price, the other direction
F Fair value = ₹500 a share, unlisted ; Deal 1 = Company issues shares to a foreign investor at ₹650 ; Deal 2 = Foreign investor sells to a resident at ₹650
Q Which price is allowed?
+ Only deal 1
- Only deal 2 :: It is the other way round.
- Both :: On a sale to a resident, fair value is the most.
- Neither :: When shares go to a foreigner, more is fine.
W Fair value is a floor when shares go out to foreigners and a ceiling when they come back to residents.
%fimd para 8.2 :: The price of equity instruments of an Indian company transferred by a person resident in India to a person resident outside India should not be less than:
@3|2|T|A founder in a hurry
F Seller = Founder living in India ; Buyer = Foreign fund, repatriable ; Fair value = ₹500 a share, unlisted ; Agreed price = ₹450
Q Is the price too low?
+ Yes. It has to be ₹500 or more
- No. The founder may sell cheaply :: Not to a foreign buyer on a repatriable basis.
- No. It is within 10 per cent :: There is no such margin.
- Yes. It has to be ₹500 or less :: That is for a sale by a foreigner to a resident.
W A resident can't sell to a foreign holder below fair value.
%=FDI/PRC/152
@3|1|T|The same discount, two buyers
F Seller = Resident founder ; Fair value = ₹500 ; Price = ₹400 ; Buyers = An NRI without repatriation, and an NRI with repatriation
Q Who can buy at ₹400?
+ Only the one without repatriation
- Both, as both are NRIs :: The basis of holding decides.
- Neither, as it is below fair value :: Pricing rules skip non-repatriation holdings.
- Only the one with repatriation :: It is the other way round.
W Pricing guidelines don't apply to investment on a non-repatriation basis.
%=FDI/PRI/021
@3|1|T|A listed company's price
F Company 1 = Unlisted, valuation certificate 100 days old ; Company 2 = Listed, price worked out under SEBI rules ; Investment = Today, in both
Q Where is the 90-day rule a problem?
+ Only for company 1
- For both :: It doesn't apply where SEBI rules set the price.
- Only for company 2 :: It is the other way round.
- For neither, as it allows 180 days :: It allows 90.
W A certificate can't be more than 90 days old. Prices set under SEBI rules don't use one.
%=FDI/DEF/022
@3|1|N|A quarter, and a little more
F Price = ₹80 crore ; Paid now = ₹58 crore ; Rest = After 12 months ; Deal = Resident seller, foreign buyer
Q Is the plan allowed?
+ No. Only ₹20 crore can wait
- Yes. It is within 18 months :: The time is fine, but the amount isn't.
- Yes. More than half is paid now :: At least 75 per cent has to be.
- No. The rest has to come in 6 months :: Up to 18 months is allowed.
W Up to 25 per cent can wait: ₹20 crore. Here ₹22 crore does.
%fimd para 7.9.1 :: can be indemnified by the seller for a period not exceeding eighteen months from the date of the payment of the full consideration
@3|1|T|A promise to pay back
F Full price paid = 1 January 2026 ; Seller promises = To cover claims up to 25 per cent ; Promise runs until = 30 June 2028
Q Is the promise allowed as it stands?
+ No. It can run until mid 2027
- Yes. The full price has been paid :: The promise still has a time limit.
- Yes. 25 per cent is within the limit :: The size is fine, the time isn't.
- No. Sellers can't give such promises :: They can, within limits.
W An indemnity of up to 25 per cent can run for eighteen months from full payment.
%=FDI/DWN/167
@3|2|C|Half and half, with a casting vote
F Foreign holding = 50 per cent ; Resident holding = 50 per cent ; Agreement = The foreign side names most of the directors
Q Is the company foreign owned or controlled?
+ Controlled, but not owned
- Owned, but not controlled :: It takes more than 50 per cent to own.
- Both :: Exactly half isn't ownership.
- Neither, as it is half and half :: The right to name most directors is control.
W Ownership needs more than 50 per cent. Control can come from an agreement alone.
%=FDI/DWN/023
@3|1|T|An Indian parent with some foreign holders
F Company A = Indian, 40 per cent foreign held ; Control of A = With resident Indians ; A buys = 30 per cent of Company B
Q How does A's stake in B count?
+ As domestic
- As indirect foreign, for 12 per cent :: It isn't worked out in shares of the stake.
- As indirect foreign, for 30 per cent :: That is if A were foreign owned or controlled.
- As FDI, reported in FC-GPR :: The buyer is an Indian company.
W A's investment counts as foreign only if A is foreign owned or controlled.
@3|1|N|Sixty per cent of thirty
F Company A = Indian, 60 per cent foreign held ; A buys = 30 per cent of Company B ; Desk = "So B has 18 per cent indirect foreign holding"
Q Is the desk right?
+ No. It is the whole 30 per cent
- Yes. It is 60 per cent of 30 :: The rule doesn't multiply the holdings.
- No. It is zero, as A is Indian :: A is foreign owned.
- No. It is 60 per cent :: That is the foreign holding in A.
W When a foreign owned Indian company invests, its full stake is indirect foreign investment.
%fimd para 9.5.5 :: The indirect foreign investment received by a wholly owned subsidiary of an Indian company will be limited to the total foreign investment received by the company making the downstream investment
@3|1|T|A subsidiary owned in full
F Company A = Indian, 60 per cent foreign held ; A owns = 100 per cent of Company B
Q How much indirect foreign investment does B have?
+ 60 per cent
- 100 per cent :: A wholly owned subsidiary is the exception.
- 40 per cent :: That is the resident part.
- Zero :: A is foreign owned.
W For a wholly owned subsidiary it is limited to the foreign investment in the parent.
%=FDI/DWN/024
@3|2|T|Debentures sold abroad
F Company A = Indian, owned from abroad ; Plan = Buy into another Indian company ; Funding = Non-convertible debentures bought by foreign investors
Q Does the bar on money borrowed in India stop this?
+ No. That money wasn't borrowed here
- Yes. Any debenture is borrowed money :: Those bought from abroad aren't counted as domestic borrowing.
- Yes. Only equity money can be used :: Such debt money and own profits can be too.
- No. Local bank loans are fine as well :: They aren't.
W Non-convertible debentures subscribed from outside India aren't treated as funds borrowed in the domestic market.
%fimd para 9.6.1 :: Pricing and reporting guidelines will not apply.
@3|2|T|From one foreign owned company to another
F Seller = Indian company, foreign owned ; Buyer = Another Indian company, foreign owned ; Price = Below fair value ; Shares = Of a third Indian company
Q Do FEMA's pricing rules stop the deal?
+ No. They don't apply between these two
- Yes. The seller is foreign owned :: The rules leave out this pair.
- Yes. The price is below fair value :: That matters when a resident is the buyer or seller.
- No. Indian companies are never covered :: A sale to a resident would be.
W Between two foreign owned or controlled Indian companies, pricing and reporting guidelines don't apply.
%fimd para 9.6.1 :: a person resident outside India, subject to reporting requirements in Form FCTRS. However, pricing guidelines will not apply for such a transfer.
@3|2|T|From a foreign owned company to its parent abroad
F Seller = Indian company, foreign owned ; Buyer = Its parent in Japan ; Shares = Of another Indian company
Q What applies to the sale?
+ Reporting, but not pricing
- Pricing, but not reporting :: It is the other way round.
- Both :: Pricing guidelines are left out here.
- Neither :: Form FC-TRS is needed.
W A sale to a person outside India is reported in FC-TRS, but the pricing guidelines don't apply.
%=FDI/DWN/169
@3|1|N|Which day starts the 30?
F Company A bought 30 per cent of B = 2021, while Indian owned ; A became foreign owned = 10 May 2026 ; Form DI filed = 5 June 2026
Q Was it in time?
+ Yes. It had 30 days from 10 May
- No. It was due in 2021 :: A was Indian owned then.
- No. It had 15 days from 10 May :: It has 30.
- Yes. No form was needed at all :: Right that it isn't late, but the form is needed.
W The old holding becomes downstream investment on the day A turns foreign owned. Form DI follows in 30 days.
%fimd para 9.1.15, Explanation 2 :: The investments made by NRIs/OCIs on non-repatriation basis is treated as deemed domestic investment.
@3|1|T|An NRI's holding company
F Company A = Indian, wholly owned by an NRI ; NRI's basis = Non-repatriation ; A buys = 51 per cent of Company B
Q Is this indirect foreign investment in B?
+ No. It is treated as domestic
- Yes. The NRI lives outside India :: Non-repatriation money counts as domestic.
- Yes. A holds more than half of B :: The stake in B isn't the test.
- No. NRIs are never foreign investors :: With repatriation they are.
W Investment by NRIs on a non-repatriation basis is deemed domestic, and so is what their company buys.
%=FDI/DWN/172
@3|2|C|This year's profit
F Foreign owned Indian company = Wants to buy into another company ; Money = Profit before tax for the current quarter ; Desk = "It's our own money"
Q Can this money be used?
+ No. It has to be after-tax reserves
- Yes. Any own money is fine :: The rule defines internal accruals narrowly.
- No. Only money from abroad is fine :: Internal accruals are allowed too.
- Yes, if the board approves :: Approval doesn't change what counts.
W Internal accruals are profits moved to reserves after tax.
%=FDI/TRF/143
@3|2|N|Two gifts in one year
F Gift in May = Shares worth USD 30,000 to a brother abroad ; Gift planned in January = Shares worth USD 15,000 to a sister abroad ; Same financial year = Yes
Q Is the second gift over the limit?
+ No. The two add up to USD 45,000
- No. The limit is for each person :: It covers all gifts to people abroad.
- No. Each gift is under USD 50,000 :: The year's total counts.
- Yes. Only one gift a year is allowed :: The number isn't limited, the value is.
W All securities gifted to people abroad in a financial year count towards USD 50,000.
%fimd para 7.7.1 :: The gift does not exceed 5 percent of the paid up capital of the Indian company
@3|2|N|Small in money, large in shares
F Gift = 8 per cent of a small private company ; Value = USD 20,000 ; From = Mother in India ; To = Son abroad
Q What stops RBI's approval route?
+ The gift is over 5 per cent
- The gift is over USD 10,000 :: The money limit is USD 50,000.
- A son isn't a relative :: He is.
- Nothing. USD 20,000 is small :: The value passes, but the size of the stake doesn't.
W A gift can't exceed 5 per cent of the company's paid up capital, however small its value.
%=FDI/TRF/142
@3|1|T|Selling is easier than giving
F Holder = Resident in India ; Option 1 = Sell shares to a nephew abroad at fair value ; Option 2 = Give them to the nephew ; Sector = Automatic route
Q Which one needs RBI's prior approval?
+ Only the gift
- Only the sale :: It is the other way round.
- Both :: A sale within the rules doesn't.
- Neither :: A gift from a resident does.
W A sale follows pricing and reporting. A gift from a resident to someone abroad needs RBI's prior approval.
%=FDI/TRF/144
@3|1|T|The gift goes the other way
F Giver = Aunt in London, holds Indian shares ; Receiver = Nephew in Pune ; Value = USD 90,000
Q Does it need RBI's prior approval?
+ No. A foreign holder can gift to a resident
- Yes. It is above USD 50,000 :: That limit is for gifts going abroad.
- Yes. Every gift of shares needs it :: This direction doesn't.
- No, but only if they are relatives :: That condition is for gifts going abroad.
W A person outside India can sell or gift shares to a resident.
%=FDI/PLE/146
@3|1|T|Whose loan is it?
F Foreign shareholder = Pledges Indian shares to a bank in India ; Loan 1 = To the Indian company itself ; Loan 2 = To the shareholder's own firm in India
Q Which pledge fits this rule without RBI's approval?
+ Only the one for loan 1
- Both, as the bank is Indian :: The loan has to be to that Indian company.
- Only the one for loan 2 :: It is the other way round.
- Neither, as all pledges need approval :: The listed ones don't.
W The rule covers a pledge to an Indian bank for credit given to that Indian company.
%fimd para 7.11.1 :: the period of such pledge shall be co-terminus with the maturity of the underlying ECB;
@3|1|N|A pledge that outlives the loan
F Loan = Overseas borrowing by the Indian company, due 2029 ; Security = Promoter's shares ; Pledge runs until = 2031
Q What is wrong?
+ It has to end with the loan
- It should have ended a year before :: Both end together.
- Promoters can't pledge for such a loan :: They can, on conditions.
- Nothing. A longer pledge is safer :: The period has to match.
W The pledge period has to match the loan's maturity.
%=FDI/NOT/025
@3|1|C|Two halves of a note
F Start-up's convertible note = ₹30 lakh in all ; Foreign investor pays = ₹15 lakh now, ₹15 lakh in March
Q Does the investment break the rule on notes?
+ Yes. ₹25 lakh has to come in one go
- No. The total is above ₹25 lakh :: A single tranche has to reach it.
- No, if both come within a year :: No such period is given.
- Yes. The minimum is ₹50 lakh :: It is ₹25 lakh.
W ₹25 lakh or more is needed in a single tranche.
%=FDI/CON/138
@3|1|T|Who chooses the ending?
F Convertible note = In its sixth year ; Start-up wants = To repay it ; Foreign holder wants = Shares
Q Whose choice is it?
+ The holder's
- The start-up's :: The option is with the holder.
- RBI's :: RBI doesn't decide.
- Neither. It must convert after five years :: It has ten years.
W Shares or repayment within ten years, at the holder's option.
%fimd para 6.14.2 :: can issue convertible notes to a person resident outside India only with such approval.
@3|1|C|A note isn't a share yet
F Start-up's sector = Government route ; Instrument = Convertible note of ₹40 lakh ; Founder = "We need approval before the note"
Q Is the founder right?
+ Yes. Approval comes before the note
- No. A note is only a debt :: The rule covers the note itself.
- No. ₹40 lakh is below the limit :: There is no such let-off.
- Yes. Such start-ups can't issue notes :: They can, with approval.
W In a Government route sector the convertible note itself needs prior approval.
%=FDI/CON/139
@3|1|T|A loan, a note and a share
F Start-up issued to a foreign investor = A convertible note on 5 June ; Form prepared = FC-GPR
Q What should be filed?
+ Form CN, within 30 days
- Form FC-GPR, within 30 days :: That is for shares, later on.
- Form CN, within 60 days :: It is 30.
- Nothing, until it converts :: The note is reported on its own.
W The issue of a note is reported in Form CN within 30 days.
%=FDI/ESO/136
@3|1|T|Grant today, shares next year
F Options granted to staff abroad = 1 March 2026 ; Shares issued on exercise = 1 March 2027 ; Today = 10 March 2026
Q What is due first?
+ Form ESOP, by the end of March 2026
- Form FC-GPR, by the end of March 2026 :: No share has been issued yet.
- Form ESOP, by the end of March 2027 :: It follows the grant, not the exercise.
- Nothing until the shares are issued :: The grant is reported.
W Form ESOP is due within 30 days of issuing the options.
%fimd para 6.13.2 :: exercising an option which was issued when he/ she was a person resident in India shall hold the equity instruments so acquired on exercising the option on a non-repatriation basis.
@3|1|C|The employee who moved
F Options granted = While living in Bengaluru ; Moved to = Germany, last year ; Uses the options = Today
Q On what basis are the shares held?
+ Without repatriation
- With repatriation, as the person lives abroad now :: Residence at the time of the grant decides.
- With repatriation, if paid from abroad :: The source of the money doesn't decide.
- As FDI by the employer :: The employee is the holder.
W Options granted to a resident give shares on a non-repatriation basis, even if used after moving abroad.
%=FDI/RIG/130
@3|2|T|Rights price: listed or not
F Price to residents = ₹150 ; Price to foreign holders = ₹150 ; Fair value = ₹200, company unlisted
Q Is the price to foreign holders allowed?
+ Yes. It isn't below the residents' price
- No. It is below fair value :: For rights the comparison is with residents.
- No. Foreign holders must pay more :: They can't pay less. Equal is fine.
- Yes. Unlisted companies can set any price :: Not one below the residents'.
W In an unlisted company, the rights price for foreigners can't be below the one for residents.
%fimd para 6.12.1 :: The issue does not result in a breach of the sectoral cap applicable to the company;
@3|1|C|Rights that push it over
F Cap = 49 per cent ; Foreign holding = 48 per cent ; Rights issue = Residents don't take theirs up, foreigners do ; Foreign holding after = 52 per cent
Q Does the rights issue excuse the 52 per cent?
+ No. The cap applies to rights too
- Yes. Every holder was offered the same :: Fair treatment doesn't lift the cap.
- Yes. Rights keep the old holding's nature :: They do, but the cap still counts.
- No. Foreigners can't take up rights :: They can, within the cap.
W A rights or bonus issue can't take the company over its sectoral cap.
%fimd para 6.12.4 :: who has renounced it, may acquire equity instruments (other than share warrants) on repatriable basis
@3|1|T|Rights bought from an NRI
F Rights given up by = An NRI, holding without repatriation ; Taken by = A foreign fund, paying from abroad ; Fund wants = Repatriable shares
Q Can the fund hold them with repatriation?
+ Yes. Its own money is repatriable
- No. They follow the NRI's holding :: A renouncee paying from abroad gets its own basis.
- No. Rights can't be given to others :: They can be renounced.
- Yes. Any rights shares are repatriable :: Not when the money isn't.
W A person who takes up renounced rights can hold them with repatriation, if the money is repatriable and the usual conditions are met.
%=FDI/RCL/026
@3|2|C|The switch, before the papers
F FPI = At 9.5 per cent ; Tells custodian = "We may go to FDI" ; Approvals = Not sought ; Company's consent = Not sought
Q Does the custodian freeze purchases on this?
+ No. The intent has to come with the approvals
- Yes. Any mention of FDI is enough :: A clear intent and copies of approvals are needed.
- Yes. 9.5 per cent is too close :: Being near the limit isn't the trigger.
- No. The custodian never freezes anything :: It does once the papers are in.
W The freeze follows a clear statement of intent with the needed approvals and the company's concurrence.
%=FDI/RCL/027
@3|1|N|How long can the excess stay?
F FPI = Crossed 10 per cent on Monday's trade ; Settled = Tuesday ; Approvals = None taken ; Holidays = Only weekends
Q By when must the excess be sold?
+ The Tuesday after
- This Friday :: The five days run from settlement.
- A month from Tuesday :: The time is five trading days.
- It can stay, as FDI :: That needs approvals before the breach.
W Five trading days after settlement on Tuesday end the next Tuesday.
%=FDI/RCL/028
@3|1|T|How did it cross the line?
F FPI = Switching to FDI ; Crossed 10 per cent by = New shares from the company ; Desk = Preparing FC-TRS for the FPI
Q Which report covers the new shares?
+ Form FC-GPR, from the company
- Form FC-TRS, from the FPI :: That is when market purchases caused it.
- Form FC-GPR, from the FPI :: The company files FC-GPR.
- Form FC-TRS, from the custodian :: The custodian doesn't file it.
W New shares: the company files FC-GPR. Bought on the market: the FPI files FC-TRS.
%=FDI/RGT/030
@3|1|T|Bonus for a portfolio holder
F Investor = FPI with 9.8 per cent of a listed company ; Event = Bonus issue, one for one, to all ; Holding after = 9.8 per cent
Q What are the bonus shares?
+ Portfolio investment, like the rest
- FDI, as it holds twice the shares :: The percentage hasn't moved, and the nature follows the old shares.
- FDI, as they came from the company :: How they came doesn't change the nature.
- Neither, as nothing was paid :: They follow the original holding.
W Bonus and rights shares keep the nature of the holding they come from.
%=FDI/DEF/101
@3|1|T|One investor, two companies
F Foreign investor = Holds Company A as FDI ; Also holds = Company B as portfolio investment ; Desk = "It can be FDI in one and portfolio in the other"
Q Is the desk right?
+ Yes. The choice is for each company
- No. An investor can be only one kind :: The bar is within one company.
- No, if both companies are listed :: That isn't the test.
- Yes. It can mix them in one company too :: That it can't.
W FDI and portfolio investment can't be mixed in the same company. In different companies they can.
%=FDI/NRI/160
@3|2|T|Many small holders
F Listed company = Holdings by individuals abroad, with repatriation ; Largest = 6 per cent ; All together = 13 per cent ; Shareholders' special resolution = None
Q Is a limit crossed?
+ No. Together they can hold 24 per cent
- Yes. Together they can hold 10 per cent :: That was the older rule, before the 2026 change.
- Yes. Each one can hold only 5 per cent :: That was the older rule too. Now it is below 10.
- No. There is no limit for all of them :: There is one, at 24 per cent.
W Each individual stays below 10 per cent and all of them together within 24. No special resolution is needed for that now.
%=FDI/NRI/157
@2|1|C|Paid from the good account
F Investor = NRI, without repatriation ; Paid from = NRE account ; Sells shares for = ₹20 lakh ; Asks for the money in = NRE account
Q Where does the money go?
+ The NRO account
- The NRE account, as it came from there :: The account that paid doesn't decide.
- Half to each :: It isn't split.
- Straight abroad :: The holding was without repatriation.
W Sale money goes only to the NRO account, whatever account paid.
%=FDI/LLP/153
@3|1|T|A company can, an LLP can't
F Sector = 100 per cent automatic, but with performance conditions ; Business 1 = A company ; Business 2 = An LLP ; Foreign investor = Wants both
Q Where can it invest under the automatic route?
+ Only in the company
- In both, as the sector is 100 per cent :: An LLP needs a sector without conditions.
- Only in the LLP :: It is the other way round.
- In neither :: The company is open, on the conditions.
W An LLP can take foreign capital only where 100 per cent is automatic and there are no performance conditions.
%=FDI/ISS/165
@3|2|N|The smaller of the two
F Foreign parent = Spent USD 300,000 on set-up ; 5 per cent of the subsidiary's authorised capital = USD 180,000 ; Other limit = USD 500,000
Q How much can be covered by shares?
+ USD 180,000
- USD 300,000 :: It is above 5 per cent of authorised capital.
- USD 500,000 :: The lower of the two limits applies.
- USD 680,000 :: The limits aren't added.
W The limit is 5 per cent of authorised capital or USD 500,000, whichever is less.
%fimd Annex 1, para 1.2 :: has already acquired control of such company in accordance with SEBI (Substantial Acquisition of Shares and Takeover) Regulations, 2011 and continues to hold such control;
@3|1|C|An FDI investor on the exchange
F Foreign company = Holds 15 per cent of a listed company as FDI ; Control of the company = With an Indian family ; Wants = To buy 2 per cent more on the exchange
Q Can it buy on the exchange as FDI?
+ No. That needs control of the company
- Yes. It is already an FDI investor :: Holding FDI isn't enough.
- Yes. 17 per cent is below 25 :: The takeover trigger isn't this test.
- No. No foreigner can buy on the exchange :: FPIs can, and so can one with control.
W A foreign direct investor can buy on an Indian exchange only if it already controls the company under the takeover rules.
%=FDI/REM/173
@3|2|C|Sold cheaply, sent abroad
F Seller = Foreign investor, repatriable shares ; Buyer = Resident ; Fair value = ₹500 ; Price = ₹400, tax paid
Q Can the bank send the money abroad?
+ Yes. Below fair value is fine here
- No. It broke the pricing rule :: On a sale to a resident, fair value is the most, not the least.
- No. RBI has to approve each remittance :: The bank can allow it.
- Yes. Pricing doesn't matter for remittance :: It does, but this price passes.
W The bank can remit if the holding was repatriable and the price followed the rules. ₹400 is under the ceiling.
%=FDI/IDR/180
@2|1|N|Thirteen months of waiting
F Indian Depository Receipts issued = 1 June 2025 ; Holder asks for the foreign shares = 10 July 2026
Q Does the one-year bar stop this?
+ No. The year ended on 31 May 2026
- Yes. It is two years :: It is one.
- Yes. They can never be redeemed :: They can after a year.
- No. There is no waiting time :: There is one year.
W Receipts can't be redeemed into shares in the first year after issue.
%=FDI/PRC/151
@3|1|T|Who values the swap?
F Deal 1 = New shares for cash, unlisted ; Deal 2 = Shares of an Indian company for shares of a foreign one ; Valuer of both = A chartered accountant
Q Where is this valuer not enough?
+ Only in deal 2
- In both :: For cash, a chartered accountant can certify.
- Only in deal 1 :: It is the other way round.
- In neither :: A swap needs a merchant or investment banker.
W A swap of any size is valued by a merchant banker, or a regulated investment banker abroad.
%=FDI/REP/177
@3|1|T|Two payments, two forms
F Sale agreed = 1 March ; First payment = 1 March, 80 per cent ; Second payment = 1 December, 20 per cent ; FC-TRS filed = Once, in March
Q What is missing?
+ A second form, for December's money
- Nothing. One sale needs one form :: Each tranche is reported.
- A form FC-GPR for December :: That is for new shares.
- A correction of the March form :: A new filing is needed, not a correction.
W With deferred payment, FC-TRS is filed on each tranche.
%=FDI/LLP/156
@3|1|T|In at capital, out by sale
F LLP = Received foreign capital on 1 June ; Same LLP share = Sold by the foreign partner to a resident on 1 September, paid that day
Q Which forms and times fit?
+ LLP (I) in 30 days, LLP (II) in 60
- LLP (I) in 60 days, LLP (II) in 30 :: The times are swapped.
- LLP (I) in 30 days for both :: A transfer goes in LLP (II).
- FC-GPR in 30 days, FC-TRS in 60 :: Those are for company shares.
W New capital goes in LLP (I) within 30 days, and a transfer in LLP (II) within 60.
%fimd para 8.9.2 :: the transfer should be for a consideration which is not more than the fair price of the capital contribution/ profit share of an LLP.
@3|1|T|Selling an LLP share home
F Seller = Foreign partner ; Buyer = Resident ; Fair price = ₹3 crore ; Agreed price = ₹3.4 crore
Q Is the price too high?
+ Yes. Fair price is the most
- No. An LLP has no pricing rules :: It has its own, much like company shares.
- No. It is above the fair price :: That is right for a sale to a foreigner.
- Yes. Fair price is the least :: Here it is a ceiling.
W From a foreign partner to a resident, the price can't be above the fair price.
%fimd para 9.3.3 :: Indirect foreign Investment is permitted in an LLP in sectors where foreign investment is allowed 100% under automatic route and there are no FDI linked performance conditions.
@3|2|C|Through an Indian company into an LLP
F Investor = Indian company, foreign owned ; Target = LLP ; LLP's sector = Capped at 74 per cent
Q Can it put capital into the LLP?
+ No. The sector isn't fully open
- Yes. The investor is an Indian company :: It is foreign owned, so this is indirect foreign investment.
- Yes, up to 74 per cent :: A capped sector is closed to LLPs, not partly open.
- No. An LLP can't take indirect foreign money :: It can, in a fully open sector.
W Direct or indirect, foreign money goes into an LLP only where 100 per cent is automatic and unconditional.
%fimd para 9.4.1 :: or in trading book, or for acquisition of shares due to defaults in loans, will not be considered as indirect foreign investment.
@3|2|C|A bank left holding shares
F Bank = Indian, mostly foreign owned ; Holds = 12 per cent of a borrower ; How it got them = Took them over when the loan failed
Q Is this indirect foreign investment in the borrower?
+ No. Shares taken for a failed loan are let off
- Yes. The bank is foreign owned :: This kind of holding is an exception.
- Yes. 12 per cent is above 10 :: The size isn't the test here.
- No. A bank's holdings never count :: Its strategic ones do.
W Shares a bank gets through loan defaults, restructuring or its trading book aren't counted. Strategic stakes are.
%=FDI/REP/176
@2|1|T|A form for fund units
F Foreign investor = Buys units of an Indian REIT ; REIT's desk = Preparing Form FC-GPR
Q What is the right form?
+ Form InVI, within 30 days of issue
- Form FC-GPR, within 30 days of issue :: That is for a company's shares.
- Form InVI, within 60 days of issue :: It is 30.
- Form DI, within 30 days of issue :: That is for downstream investment.
W Investment vehicles report units issued to foreign investors in Form InVI.
%=FDI/ISS/162
@3|1|T|New machine, no cash
F Supplier abroad = Sends a new machine ; Wants = Shares in return ; Sector = Automatic route ; Independent valuation = Done
Q Does the lack of cash stop the deal?
+ No. New capital goods can pay for shares
- Yes. FDI has to come in cash :: Some other modes are allowed.
- Yes. Only software can be swapped :: Machinery is named.
- No. Used or new makes no difference :: Used machines are left out.
W Shares can be issued against imported capital goods, but not second-hand ones, on the conditions set.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "FDI", "FDI/PHD", 301)
