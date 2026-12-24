"""IPO and primary market cases for product heads, December 2026. Format: cards2.py."""
import os, runpy
TEXT = """
%icdr Schedule XIII, Part A, para 10(c)(I)(ii) :: a minimum of 5 such investors and a maximum of 15 such investors for allocation up to two hundred fifty crore rupees and an additional 15 such investors for every additional two hundred fifty crore rupees or part thereof, shall be permitted
@3|0|N|How many anchors at ₹600 crore?
F Anchor book = ₹600 crore ; Exchange = Main board ; Banker's list = 42 investors
Q Is the list too long?
+ No. It can have 45 at most
- Yes. It can have 30 at most :: The part above ₹500 crore adds another 15.
- No. It can have 60 at most :: 15 plus 15 for each extra ₹250 crore or part gives 45.
- No. There is no limit above ₹250 crore :: The number grows with size, but it is still limited.
W 15 for the first ₹250 crore, 15 for the next ₹250 crore and 15 for the part left: 45.
@3|0|T|How many anchors at ₹500 crore?
F Anchor book = ₹500 crore ; Exchange = Main board ; Banker's list = 32 investors
Q Is the list short enough?
+ No. It can have 30 at most
- Yes. It can have 45 at most :: ₹500 crore is two full slabs, not three.
- No. It can have 25 at most :: That was the earlier rule, with 10 for each extra slab.
- Yes. It can have 40 at most :: The slabs add 15 each.
W 15 for the first ₹250 crore and 15 for the next: 30.
%icdr Schedule XIII, Part A, para 10(c)(I)(i) :: subject to minimum allotment of five crore rupees per such investor;
@3|2|T|Bid big, get little
F Anchor's bid = ₹12 crore ; Exchange = Main board ; Allotment planned = ₹4 crore
Q What is wrong?
+ The allotment is below ₹5 crore
- The allotment is below ₹10 crore :: ₹10 crore is the smallest bid, not the smallest allotment.
- The bid is below ₹15 crore :: ₹10 crore is enough for a bid.
- Nothing. The banker decides anchor allotments :: It does, but each has a floor.
W On the main board an anchor bids at least ₹10 crore and is allotted at least ₹5 crore.
%=IPO/ANC/027
@3|1|N|What insurers leave behind
F Anchor book = ₹300 crore ; Kept for life insurers and pension funds = 6.67 per cent, about ₹20 crore ; Their bids = ₹8 crore
Q What can happen to the ₹12 crore left over?
+ It can go to domestic mutual funds
- It goes to foreign portfolio investors :: The rule names domestic mutual funds.
- It moves to retail investors :: It stays within the anchor book.
- It has to stay unallotted :: It can be used.
W Any shortfall in the insurers' and pension funds' part may be given to domestic mutual funds.
@3|1|N|The mutual funds' third
F Anchor book = ₹300 crore ; Planned for domestic mutual funds = ₹80 crore ; Mutual funds' bids = ₹200 crore
Q Is the plan enough for mutual funds?
+ No. About ₹100 crore is kept for them
- Yes. The banker can choose freely :: It can choose names, but this part is reserved.
- No. About ₹120 crore is kept for them :: ₹120 crore is mutual funds, insurers and pension funds together.
- Yes. About ₹20 crore is kept for them :: That is the insurers' and pension funds' part.
W One-third of the anchor book, 33.33 per cent, is reserved for domestic mutual funds.
%icdr Schedule XIII, Part A, para 10(b) :: Up to sixty per cent. of the portion available for allocation to qualified institutional buyers shall be available for allocation/allotment (“anchor investor portion”) to the anchor investor(s).
@3|1|N|From issue size to anchor book
F Issue = ₹2,000 crore, book built, profitable company ; Most for QIBs = 50 per cent ; Anchor share = 60 per cent of the QIB part
Q What is the largest anchor book?
+ ₹600 crore
- ₹1,200 crore :: 60 per cent is of the QIB part, not of the whole issue.
- ₹1,000 crore :: That is the whole QIB part.
- ₹300 crore :: Anchors can take 60 per cent of the QIB part, not 30.
W ₹1,000 crore for QIBs, and 60 per cent of that is ₹600 crore.
%icdr Schedule XIII, Part A, para 10(f) :: the balance, if any, shall be paid within two days of the date of closure of the issue.
@2|1|N|The anchor's second payment
F Anchor allocation price = ₹400 ; Final issue price = ₹412 ; Issue closed = Wednesday
Q When must the anchor pay the extra ₹12 a share?
+ Within two days of the close
- Within two days of listing :: The clock runs from the issue closing.
- On the anchor bidding day itself :: The final price wasn't known then.
- Never. Its price was fixed at ₹400 :: When the final price is higher, the anchor pays the difference.
W The balance is paid within two days of the issue closing.
%=IPO/ANC/022
@3|2|N|Anchor shares on day 60
F Anchor allotted = 4,00,000 shares ; Allotment date = 1 June 2026 ; Client wants to sell = 3,00,000 shares on 31 July 2026
Q How many can go?
+ 2,00,000
- 3,00,000 :: Half are still tied in for 90 days.
- 4,00,000 :: The 30-day part is free, but the other half isn't.
- None :: The first half came free after 30 days.
W After 30 days half are free, and the other half after 90. On day 60, half can go.
@3|1|T|Anchor shares on day 95
F Anchor allotted = 4,00,000 shares ; Allotment date = 1 June 2026 ; Client wants to sell = 3,00,000 shares on 4 September 2026
Q How many can go?
+ All 3,00,000
- 2,00,000 :: The second half came free after 90 days.
- None :: Both lock-ins are over.
- 1,00,000 :: No part is still tied in.
W Both lock-ins, 30 and 90 days, have ended by day 95.
%=IPO/ANC/026
@3|2|T|One fund, two doors
F Bidder = A mutual fund scheme ; Monday = Bids as an anchor ; Tuesday = The same scheme bids again in the QIB part
Q What should happen to Tuesday's bid?
+ It stays, as the two aren't multiple bids
- It is rejected as a second bid on one PAN :: Anchor and QIB bids by one buyer are let through.
- It is added to the anchor bid :: The two are kept apart.
- It stays only if Monday's bid is withdrawn :: Neither has to be withdrawn.
W A QIB may bid as an anchor and again in the QIB portion.
%=IPO/BID/004
@2|2|T|The high-net-worth bidder on day two
F Bidder = Individual ; Bid = ₹8 lakh ; Day two = Wants to cut it to ₹4 lakh
Q Can the bid be cut?
+ No. This bidder can only raise it
- Yes. Any individual can revise a bid :: Only retail individual investors can lower or withdraw.
- Yes, until the issue closes :: That is the retail rule.
- No. No bid can ever be changed :: It can be raised.
W Above ₹2 lakh an individual is a non-institutional investor, who can't withdraw or lower a bid.
@2|1|T|The same person, a smaller bid
F Bidder = Individual ; Bid = ₹1.8 lakh ; Day two = Wants to withdraw it
Q Can the bid be withdrawn?
+ Yes. Up to ₹2 lakh it can be
- No. A bid once made is final :: Retail bids can be revised or withdrawn until the close.
- No. It can only be raised :: That is for larger bidders and institutions.
- Yes, but only on the last day :: Any time until the close.
W At not more than ₹2 lakh the bidder is a retail individual investor, who may withdraw until the issue closes.
%=IPO/BID/001
@3|0|T|Which FPI is a QIB?
F FPI A = A foreign individual ; FPI B = A regulated foreign fund ; FPI C = A foreign company investing its own money
Q Which of them can bid as a qualified institutional buyer?
+ Only B
- All three, as each has an FPI licence :: The licence alone isn't enough.
- B and C :: Corporate bodies are left out.
- A and B :: Individuals are left out.
W FPIs count as QIBs, except individuals, corporate bodies and family offices.
%=IPO/BID/003
@2|1|N|Two lakh and one lot more
F Bidder = Individual ; Lot = 30 shares at ₹500, or ₹15,000 ; Bid = 14 lots
Q In which category does it fall?
+ Non-institutional, as it is ₹2.1 lakh
- Retail, as ₹2 lakh is only a guide :: ₹2 lakh is a hard line.
- Retail, as the bidder is an individual :: The size of the bid decides too.
- Institutional, as it is above ₹2 lakh :: An individual isn't a QIB.
W 14 lots cost ₹2.1 lakh, above the retail limit of ₹2 lakh.
%=IPO/BID/161
@3|1|T|Who can bid at cut-off?
F Bidder = Family trust ; Bid = ₹1.9 lakh ; Price box = "Cut-off"
Q Is the price box all right?
+ No. Only retail individuals can use cut-off here
- Yes. The bid is below ₹2 lakh :: The size fits, but a trust isn't an individual investor.
- Yes. Any bidder can use cut-off :: Others must name a price.
- No. Cut-off isn't allowed in any IPO :: Retail individual investors may use it.
W Cut-off is for retail individual investors. A trust has to name its price.
%=IPO/BID/007
@2|1|E|A QIB that pays at the end
F Bidder = Insurance company ; Bid = ₹50 crore ; Blocked with the bid = ₹5 crore ; Its reason = "We are an institution, the rest comes on allotment"
Q Is something wrong with the bid?
+ Yes. All applicants pay the full amount
- No. Institutions pay 10 per cent first :: That isn't the rule. The full amount is due.
- No, if a bank guarantees the rest :: A guarantee doesn't replace the money.
- Yes. Institutions have to pay 25 per cent :: It is the full amount.
W The entire application money is payable as margin by every applicant.
%=IPO/BID/002
@2|1|T|The fund that isn't yet registered
F Bidder = Alternative investment fund ; SEBI registration = In-principle approval only ; Category it wants = QIB
Q Can it bid as a QIB?
+ No. The fund has to be registered
- Yes. In-principle approval is enough :: The definition asks for registration with SEBI.
- Yes. Any large fund is a QIB :: Size isn't the test here.
- No. AIFs are never QIBs :: Registered ones are.
W The definition covers funds registered with SEBI. Until then it isn't a QIB.
%=IPO/ALT/055
@3|2|N|Interest for a late refund
F Money blocked = ₹20 lakh ; Delay beyond the allowed time = 10 days ; Year = 365 days
Q About how much interest is due?
+ ₹8,200
- ₹5,500 :: That is 10 per cent a year. The rate is 15.
- ₹3,00,000 :: That is a full year's interest.
- ₹82 :: Two zeros are missing.
W ₹20 lakh x 15 per cent x 10/365 is about ₹8,200.
%=IPO/ALT/051
@3|0|N|Friday close, Monday holiday
F Issue closes = Thursday ; Friday = Working day ; Next Monday = Exchange holiday ; Tuesday and Wednesday = Working days
Q When should the shares list?
+ Next Wednesday
- Next Tuesday :: The holiday doesn't count, so Tuesday is only day two.
- Next Friday :: That is day five.
- Next Monday :: The exchange is shut that day.
W T is Thursday. Friday is T+1, Tuesday is T+2 and Wednesday is T+3.
%=IPO/ALT/052
@3|1|N|All of it is an offer for sale
F Issue = Offer for sale by existing holders only ; Fresh shares = None ; Bids = 82 per cent of the offer
Q Does the 90 per cent minimum subscription sink the issue?
+ No. That test leaves out a pure offer for sale
- Yes. It needs at least 90 per cent :: That applies to an issue raising fresh money.
- Yes. It needs at least 100 per cent :: There is no such level.
- No. 75 per cent is enough here :: The rule gives no 75 per cent level for this.
W The 90 per cent minimum doesn't apply to an offer for sale. Other listing conditions still do.
%=IPO/LCK/042
@3|2|T|The fund that came in late
F Holder = Category II AIF ; Bought shares = 1 February 2026 ; IPO allotment = 1 June 2026
Q Until when are its shares locked in?
+ 31 July 2026
- 30 November 2026 :: That is six months from the IPO allotment, for ordinary holders.
- 31 January 2027 :: A year isn't the period.
- Not at all, as funds are let off :: They are let off the usual lock-in, but have one from purchase.
W A Category II fund's lock-in is six months from the date it bought: 1 February to 31 July.
@3|0|T|The hedge fund that came in late
F Holder = Category III AIF ; Bought shares = 1 February 2026 ; IPO allotment = 1 June 2026
Q Until when are its shares locked in?
+ 30 November 2026
- 31 July 2026 :: The purchase-date rule covers only Category I and II AIFs.
- 31 August 2026 :: Three months isn't the period.
- Not at all, as AIFs are let off :: Category III isn't on the list.
W Category III funds are treated like any other holder: six months from allotment in the IPO.
%icdr Regulation 17(1), Explanation (i) :: the holding period of such convertible securities as well as that of resultant equity shares together shall be considered for the purpose of calculation of [six months period]
@3|1|N|Preference shares first, shares later
F Holder = FVCI ; Bought fully paid convertible preference shares = 1 September 2025 ; Turned into shares = 1 May 2026 ; IPO allotment = 1 June 2026
Q Are its shares still locked in after the IPO?
+ No. Both holding periods are added up
- Yes, until 31 October 2026 :: The clock doesn't restart on conversion.
- Yes, until 30 November 2026 :: That is for ordinary holders.
- No. FVCIs never have a lock-in :: They have six months from purchase.
W From 1 September 2025 more than six months had passed by the IPO, counting both securities.
%icdr Regulation 16(1)(b) :: Provided that in case the majority of the issue proceeds excluding the portion of offer for sale is proposed to be utilized for capital expenditure, then the lock-in period shall be one year from the date of allotment
@3|1|T|The promoters' extra shares
F Promoters hold after the IPO = 55 per cent ; Main use of the money = A new factory ; Part above the 20 per cent minimum = 35 per cent
Q How long is the 35 per cent locked in?
+ One year
- Six months :: That is when the money isn't mainly for capital spending.
- Eighteen months :: That is for the 20 per cent, in the ordinary case.
- Three years :: That is for the 20 per cent, in this case.
W When most of the fresh money goes to capital spending, the 20 per cent is locked in for three years and the rest for one year.
@3|3|C|Repaying the factory loan
F Fresh money = ₹400 crore ; Use = ₹260 crore to repay a loan ; Loan was taken = To build the plant ; Promoters' 20 per cent = Lock-in to be fixed
Q Is this capital spending for the lock-in?
+ Yes. Repaying a loan taken for the plant counts
- No. Repaying a loan is never capital spending :: It is, when the loan paid for such spending.
- Yes. Any use above half the money counts :: Right outcome, wrong reason. The purpose of the loan decides.
- No. The plant was built before the IPO :: The definition covers existing loans taken for it.
W Capital expenditure includes repaying existing loans taken for that purpose, so the longer lock-ins apply.
%=IPO/PRO/119
@3|2|N|Counting the promoters' twenty
F Shares after the issue = 10 crore ; Promoters hold = 2.6 crore ; Of these, pledged to a bank = 50 lakh
Q Are the promoters short of their 20 per cent?
+ No. 21 per cent can be counted
- No. They hold 26 per cent :: Pledged shares can't be part of the minimum.
- No, if the bank gives a letter :: The rule leaves out pledged shares.
- Yes. They need 26 per cent free :: The minimum is 20.
W Take off the 50 lakh pledged: 2.1 crore of 10 crore is 21 per cent.
%=IPO/LCK/044
@3|1|T|The pledge that came good
F Shares = Locked in and pledged to a bank ; Borrower = Repaid the loan ; Lock-in left = Four months ; Borrower asks = Free the shares for sale
Q What can the depository participant do?
+ Release the pledge, but keep the lock-in
- Release both, as the loan is repaid :: The lock-in has nothing to do with the loan.
- Keep both until the four months are over :: The pledge can go now.
- Release the lock-in, but keep the pledge :: It is the other way round.
W A pledge and a lock-in are separate. Ending one doesn't end the other.
%=IPO/LCK/126
@3|1|T|Selling locked-in shares to an outsider
F Seller = Early investor, shares locked in for three more months ; Buyer 1 = Another holder with locked-in shares ; Buyer 2 = A new fund with none
Q To whom can it transfer them now?
+ Only to buyer 1
- To either of them :: A holder with no locked-in shares can't take them.
- Only to buyer 2 :: It is the other way round.
- To neither until the lock-in ends :: A move between locked-in holders is allowed.
W Locked-in shares can move to another holder of locked-in shares, and the rest of the lock-in moves with them.
%=IPO/OFS/115
@3|1|N|How much can this holder sell?
F Company = Filing under the route for companies without a profit record ; Holder has = 24 per cent, before the issue ; Wants to sell = 15 per cent of the company
Q Is that too much?
+ Yes. It can sell 12 per cent at most
- No. It keeps more than 5 per cent :: The limit is half of what it holds.
- Yes. It can sell 10 per cent at most :: That is for holders of up to 20 per cent.
- No. There is no limit on an offer for sale :: On this route there is.
W A holder with more than 20 per cent can sell up to half of its stake.
@3|1|T|The holder just under the line
F Company = Filing under the route for companies without a profit record ; Holder has = 18 per cent, before the issue ; Wants to sell = 12 per cent of the company
Q Is that allowed?
+ No. It can sell 10 per cent at most
- No. It can sell 9 per cent at most :: Half is for holders above 20 per cent.
- Yes. It keeps some of its stake :: The limit is 10 per cent of the company.
- Yes. The limits are only for promoters :: They cover large and small holders alike.
W A holder with 20 per cent or less can sell up to 10 per cent of the company.
%=IPO/OFS/113
@2|1|N|Eleven months and counting
F Offer for sale by = An early investor ; Shares bought = 1 August 2025 ; Draft offer document filed = 1 July 2026
Q Can these shares be offered?
+ No. They need a full year before the filing
- Yes. A year will have passed by listing :: The test is at the filing of the draft.
- Yes. Six months is enough :: Six months is a lock-in period, not this test.
- No. They need two years before the filing :: One year is enough.
W Shares in an offer for sale must be held for at least one year before the draft offer document is filed.
%=IPO/PRC/133
@2|1|N|Stretching the band
F Floor = ₹250 ; Cap = ₹300 ; Banker = "Exactly 20 per cent, is that too much?"
Q Is the band allowed?
+ Yes. The cap can be up to ₹300
- No. The cap has to be below ₹300 :: Exactly 120 per cent is allowed.
- No. The cap can't be above ₹275 :: 10 per cent is the retail discount limit.
- Yes. There is no upper limit on a band :: There is, at 120 per cent of the floor.
W The cap may be up to and including 120 per cent of the floor.
%=IPO/PRC/134
@3|1|N|Squeezing the band
F Floor = ₹400 ; Cap = ₹415 ; Reason = "Investors like certainty"
Q Is the band too narrow?
+ Yes. The cap has to be at least ₹420
- No. It is under ₹480 :: That is the upper end. There is a lower end too.
- Yes. The cap has to be at least ₹440 :: The gap has to be 5 per cent, not 10.
- No. A narrow band is always fine :: A band has a minimum width.
W The cap must be at least 105 per cent of the floor: ₹420.
%=IPO/PRC/138
@3|2|N|A new band on the last day
F Issue open since = Monday ; Closing day = Wednesday ; Band revised = Wednesday morning ; Holidays = Only weekends
Q What is the earliest the issue can now close?
+ Monday
- Wednesday, as planned :: A revision always adds time.
- Thursday :: One day is for a bank strike or similar event.
- Friday :: Three working days take it past Friday.
W A revised band adds at least three working days: Thursday, Friday and Monday.
%=IPO/PRC/136
@2|1|N|A little off for small investors
F Issue price = ₹800 ; Retail price planned = ₹730 ; Staff price planned = Not part of this question
Q Is the retail price allowed?
+ Yes. It is within 10 per cent
- No. Everyone has to pay the same :: Retail investors can get a discount.
- No. The discount can't pass 5 per cent :: The limit is 10.
- Yes. The company can set any discount :: Only up to 10 per cent.
W 10 per cent off ₹800 is ₹720, so ₹730 is fine.
%=IPO/ALC/142
@3|2|N|Between two and ten lakh
F Issue = Main board, book built, ₹1,000 crore ; Non-institutional part = ₹150 crore ; Bidder's application = ₹10 lakh exactly
Q Which part does this bid compete in?
+ The ₹50 crore for bids up to ₹10 lakh
- The ₹100 crore for bids above ₹10 lakh :: Exactly ₹10 lakh still falls in the smaller group.
- The whole ₹150 crore :: The part is split in two.
- The retail part :: That stops at ₹2 lakh.
W One-third of the non-institutional part is for bids above ₹2 lakh and up to ₹10 lakh.
%=IPO/ALC/141
@3|2|N|A company with no profits
F Company = No profit record, so it uses the QIB-heavy route ; Net offer = ₹800 crore ; Retail quota planned = ₹280 crore
Q Is the retail quota right?
+ No. It can't be more than ₹80 crore
- Yes. Retail always gets 35 per cent :: That is for a company with a profit record.
- No. It has to be at least ₹280 crore :: On this route it is a ceiling, not a floor.
- No. It can't be more than ₹120 crore :: 15 per cent is the non-institutional ceiling.
W On this route at least 75 per cent goes to QIBs and not more than 10 per cent to retail.
%=IPO/ALC/149
@3|2|N|Too many small bidders
F Retail shares = 30 lakh ; Lot = 30 shares ; Retail bidders = 4 lakh, each for at least one lot
Q How many bidders can get a lot?
+ 1 lakh, chosen by draw
- All 4 lakh, with fewer shares each :: No one can get less than one lot.
- 1 lakh, the first to apply :: Speed doesn't count.
- 1 lakh, those with the largest bids :: Size doesn't count.
W 30 lakh shares make 1 lakh lots. Nobody gets less than a lot, so a draw decides.
%=IPO/GSO/153
@2|1|N|The green shoe, and then some
F Issue = 2 crore shares ; Over-allotment planned = 34 lakh shares
Q Is the over-allotment over the limit?
+ Yes. It can be 30 lakh at most
- No. It can be 40 lakh at most :: The limit is 15 per cent, not 20.
- Yes. It can be 20 lakh at most :: The limit is 15 per cent, not 10.
- No. The agent sets the size :: The rules cap it.
W 15 per cent of 2 crore is 30 lakh shares.
%=IPO/GSO/061
@3|1|N|Still buying on day 34
F Trading permission = 1 June 2026 ; Stabilising agent = Bought shares on 4 July 2026
Q What is wrong with the July purchase?
+ It came after the 30-day window
- It should have been made before listing :: Stabilising follows trading permission.
- It needed the issuer's approval that day :: The missing piece is the time.
- Nothing. The window is 60 days :: It is 30 days.
W Stabilising can run for up to 30 days from trading permission.
%=IPO/GSO/154
@3|1|T|Returning what was borrowed
F Stabilisation period ended = Tuesday ; Borrowed shares = From a promoter ; Agent plans to return them = The following Monday
Q Is the plan in time?
+ No. They go back by Thursday
- Yes. It has five working days :: It has two.
- Yes. It has until the lock-in ends :: The return comes first, and the lock-in runs on afterwards.
- No. They go back the same day :: Two working days are allowed.
W Borrowed shares are returned within two working days of the end of the period.
%=IPO/ASB/191
@2|1|T|UPI at five lakh
F Bidder = Individual ; Bid = ₹5 lakh ; Payment = UPI mandate
Q Can UPI be used?
+ Yes. ₹5 lakh is the upper limit
- No. UPI stops at ₹2 lakh :: ₹2 lakh is the retail line, not the UPI limit.
- No. UPI is only for retail bids :: Individuals can use it up to ₹5 lakh.
- Yes. UPI has no limit in an IPO :: It has one.
W UPI can be used for IPO bids of up to ₹5 lakh.
%=IPO/ASB/186
@2|1|C|Dad's bank account
F Bidder = Daughter, own PAN and demat account ; Money blocked = In her father's bank account ; Her name = Not on that account
Q What is likely to happen to the bid?
+ It can be rejected as third-party money
- It goes through, as the PAN is hers :: The bank account has to be hers as well.
- It goes through, as they are family :: Family isn't an exception.
- It is moved to the father's name :: A bid isn't moved to someone else.
W Bids using someone else's bank account or UPI are liable to be rejected.
%icdr Regulation 164(1) :: the price of the equity shares to be allotted pursuant to the preferential issue shall be not less than higher of the following:
@3|2|N|The higher of two averages
F Average price, 90 trading days = ₹210 ; Average price, 10 trading days = ₹235 ; Price agreed with the investor = ₹238
Q Is the agreed price too low?
+ No. It has to be at least ₹235
- No. It is above the 90-day average :: It has to be at or above the higher of the two.
- No. It is above the average of both :: The two aren't averaged.
- Yes. It has to be at least ₹258.50 :: No 10 per cent is added here.
W The floor is the higher of the 90-day and 10-day volume weighted averages.
@3|1|T|When the price has been falling
F Average price, 90 trading days = ₹260 ; Average price, 10 trading days = ₹225 ; Market price today = ₹220 ; Price agreed = ₹230
Q Is the agreed price allowed?
+ No. It has to be at least ₹260
- Yes. It is above today's price :: Today's price isn't the test.
- Yes. It is above the 10-day average :: The higher of the two counts, and that is ₹260.
- No. It has to be at least ₹242.50 :: The two aren't averaged.
W In a falling market the 90-day average is the higher one, so it sets the floor.
%icdr Regulation 161(a) :: in case of preferential issue of equity shares, the date thirty days prior to the date on which the meeting of shareholders is held to consider the proposed preferential issue:
@3|1|N|Which day fixes the price?
F Board meeting = 10 June 2026 ; Shareholders' meeting = Wednesday 15 July 2026 ; Issue = Equity shares, preferential
Q What is the relevant date?
+ Monday 15 June 2026
- Wednesday 10 June 2026 :: The board meeting doesn't set it.
- Wednesday 15 July 2026 :: It is 30 days before the shareholders' meeting.
- Friday 12 June 2026 :: It would move back only if the 15th were a holiday.
W The relevant date is 30 days before the shareholders' meeting: 15 June.
@3|1|T|The relevant date falls on a Sunday
F Shareholders' meeting = Tuesday 14 July 2026 ; Thirty days earlier = Sunday 14 June 2026 ; Issue = Equity shares, preferential
Q Which day is the relevant date?
+ The day before the weekend, Friday 12 June
- Monday 15 June, the next trading day :: It moves back, not forward.
- Sunday 14 June, whatever the day :: A weekend date has to move.
- Tuesday 16 June, 28 days before :: The count isn't changed.
W When it falls on a weekend or a holiday, the day before the weekend or holiday is used.
%icdr Regulation 167(1) :: Provided further that equity shares allotted in excess of the twenty per cent. shall be locked-in for
@3|2|T|New shares for a promoter
F Allottee = Promoter ; Issue = Preferential, listed equity shares ; Size = 6 per cent of the total capital, the first such issue
Q How long are the new shares locked in?
+ 18 months from trading approval
- Six months from trading approval :: That is for non-promoters, or a promoter's part above 20 per cent.
- Three years from allotment :: That was the older period.
- 90 trading days from the relevant date :: That is for shares held before the issue.
W A promoter's preferential shares, up to 20 per cent of the capital, are locked in for 18 months.
@3|0|T|New shares for an outside investor
F Allottee = Foreign portfolio investor, not a promoter ; Issue = Preferential, listed equity shares ; Trading approval = 1 July 2026
Q Until when are the new shares locked in?
+ 31 December 2026
- 31 December 2027 :: 18 months is for promoters.
- 30 June 2027 :: One year is for unlisted convertibles.
- 90 trading days from 1 July 2026 :: That is for shares it held before.
W A non-promoter's preferential shares are locked in for six months from trading approval.
%icdr Regulation 167(2), proviso :: in case of convertible securities or warrants which are not listed on stock exchanges, such securities shall be locked in for a period of one year from the date of allotment.
@3|1|T|Warrants, not shares
F Allottee = Outside investor ; Instrument = Unlisted warrants, preferential ; Allotted = 1 July 2026
Q Until when are the warrants locked in?
+ 30 June 2027
- 31 December 2026 :: Six months is for the shares.
- 31 December 2027 :: 18 months is for a promoter's shares, and also the longest life of a warrant.
- They have no lock-in until exercised :: Unlisted warrants have one of their own.
W Unlisted convertibles and warrants are locked in for one year from allotment.
%icdr Regulation 162(1) :: The tenure of the convertible securities of the issuer shall not exceed eighteen months from the date of their allotment.
@2|1|T|How long can a warrant live?
F Issue = Preferential warrants of a listed company ; Holder can convert = Any time in three years
Q Is the term too long?
+ Yes. It has to be 18 months or less
- No. Up to 60 months is allowed :: 60 months is for a QIP.
- No. The shareholders approved it :: They can't approve a longer term.
- Yes. It has to be 12 months or less :: The limit is 18.
W Convertibles from a preferential issue can run for up to 18 months.
%icdr Regulation 177 :: placement shall not exceed sixty months from the date of allotment.
@3|0|T|Convertibles sold in a QIP
F Issue = Qualified institutions placement of convertible bonds ; Term = Four years
Q Is the term allowed?
+ Yes. It can run for up to 60 months
- No. It can run for up to 18 months :: That is for a preferential issue.
- No. It can run for up to 36 months :: The limit is 60.
- Yes. QIP convertibles have no limit :: They have one.
W Convertibles sold in a QIP can run for up to 60 months.
%icdr Regulation 160(c) :: all equity shares held by the proposed allottees in the issuer are in dematerialised form
@2|1|C|A few old certificates
F Allottee = Wants new shares in a preferential issue ; Already holds = 5,000 shares in demat and 200 on paper
Q Can the company go ahead with this allottee?
+ No. The 200 have to be in demat first
- Yes. The new shares will be in demat :: The old ones have to be too.
- Yes. 200 is a tiny part :: All of its holding must be in demat.
- No. It has to sell the 200 first :: Selling before the issue would cause another problem.
W Every share the allottee already holds has to be in demat before in-principle approval is sought.
%=IPO/PRF/185
@3|1|T|A small sale by one hand
F Proposed allottee = A fund with 4 per cent ; Sold on the market = 1,000 shares, 70 trading days before the relevant date
Q Can it still be an allottee?
+ No. A sale of any size bars it
- Yes. 1,000 shares is too small to matter :: The rule has no small-sale exception.
- Yes. The sale was over 60 trading days ago :: The look-back is 90 trading days.
- No. No existing holder can be an allottee :: Holders can, if they haven't sold.
W Anyone who sold the company's shares in the 90 trading days before the relevant date can't be an allottee.
%icdr Regulation 180(1) :: five, where the issue size is greater than two hundred and fifty crore rupees:
@2|1|N|How many buyers does a QIP need?
F QIP size = ₹400 crore ; Allottees = Four unrelated funds ; Largest share = 35 per cent
Q Is this too few?
+ Yes. It needs at least five
- No. It needs at least two :: Two is enough up to ₹250 crore.
- No. No one has more than half :: That test is passed, but the number falls short.
- Yes. It needs at least ten :: Five is enough.
W Above ₹250 crore a QIP needs at least five allottees.
%icdr Regulation 180(2) :: Qualified institutional buyers belonging to the same group or who are under same control shall be deemed to be a single allottee.
@3|1|T|Five names, one family
F QIP size = ₹400 crore ; Allottees = Five funds ; Two of them = Under the same control
Q Is this enough?
+ No. They count as four
- Yes. Five separate funds have applied :: Funds under one control count once.
- Yes. Each fund has its own PAN :: The PAN isn't the test.
- No. They count as three :: The two count as one, so four in all.
W Buyers of the same group, or under the same control, are one allottee.
%icdr Regulation 179(1) :: shall not withdraw or revise downwards their bids after the closure of the issue.
@2|1|T|Second thoughts in a QIP
F QIP = Still open ; Fund's bid = ₹60 crore ; Wants = To cut it to ₹40 crore
Q Can it?
+ Yes. It may, until the issue closes
- No. An institution can never cut a bid :: That is so in an IPO, not in a QIP.
- No. It can only withdraw it in full :: Both are open until the close.
- Yes, even after the issue closes :: After the close it can't.
W In a QIP the bar on lowering or withdrawing starts when the issue closes. In an IPO, institutions can't lower at any stage.
%=IPO/QIP/179
@3|1|T|Selling QIP shares to a friend
F Shares = Allotted in a QIP four months ago ; Buyer = Another fund, price agreed ; Plan = Off-market transfer
Q Can the custodian process it?
+ No. For a year they can be sold only on an exchange
- Yes. QIP shares have no lock-in :: They can be sold, but only on the exchange.
- Yes. Both sides are institutions :: That doesn't matter.
- No. For a year they can't be sold at all :: They can, on an exchange.
W For one year from allotment, QIP shares can be sold only on a recognised stock exchange.
%=IPO/QIP/182
@3|1|T|A preferential issue is not a QIP
F Company = Closed a QIP last week ; Now plans = Another QIP next week
Q Is the gap too short?
+ Yes. Two weeks have to pass
- No. One week is enough :: The gap is two weeks.
- Yes. Six months have to pass :: That was the older rule.
- No. There is no gap between QIPs :: There is one.
W A second QIP has to wait until two weeks after the first.
%=IPO/RTS/197
@2|1|N|A rights issue of 25 days
F Rights issue opens = 1 June 2026 ; Closes = 25 June 2026
Q Is the period too long?
+ No. It can be up to 30 days
- No. It is above the minimum of 7 days :: There is a maximum too.
- Yes. It can't be over 15 days :: The maximum is 30.
- No. The company sets the period :: Only from 7 to 30 days.
W A rights issue stays open for at least 7 and at most 30 days.
%=IPO/RTS/196
@3|1|N|Three for every eight
F Client holds = 1,250 shares ; Ratio = 3 rights shares for every 8 held
Q How many can the client apply for by right?
+ 468
- 469 :: Fractions are rounded down, not up.
- 416 :: That is one for every three.
- 468, plus cash for the fraction :: The fraction is ignored.
W 1,250 x 3 / 8 is 468.75. The fraction is dropped.
%=IPO/RTS/193
@3|1|N|The last day to sell the entitlement
F Rights issue closes = Friday 26 June 2026 ; Holidays = Only weekends ; Client wants to sell on the exchange = Wednesday 24 June
Q Can the client sell it on the exchange that day?
+ No. Trading has to stop earlier than that
- Yes. It trades until the issue closes :: Trading ends at least three working days before.
- Yes. It trades until the day before :: The gap is three working days.
- No. Entitlements never trade on an exchange :: They do, in the early part of the issue.
W Trading in entitlements ends at least three working days before the issue closes. Off-market transfers are a separate matter.
%=IPO/RTS/174
@3|1|T|The holder with paper shares
F Holder = Got no application form ; Applies = On plain paper, with the money ; Later finds the form = And sends that too
Q What is the first application worth?
+ It was valid. Plain paper is allowed
- Nothing. Only the printed form counts :: Plain paper can be used.
- It was valid only if the company agreed :: No consent is needed.
- Nothing. Only online bids count :: Plain paper is allowed too.
W A holder who hasn't received the form may apply on plain paper with the money.
%=IPO/BNS/177
@2|1|C|The bonus that no longer suits
F Board = Announced a 1:1 bonus ; A month later = Profits fall, and the board wants to cancel
Q Can it cancel?
+ No. An announced bonus has to go ahead
- Yes, with the shareholders' approval :: Approval doesn't undo the bar.
- Yes, if the record date hasn't passed :: The bar starts at the announcement.
- No. It can only cut the ratio :: It can't step back from it.
W A bonus issue can't be withdrawn once it is announced.
%=IPO/SME/170
@2|1|T|The same cheque, two boards
F Anchor's bid = ₹6 crore ; Issue A = On the SME exchange ; Issue B = On the main board
Q Where is the bid large enough?
+ Only in issue A
- In both :: The main board needs ₹10 crore.
- Only in issue B :: It is the other way round.
- In neither :: The SME exchange needs only ₹2 crore.
W An anchor bids at least ₹2 crore on the SME exchange and ₹10 crore on the main board.
%=IPO/SME/165
@2|1|T|The same bid, two boards
F Bidder = Individual ; Bid = ₹1.5 lakh ; Issue A = On the SME exchange ; Issue B = On the main board
Q Where can the bid go in?
+ Only in issue B
- In both :: The SME exchange needs more than ₹2 lakh.
- Only in issue A :: It is the other way round.
- In neither :: ₹1.5 lakh is fine on the main board.
W SME issues take applications above ₹2 lakh. On the main board, ₹1.5 lakh is a normal retail bid.
%=IPO/ALC/147
@3|1|T|Nine hundred holders
F Allottees = 900 ; Issue A = On the main board ; Issue B = On the SME exchange
Q Which issue could go ahead with 900 allottees?
+ Only issue B
- Both of them :: The main board needs 1,000.
- Only issue A :: The SME exchange has the lower number.
- Neither of them :: The SME exchange needs only 200.
W The main board needs at least 1,000 prospective allottees and the SME exchange 200.
%=IPO/DOC/129
@3|1|N|Numbers that go stale
F Latest audited figures in the document = 31 December 2025 ; Issue opens = 10 July 2026
Q Are the figures too old?
+ Yes. They are over six months old
- No. They are under a year old :: The limit is six months.
- No. They were fresh when filed :: The test is at the opening of the issue.
- Yes. They have to be under three months old :: Six months is the limit.
W Audited figures can't be more than six months old when the issue opens.
%=IPO/ALC/151
@3|1|T|A promoter's gift
F Between the filing and the close of the issue = Promoter gives 50,000 shares to a relative ; Money = None changed hands
Q Is there anything to report?
+ Yes, to the exchanges, within 24 hours
- No. A gift isn't a trade :: Transactions by promoters in this period are reported.
- Yes, to SEBI, within seven days :: It goes to the exchanges, and faster.
- No. It is only for sales above 1 per cent :: There is no such threshold.
W Promoter group transactions between filing and closing are reported to the exchanges within 24 hours.
%=IPO/PHD/303
@3|2|T|The smallest anchor on the list
F Anchor's bid = ₹10 crore ; Exchange = Main board ; Allotment planned = ₹5 crore
Q Is either figure too small?
+ No. Both are right at the minimum
- Yes. The allotment has to be ₹10 crore :: ₹10 crore is for the bid. The allotment needs ₹5 crore.
- Yes. The bid has to be ₹15 crore :: The main board minimum is ₹10 crore.
- No. The main board sets no minimums :: It sets one for the bid and one for the allotment.
W On the main board an anchor bids at least ₹10 crore and is allotted at least ₹5 crore.
%=IPO/PHD/306
@3|1|T|A bigger anchor book
F Shares for QIBs = ₹400 crore ; Anchor book planned = ₹260 crore ; Anchors = All say yes
Q Is the anchor book too large?
+ Yes. It can be ₹240 crore at most
- Yes. It can be ₹200 crore at most :: The share is 60 per cent, not half.
- No. It can be ₹300 crore at most :: 60 per cent of ₹400 crore is ₹240 crore.
- No. The banker sets the size :: The rules set a limit.
W Up to 60 per cent of the QIB part can go to anchors. 60 per cent of ₹400 crore is ₹240 crore.
%=IPO/PHD/307
@2|2|T|Paid on Monday
F Anchor still owes = The extra ₹12 a share ; Issue closed = Wednesday ; Balance paid = The next Monday
Q Was the balance late?
+ Yes. It was due by Friday
- No. It had until the listing day :: The two days run from the close of the issue.
- No. It had five working days :: It had two days.
- Yes. It was due on Wednesday itself :: It had two days after the close.
W The anchor pays the balance within two days of the issue closing.
%=IPO/PHD/314
@2|2|T|One lot fewer
F Bidder = Individual ; Lot = 30 shares at ₹500, or ₹15,000 ; Bid = 13 lots
Q Is this a retail bid?
+ Yes. It comes to ₹1.95 lakh
- Yes. Any individual's bid is retail :: Only up to ₹2 lakh.
- No. Retail stops at ₹1 lakh :: It stops at ₹2 lakh.
- No. Retail is for one lot only :: A retail bidder can take more lots, within ₹2 lakh.
W 13 lots cost ₹1.95 lakh, within the retail limit of ₹2 lakh.
%=IPO/PHD/315
@2|0|T|Cut-off, filled in by an individual
F Bidder = Individual ; Bid = ₹1.9 lakh ; Price box = "Cut-off"
Q Is the price box all right?
+ Yes. A retail individual can use cut-off
- Yes. Any bidder can use cut-off here :: It is offered to retail individual investors.
- No. Every bid needs a price in rupees :: Retail individuals can bid at cut-off instead.
- No. Cut-off is only for institutions :: It is the other way round.
W Retail individual investors may bid at cut-off instead of naming a price.
%=IPO/PHD/316
@2|2|T|The desk that wants it all
F Bidder = Family trust ; Bid = ₹30 lakh ; Desk = Wants all ₹30 lakh blocked with the bid
Q Is the desk asking for too much?
+ No. Every applicant pays in full
- Yes. 10 per cent is enough at this stage :: The entire application money is payable.
- Yes. Only retail bidders pay in full :: All applicants do.
- No, but only as it is a trust :: The type of bidder makes no difference.
W The entire application money is payable as margin by every applicant.
%=IPO/PHD/317
@2|1|T|Small, new and registered
F Bidder = Alternative investment fund ; SEBI registration = Granted last week ; Size = Only ₹25 crore
Q Is it a QIB?
+ Yes. Registration with SEBI is enough
- Yes. Any fund is, registered or not :: It has to be registered with SEBI.
- No. It is too small :: The definition sets no size for these funds.
- No. It has to be registered for a year :: There is no waiting time.
W A mutual fund, venture capital fund, AIF or FVCI registered with SEBI is a QIB.
%=IPO/PHD/318
@3|1|T|Six days, fifty lakh
F Money blocked = ₹50 lakh ; Delay beyond the allowed time = 6 days ; Year = 365 days
Q About how much interest is due?
+ ₹12,300
- ₹8,200 :: That uses 10 per cent. The rate is 15 per cent.
- ₹7,50,000 :: That is interest for a whole year.
- ₹1,23,000 :: That is ten times too much.
W ₹50 lakh x 15 per cent x 6/365 is about ₹12,300.
%=IPO/PHD/319
@2|2|T|A week without holidays
F Issue closes = Monday ; Rest of the week = All working days ; Listing planned = Friday
Q Is Friday a day late?
+ Yes. The shares list by Thursday
- No. The limit is six working days :: That was the old limit. It is now three.
- No. The limit is four working days :: It is three working days after the close.
- Yes. The shares list by Wednesday :: Wednesday is T+2. The limit is T+3.
W T is Monday. Three working days later is Thursday.
%=IPO/PHD/320
@3|0|T|The same bids, all new shares
F Issue = Fresh shares only ; Offer for sale = None ; Bids = 82 per cent of the offer
Q Does it fail the minimum subscription test?
+ Yes. It needs 90 per cent
- No. 75 per cent is enough :: The minimum is 90 per cent.
- No. New shares are left out of the test :: A pure offer for sale is left out, not fresh shares.
- Yes. It needs 100 per cent :: 90 per cent of the offer is enough for this test.
W A fresh issue needs bids for at least 90 per cent of the offer.
%=IPO/PHD/323
@3|1|T|Four months in all
F Holder = FVCI ; Bought fully paid convertible preference shares = 1 February 2026 ; Turned into shares = 1 May 2026 ; IPO allotment = 1 June 2026
Q Are its shares still locked in after the IPO?
+ Yes, until 31 July 2026
- Yes, until 31 October 2026 :: That counts from the conversion. The earlier holding counts too.
- Yes, until 30 November 2026 :: That counts from the IPO. For an FVCI the six months run from its purchase.
- No. FVCIs never have a lock-in :: They need six months from the purchase.
W Six months run from the purchase on 1 February 2026, counting both securities.
%=IPO/PHD/326
@3|2|T|A larger pledge
F Shares after the issue = 10 crore ; Promoters hold = 2.6 crore ; Of these, pledged to a bank = 80 lakh
Q Are the promoters short of their 20 per cent?
+ Yes. Only 18 per cent can be counted
- Yes. They need 26 per cent free :: They need 20 per cent that can be counted.
- No. They hold 26 per cent :: Pledged shares can't be counted.
- No, if the bank gives a letter :: Shares pledged with a creditor stay out.
W Take off the 80 lakh pledged: 1.8 crore of 10 crore is 18 per cent.
%=IPO/PHD/327
@3|1|T|The pledge that went bad
F Shares = Locked in and pledged to a bank ; Borrower = Didn't repay, so the bank took the shares ; Lock-in left = Four months
Q Can the bank sell them now?
+ No. The lock-in still runs
- No. A bank can never sell them :: It can once the lock-in is over.
- Yes. Taking the shares ends the lock-in :: The lock-in goes on after the pledge is invoked.
- Yes, if it only recovers the loan :: The lock-in has no such exception.
W After a pledge is invoked the lock-in continues, and the new holder can't transfer the shares until it ends.
%=IPO/PHD/328
@3|2|T|The buyer who wants out
F Buyer = Holds locked-in shares of its own ; Bought = More locked-in shares, three months left ; Plan = Sell those next week
Q Has the lock-in on the bought shares ended?
+ No. The remaining three months move with them
- No. It starts again for six months :: Only the remaining time carries over.
- Yes. A transfer ends the lock-in :: It continues with the buyer.
- Yes, as the buyer isn't a promoter :: The rest of the lock-in still applies.
W Locked-in shares can move to another holder of locked-in shares, and the rest of the lock-in moves with them.
%=IPO/PHD/331
@2|1|T|Thirteen months
F Offer for sale by = An early investor ; Fully paid shares bought = 1 June 2025 ; Draft offer document filed = 1 July 2026
Q Has the investor held them long enough?
+ Yes. It is over a year before the filing
- Yes. Six months would be enough :: The rule asks for one year.
- No. It takes two years before the filing :: The rule asks for one year.
- No. It takes 18 months before the filing :: The rule asks for one year.
W Shares in an offer for sale must be held for at least one year before the draft offer document is filed.
%=IPO/PHD/332
@2|1|T|Five rupees more
F Floor = ₹250 ; Cap = ₹305 ; Banker = "It is only a little over"
Q Is the cap too high?
+ Yes. It can be ₹300 at most
- Yes. It can be ₹275 at most :: The limit is 120 per cent of the floor, not 110.
- No. It can be ₹312 at most :: That is about 125 per cent. The limit is 120.
- No. A small excess is allowed :: There is no margin above 120 per cent.
W The cap may be up to 120 per cent of the floor. 120 per cent of ₹250 is ₹300.
%=IPO/PHD/333
@3|1|T|Just wide enough
F Floor = ₹400 ; Cap = ₹420 ; Question from the board = "Do we have to widen it?"
Q Is the band too narrow?
+ No. ₹420 is right at the minimum
- No. Any width is fine :: The cap has to be at least 105 per cent of the floor.
- Yes. The cap has to be at least ₹440 :: That is 110 per cent. The minimum is 105.
- Yes. The cap has to be at least ₹480 :: That is 120 per cent, the most it can be.
W The cap must be at least 105 per cent of the floor. 105 per cent of ₹400 is ₹420.
%=IPO/PHD/334
@3|1|T|Two more days
F Closing day in the document = Wednesday ; Band revised = Tuesday ; New closing day = Friday ; Holidays = Only weekends
Q Is the extension too short?
+ Yes. It has to run to Monday at least
- Yes. It has to run to Wednesday at least :: Three working days are added, not five.
- No. One working day would be enough :: That is for strikes and similar trouble, not a new price band.
- No. The issuer can choose any day :: A revised band adds at least three working days.
W A revised band adds at least three working days: Thursday, Friday and Monday.
%=IPO/PHD/335
@2|1|T|Ninety rupees off
F Issue price = ₹800 ; Retail price planned = ₹710 ; Reason = "Small investors deserve a good deal"
Q Is the discount too big?
+ Yes. The price can't go below ₹720
- Yes. The price can't go below ₹760 :: The limit is 10 per cent, not 5.
- No. The price can go down to ₹680 :: That is 15 per cent off. The limit is 10.
- No. The company can choose any discount :: The rules limit it to 10 per cent.
W 10 per cent off ₹800 is ₹720, so ₹710 is too low.
%=IPO/PHD/336
@3|2|T|One lakh over the line
F Issue = Main board, book built, ₹1,000 crore ; Non-institutional part = ₹150 crore ; Bidder's application = ₹11 lakh
Q Which part does this bid compete in?
+ The ₹100 crore for bids above ₹10 lakh
- The ₹50 crore for bids up to ₹10 lakh :: The bid is over ₹10 lakh.
- The whole ₹150 crore :: The part is split in two at ₹10 lakh.
- The QIB part :: The size of a bid doesn't make a QIB.
W One-third is for bids above ₹2 lakh and up to ₹10 lakh. Two-thirds is for bids above ₹10 lakh.
%=IPO/PHD/337
@3|2|T|Eighty crore for retail
F Company = No profit record, so it uses the QIB-heavy route ; Net offer = ₹800 crore ; Retail quota planned = ₹80 crore
Q Is the retail quota too large?
+ No. It is right at the limit
- No. Retail could have ₹280 crore :: That is 35 per cent, for companies on the usual route.
- Yes. It can be ₹40 crore at most :: The limit is 10 per cent, not 5.
- Yes. Retail gets nothing on this route :: It can get up to 10 per cent.
W On this route not more than 10 per cent goes to retail. 10 per cent of ₹800 crore is ₹80 crore.
%=IPO/PHD/338
@3|2|T|More lots than bidders
F Retail shares = 30 lakh ; Lot = 30 shares ; Retail bidders = 80,000, all with valid bids
Q Can a retail bidder end up with nothing?
+ No. There is a lot for each of them
- No. Retail bidders always get a lot :: Only as far as the shares go round.
- Yes. A draw picks the winners :: A draw is needed when there are fewer lots than bidders.
- Yes. The smallest bids drop out :: Every retail bidder gets at least a lot when there are enough.
W 30 lakh shares make 1 lakh lots, more than the 80,000 bidders. Each gets at least one lot.
%=IPO/PHD/339
@2|1|T|A smaller green shoe
F Issue = 2 crore shares ; Over-allotment planned = 28 lakh shares ; Banker = "Do we have to cut it?"
Q Is the over-allotment over the limit?
+ No. It can be 30 lakh at most
- No. It can be 40 lakh at most :: That is 20 per cent. The limit is 15.
- Yes. It can be 20 lakh at most :: That is 10 per cent. The limit is 15.
- Yes. It can be 10 lakh at most :: That is 5 per cent. The limit is 15.
W 15 per cent of 2 crore is 30 lakh shares.
%=IPO/PHD/340
@3|1|T|Still buying on day 24
F Trading permission = 1 June 2026 ; Stabilising agent = Bought shares on 24 June 2026 ; Junior = "Isn't that too late?"
Q Was the purchase too late?
+ No. The window is up to 30 days
- No. The window is up to 60 days :: It is up to 30 days.
- Yes. The window is up to 15 days :: It is up to 30 days.
- Yes. The agent buys only on listing day :: Stabilising can go on after that day.
W Stabilising can run for up to 30 days from trading permission. 24 June is inside it.
%=IPO/PHD/341
@3|1|T|Over the weekend
F Stabilisation period ended = Thursday ; Agent returns the borrowed shares = The following Monday ; Holidays = Only weekends
Q Is Monday past the last date?
+ No. It is the second working day
- No. The agent has five working days :: It has two working days at the most.
- Yes. The last date was Friday :: Friday is the first working day. Two are allowed.
- Yes. The last date was Saturday :: Working days are counted, and Saturday isn't one here.
W Borrowed shares go back at once, and at the latest two working days after the period ends.
%=IPO/PHD/342
@2|1|T|UPI at six lakh
F Bidder = Individual ; Bid = ₹6 lakh ; Payment = UPI mandate
Q Can UPI be used?
+ No. UPI stops at ₹5 lakh
- No. UPI stops at ₹2 lakh :: The limit for IPO bids is ₹5 lakh.
- Yes. An individual can use it for any amount :: The limit applies to individuals too.
- Yes. UPI stops at ₹10 lakh :: The limit is ₹5 lakh.
W UPI can be used for IPO bids of up to ₹5 lakh.
%=IPO/PHD/343
@2|1|T|Dad sends the money first
F Bidder = Daughter, own PAN and demat account ; Father = Transfers ₹1 lakh to her on Monday ; Blocked on Tuesday = In her own bank account
Q Is this a third-party bid?
+ No. The account used is hers
- No. A family member's account can be used :: It can't. Here the account is her own.
- Yes. The money came from her father :: The rule looks at whose account the bid is made from.
- Yes, unless he signs a letter :: No letter is needed. The account is hers.
W The rule is about bids made from someone else's bank account or UPI. Here it is the bidder's own.
%=IPO/PHD/350
@3|2|T|Nine months on
F Instrument = Unlisted warrants, preferential ; Allotted = 1 July 2026 ; Outside investor wants to transfer them = 1 April 2027
Q Are the warrants still locked in?
+ Yes, until 30 June 2027
- Yes, until 31 December 2027 :: That is 18 months. The lock-in is one year.
- No. Six months are over :: Six months is for shares. Unlisted warrants have one year.
- No. Warrants have no lock-in :: Unlisted ones are locked in for a year.
W Unlisted convertibles and warrants are locked in for one year from allotment.
%=IPO/PHD/351
@2|1|T|A year and a half
F Issue = Preferential warrants of a listed company ; Term = 18 months from allotment ; Lawyer = "Shorten it to a year"
Q Is the term too long?
+ No. 18 months is the most allowed
- No. Up to 60 months is allowed :: That is for convertibles sold in a QIP.
- Yes. It has to be 12 months or less :: Up to 18 months is allowed.
- Yes. It has to be 6 months or less :: Up to 18 months is allowed.
W Convertibles from a preferential issue can run for up to 18 months.
%=IPO/PHD/352
@3|1|T|A longer QIP bond
F Issue = Qualified institutions placement of convertible bonds ; Term = Six years ; Buyers = All agree
Q Is the term too long?
+ Yes. It can run for up to 60 months
- Yes. It can run for up to 18 months :: That is for a preferential issue.
- No. It can run for up to 120 months :: The limit is 60 months.
- No. The buyers can agree to any term :: The limit applies whatever they agree.
W Convertibles sold in a QIP can run for up to 60 months. Six years is 72.
%=IPO/PHD/353
@2|1|T|The certificates are gone
F Allottee = Wants new shares in a preferential issue ; Held on paper until last month = 200 shares, now in demat ; In-principle approval = Not yet asked for
Q Do the old paper shares still stand in the way?
+ No. All it holds is in demat now
- No. Old holdings are never checked :: They all have to be in demat.
- Yes. They have to be in demat for a year :: The rule sets no such time.
- Yes. Anyone who held paper shares is out :: Only shares still on paper are a problem.
W Every share the allottee already holds has to be in demat before in-principle approval is sought.
%=IPO/PHD/354
@3|1|T|A sale from long ago
F Proposed allottee = A fund with 4 per cent ; Last sale = 100 trading days before the relevant date ; Since then = No sale or transfer
Q Does the old sale bar it?
+ No. The bar looks back 90 trading days
- No. The bar looks back 60 trading days :: It looks back 90. The sale is still older than that.
- Yes. The bar looks back a full year :: It looks back 90 trading days.
- Yes. A seller can never be an allottee :: The bar covers only recent sales.
W The bar is on anyone who sold in the 90 trading days before the relevant date. This sale is older.
%=IPO/PHD/355
@2|0|T|Two buyers, half each
F QIP size = ₹200 crore ; Allottees = Two unrelated funds ; Each gets = 50 per cent
Q Are two buyers too few?
+ No. Two are enough at this size
- No. Even one would be enough :: The minimum is two.
- Yes. It needs at least five :: That is above ₹250 crore.
- Yes. It needs at least three :: Up to ₹250 crore the minimum is two.
W Up to ₹250 crore a QIP needs at least two allottees, and none can get more than half.
%=IPO/PHD/356
@3|1|T|Six names, two related
F QIP size = ₹400 crore ; Allottees = Six funds ; Two of them = Under the same control
Q Are there enough buyers?
+ Yes. They count as five
- Yes. They count as six :: The two related funds count as one.
- No. They count as four :: Only two are related, so one name is lost.
- No. It needs at least ten :: Above ₹250 crore it needs five.
W Buyers under the same control are one allottee. Above ₹250 crore five are needed.
%=IPO/PHD/357
@2|0|T|Second thoughts, too late
F QIP = Closed yesterday ; Fund's bid = ₹60 crore ; Wants = To cut it to ₹40 crore
Q Can it?
+ No. The issue has closed
- No. A QIP bid can never be cut :: It can be, until the issue closes.
- Yes, until the shares are allotted :: The bar starts when the issue closes.
- Yes, if it cuts by less than half :: No cut is allowed after the close.
W In a QIP bids can't be withdrawn or lowered after the issue closes.
%=IPO/PHD/358
@3|0|T|Thirteen months after the QIP
F Shares = Allotted in a QIP 13 months ago ; Buyer = Another fund, price agreed ; Plan = Off-market transfer
Q Is the QIP limit on off-market sales over?
+ Yes. It lasts one year
- Yes. It lasts six months :: It lasts one year from allotment.
- No. It lasts two years :: It lasts one year from allotment.
- No. QIP shares are always sold on an exchange :: Only during the first year.
W For one year from allotment, QIP shares can be sold only on a recognised stock exchange.
%=IPO/PHD/359
@3|1|T|Three weeks later
F Company = Did a QIP on 1 June ; Next QIP planned = 22 June ; Banker = "Isn't that too soon?"
Q Is it too soon?
+ No. Two weeks have passed
- No. No gap is needed between QIPs :: Two weeks have to pass.
- Yes. Three months have to pass :: The gap is two weeks.
- Yes. Six months have to pass :: The gap is now two weeks.
W A second QIP has to wait until two weeks after the first.
%=IPO/PHD/360
@2|1|T|A quick rights issue
F Rights issue opens = 1 June 2026 ; Closes = 5 June 2026 ; Company = "Everyone knows about it already"
Q Is the period too short?
+ Yes. It needs at least 7 days
- Yes. It needs at least 15 days :: The minimum is 7 days.
- No. It needs at least 3 days :: The minimum for a rights issue is 7 days.
- No. The company can choose the period :: It has to be between 7 and 30 days.
W A rights issue stays open for at least 7 and at most 30 days.
%=IPO/PHD/361
@3|0|T|Ten shares
F Client holds = 10 shares ; Ratio = 3 rights shares for every 8 held
Q How many can the client apply for by right?
+ 3
- 4 :: The fraction is dropped, not rounded up.
- 3, plus cash for the fraction :: The fraction is ignored.
- None, as 10 isn't a multiple of 8 :: The entitlement is worked out and rounded down.
W 10 x 3 / 8 is 3.75. The fraction is dropped.
%=IPO/PHD/362
@3|2|T|A week before the close
F Rights issue closes = Friday 26 June 2026 ; Holidays = Only weekends ; Client wants to sell on the exchange = Friday 19 June
Q Can the rights entitlement still trade that day?
+ Yes. Trading stops three working days before the close
- Yes. Trading goes on until the issue closes on 26 June :: It has to stop at least three working days earlier.
- No. Trading stops ten working days before the close :: It is three working days.
- No. Entitlements are only transferred off-market :: They trade on the exchange too.
W Trading in entitlements ends at least three working days before the issue closes. 19 June is five working days before.
%=IPO/PHD/363
@3|2|T|Plain paper, no money
F Holder = Got no application form ; Applies = On plain paper, with all the details ; Money = "I'll send it next week"
Q Is this a good application?
+ No. The money has to come with it
- No. Plain paper is never accepted :: It is, for holders who didn't get the form.
- Yes. The money can follow within a week :: It comes along with the application.
- Yes, if the holder is in the register :: The money is needed as well.
W A holder who hasn't received the form may apply on plain paper along with the money.
%=IPO/PHD/365
@2|0|T|Too small for an anchor?
F Anchor's bid = ₹1.5 crore ; Exchange = SME ; Banker = "The ₹10 crore rule is only for the main board"
Q Is the bid too small?
+ Yes. It has to be ₹2 crore or more
- Yes. It has to be ₹10 crore or more :: That is for the main board.
- No. It has to be ₹1 crore or more :: The SME minimum is ₹2 crore.
- No. The SME exchange has no minimum :: It has one: ₹2 crore.
W An anchor bids at least ₹2 crore on the SME exchange and ₹10 crore on the main board.
%=IPO/PHD/366
@2|1|T|Two lots on the SME exchange
F Bidder = Individual ; Bid = Two lots, ₹2.4 lakh ; Issue = On the SME exchange
Q Is the bid large enough?
+ Yes. It is above ₹2 lakh
- Yes. The SME exchange takes any size :: It takes bids above ₹2 lakh.
- No. It has to be above ₹5 lakh :: The line is ₹2 lakh.
- No. It has to be above ₹10 lakh :: The line is ₹2 lakh.
W On the SME exchange a bid is for at least two lots and above ₹2 lakh.
%=IPO/PHD/367
@3|1|T|Just over a thousand
F Exchange = Main board ; Prospective allottees = 1,050 ; Lawyer = "That is far too few"
Q Does the number of allottees stop the issue?
+ No. It needs at least 1,000
- No. It needs at least 200 :: That is for the SME exchange.
- Yes. It needs at least 1,500 :: The minimum is 1,000.
- Yes. It needs at least 2,000 :: The minimum is 1,000.
W On the main board no allotment is made if there are fewer than 1,000 prospective allottees.
%=IPO/PHD/368
@3|0|T|Newer numbers
F Latest audited figures in the document = 31 March 2026 ; Issue opens = 10 September 2026 ; Junior = "They are almost half a year old"
Q Are the figures too old?
+ No. They can be up to six months old
- No. They can be up to a year old :: The limit is six months.
- Yes. They can be up to three months old :: The limit is six months.
- Yes. They can be up to 135 days old :: This rule says six months.
W Audited figures can't be more than six months old when the issue opens. These are just over five.
%=IPO/PHD/369
@3|0|T|A gift before the filing
F Gift = Promoter gave 50,000 shares to a relative ; Date = A month before the draft offer document was filed ; Desk = "Report it within 24 hours"
Q Does the 24-hour report cover this gift?
+ No. The rule starts with the filing
- No. A gift isn't a transaction in securities :: A gift counts, if it falls in the period.
- Yes. The rule covers the year before too :: It covers the time from the filing to the close.
- Yes. Every promoter gift is reported :: Only those from the filing to the close come under this rule.
W The 24-hour report covers promoter transactions between the filing and the close of the issue.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "IPO", "IPO/PHD", 301)
