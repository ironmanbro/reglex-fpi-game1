"""More IPO cases (chapter IPO), December 2026, from the SEBI ICDR Regulations 2018 and the SEBI ICDR Master Circular of 9 February 2026.
They also cover what follows an IPO: rights, bonus, preferential issues and QIPs. Card format: see cards.py. Quotes are verbatim;
tools/check_quotes.py ipo_more DIR compares them."""
import os, runpy
T = """
@IPO/ELG/101 | 2 | 0 | The barred director
F Director = Also sits on a second company that SEBI has barred today ; Issuer = Clean record ; Filing = Draft offer document next week
Q Can the issuer file for its IPO?
+ No. The other company's bar counts
- Yes. The issuer itself is clean :: The rule looks at the directors' other companies too.
- Yes, if the director owns no shares :: Being a director is enough.
- Yes, with a disclosure :: Disclosure doesn't cure it.
W An issuer can't make an IPO if its promoter or director is a promoter or director of another company that SEBI has barred.
S Regulation 5(1)(b) :: is a promoter or director of any other company which is debarred from accessing the capital market by the Board.
@IPO/ELG/102 | 2 | 1 | The bar that ended
F Promoter = Barred by SEBI until March 2026 ; Bar now = Over ; Draft offer document = Filed in November 2026
Q Does the old bar stop the IPO?
+ No. It was over before the filing
- Yes. A past bar always counts :: Bars that are over are left out.
- Yes, for three years after it ends :: No such waiting time applies.
- No, but only if SEBI writes a letter :: No letter is asked for.
W The ban on barred persons doesn't apply once the bar is over on the day the draft is filed.
S Regulation 5, Explanation :: the period of debarment is already over as on the date of filing of the draft offer document with the Board.
@IPO/ELG/103 | 1 | 0 | A fugitive on the board
F Director = Declared a fugitive economic offender ; Company = Profitable for ten years ; Plan = Main board IPO
Q Can the IPO go ahead?
+ No. One such director blocks it
- Yes. The company is profitable :: Profit doesn't matter here.
- Yes, if the director isn't a promoter :: Directors count as well as promoters.
- Yes, through book building only :: The issue method doesn't help.
W An issuer can't make an IPO if any promoter or director is a fugitive economic offender.
S Regulation 5(1)(d) :: if any of its promoters or directors is a fugitive economic offender.
@IPO/ELG/104 | 3 | 0 | Warrants still open
F Private investor holds = Warrants to buy shares later ; Employee options = None ; Filing = Draft offer document today
Q Is the open warrant a problem for the IPO?
+ Yes. Open share rights bar it
- No. Warrants are only an option :: An option to receive shares is exactly what is caught.
- No, if they are disclosed :: Disclosure isn't enough.
- Yes, but only for employees' options :: Employee options are the exception, not the target.
W With a few exceptions, such as employee stock options, no one may hold an outstanding right to receive the issuer's shares.
S Regulation 5(2) :: any other right which would entitle any person with any option to receive equity shares of the issuer:
@IPO/ELG/105 | 2 | 0 | Three years of assets
F Net tangible assets = ₹5 crore, ₹4 crore and ₹2.5 crore in the last three years ; Profit test = Met ; Net worth test = Met
Q Does it pass the profit-route asset test?
+ No. Each year needs ₹3 crore
- Yes. The average is above ₹3 crore :: The test is for each year, not the average.
- Yes. The latest year decides :: All three years count.
- No. Each year needs ₹15 crore :: That figure is for average operating profit.
W On this route net tangible assets must be at least ₹3 crore in each of the three preceding full years.
S Regulation 6(1)(a) :: it has net tangible assets of at least three crore rupees, calculated on a restated and consolidated basis, in each of the preceding three full years
@IPO/ELG/106 | 2 | 0 | Good average, one bad year
F Operating profit = ₹30 crore, ₹25 crore and a loss of ₹2 crore ; Average = About ₹17.7 crore ; Route = Regulation 6(1)
Q Does it pass the profit test?
+ No. Every year needs a profit
- Yes. The average is above ₹15 crore :: The loss year still fails the test.
- Yes, if the loss was in the first year :: The order of the years doesn't matter.
- No. The average must be ₹20 crore :: The average needed is ₹15 crore.
W The average must be at least ₹15 crore, and there must be an operating profit in each of the three years.
S Regulation 6(1)(b) :: with operating profit in each of these preceding three years;
@IPO/ELG/107 | 2 | 0 | No profits yet
F Issuer = A technology company with losses ; Profit test = Not met ; Banker = "Then no main board IPO"
Q Is the banker right?
+ No. Another route needs 75% for QIBs
- Yes. Profit is a must :: There is a second route.
- No. It can use a fixed price issue :: The second route needs book building.
- No. SEBI can waive the test for a fee :: The rules offer a route, not a paid waiver.
W A company that fails the profit test can use book building if at least 75 per cent of the net offer goes to QIBs.
S Regulation 6(2) :: the issuer undertakes to allot at least seventy five per cent. of the net offer to qualified institutional buyers
@IPO/ELG/108 | 3 | 1 | The QIBs didn't come
F Route = Regulation 6(2), no profit record ; Allotted to QIBs = 60% of the net offer ; Retail = Heavily oversubscribed
Q Can retail investors take the gap?
+ No. The full money must be refunded
- Yes. Retail demand is strong :: The QIB portion can't move to others here.
- Yes, up to half the gap :: No part of it can move.
- No. The date is just extended until QIBs come :: The rule asks for a refund.
W On this route the issuer undertakes to refund the full subscription money if it can't allot 75 per cent to QIBs.
S Regulation 6(2) :: to refund the full subscription money if it fails to do so.
@IPO/ELG/109 | 2 | 0 | A new name
F Name changed = Eight months ago, to "Nova Solar" ; Last full year's revenue = 30% from solar, 70% from textiles ; Route = Regulation 6(1)
Q Does the name change cause a problem?
+ Yes. Half the revenue must be solar
- No. A name is the company's choice :: A recent change brings a revenue test.
- No. The change is over six months old :: The test looks back one year.
- Yes. No name change is allowed for five years :: Only the last year matters.
W If the name changed in the last year, at least 50 per cent of the last full year's revenue must come from the activity in the new name.
S Regulation 6(1)(d) :: has been earned by it from the activity indicated by its new name.
@IPO/ELG/110 | 2 | 0 | Paper shares before the filing
F Holder = A key manager with 5,000 shares on paper ; Draft offer document = Goes in tomorrow ; Promoters' shares = All in demat
Q Can the draft be filed?
+ No. These must be in demat too
- Yes. Only promoters' shares matter :: The list was widened in 2025.
- Yes, if they go to demat before listing :: They must be in demat before the filing.
- Yes. 5,000 shares is too few to count :: There is no small-holding exception.
W Promoters, directors, key managers, QIBs, employees and others must hold their shares in demat before the draft is filed.
S Regulation 7(1)(c) :: are in the dematerialised form prior to the filing of the draft offer document;
@IPO/ELG/111 | 1 | 1 | Shares half paid
F Existing shares = Some are only partly paid ; IPO = Planned this quarter ; Company secretary = "We can clean that up after listing"
Q Is that plan allowed?
+ No. They must be paid up or forfeited first
- Yes. The new shares are fully paid :: The rule is about the existing shares.
- Yes, with a note in the prospectus :: A note isn't enough.
- No. They must all be bought back :: Payment or forfeiture settles it.
W Before an IPO, all existing partly paid shares must be fully paid up or forfeited.
S Regulation 7(1)(d) :: all its existing partly paid-up equity shares have either been fully paid-up or have been forfeited;
@IPO/ELG/112 | 3 | 1 | For general purposes
F Issue = ₹400 crore ; "General corporate purposes" = ₹120 crore ; Rest = A new plant
Q Is the general purposes amount allowed?
+ No. The most is ₹100 crore
- Yes. The limit is half the issue :: The limit is a quarter.
- Yes. It only needs to be disclosed :: There is a hard limit too.
- No. General purposes aren't allowed at all :: They are, up to 25 per cent.
W General corporate purposes can't be more than 25 per cent of the amount raised.
S Regulation 7(2) :: shall not exceed twenty five per cent. of the amount being raised by the issuer.
@IPO/OFS/113 | 2 | 1 | Bought in June, sold in the IPO
F Seller = A fund that bought ordinary shares in June 2026 ; Draft offer document = Filed in December 2026 ; Plan = Sell them in the offer for sale
Q Can the fund sell these shares in the offer?
+ No. It needs a year's holding
- Yes. Six months is enough :: The holding period is one year.
- Yes, if they are fully paid :: They must be fully paid and held for a year.
- No. Funds can't sell in an IPO :: They can, after one year's holding.
W Shares in an offer for sale must be fully paid and held for at least one year before the draft is filed.
S Regulation 8 :: which have been held by the sellers for a period of at least one year prior to the filing of the draft offer document:
@IPO/OFS/114 | 3 | 2 | The preference shares count
F Fund bought = Fully paid compulsorily convertible preference shares ; Held for = 10 months, then converted ; Shares held since = 4 months, when the draft is filed
Q Do the shares meet the one-year test for the offer for sale?
+ Yes. Both holding periods are added
- No. Only the four months count :: The time in convertible form counts too.
- No. Only the ten months count :: Both periods count.
- Yes. Converted shares have no holding test :: The test applies, on the combined period.
W For fully paid compulsorily convertible securities, the time before and after conversion is added together.
S Regulation 8, proviso :: as well as that of resultant equity shares together shall be considered for the purpose of calculation of one year period
@IPO/OFS/115 | 3 | 0 | How much can a big holder sell?
F Issuer's route = Regulation 6(2), no profit record ; Seller holds = 24% before the issue ; Wants to sell = All of it
Q Can it sell everything in the offer?
+ No. It can sell half of its stake
- Yes. An offer for sale has no limit :: On this route there is one.
- No. It can sell 10% of the company :: That limit is for holders below 20 per cent.
- No. It can't sell anything :: It can sell up to half.
W On this route a holder of more than 20 per cent can sell no more than half of its pre-issue holding.
S Regulation 8A(a) :: shall not exceed more than fifty per cent of their pre-issue shareholding on fully diluted basis;
@IPO/OFS/116 | 3 | 0 | The smaller seller
F Issuer's route = Regulation 6(2), no profit record ; Seller holds = 14% before the issue ; Wants to sell = 12% of the company
Q Is that within the limit?
+ No. It can sell 10% of the company
- Yes. Small holders can sell it all :: They have a limit too.
- No. It can sell 7%, half its stake :: The half limit is for holders above 20 per cent.
- Yes, if it is a registered fund :: The type of seller doesn't matter.
W On this route a holder of less than 20 per cent can sell shares equal to at most 10 per cent of the pre-issue capital.
S Regulation 8A(b) :: shall not exceed more than ten per cent of pre-issue shareholding of the issuer on fully diluted basis;
@IPO/PRO/117 | 2 | 0 | The founders are thin on shares
F Promoters after the issue = 15% ; An AIF offers = 5% to fill the gap ; Banker = "Only promoters can do that"
Q Can the AIF fill the gap?
+ Yes. It may add up to 10%
- No. Only promoters can contribute :: Several kinds of investors may help.
- Yes, up to the full 20% :: The most is 10 per cent.
- Yes, but it then becomes a promoter :: It isn't named as a promoter.
W Promoters must hold 20 per cent after the issue. AIFs, FVCIs, banks, insurers and some others can fill a gap of up to 10 per cent.
S Regulation 14(1), proviso :: subject to a maximum of ten per cent. of the post-issue capital without being identified as promoter(s).
@IPO/PRO/118 | 3 | 0 | A company with no promoter
F Issuer = Run by professionals, no identifiable promoter ; Shareholders = 40 funds ; Banker = "Someone must hold the 20%"
Q Is the banker right?
+ No. The rule doesn't apply here
- Yes. The largest fund must hold it :: No fund has to step in.
- Yes. The directors must hold it :: The rule isn't moved to directors.
- No. The figure drops to 10% :: It falls away entirely.
W The minimum promoters' contribution isn't needed when the issuer has no identifiable promoter.
S Regulation 14(1), second proviso :: shall not apply in case an issuer does not have any identifiable promoter.
@IPO/PRO/119 | 2 | 0 | Pledged shares in the 20%
F Promoter's shares = 22% after the issue ; Of these = 6% are pledged with a lender ; Banker counts = All 22%
Q Can all 22% count towards the minimum?
+ No. Pledged shares don't count
- Yes. The promoter still owns them :: Ownership isn't enough. Pledged shares don't count.
- Yes, if the lender agrees :: Consent doesn't change it.
- No. None of the 22% counts now :: Only the pledged part is left out.
W Shares pledged with a creditor can't be counted in the minimum promoters' contribution.
S Regulation 15(1)(d) :: specified securities pledged with any creditor.
@IPO/PRO/120 | 1 | 0 | One day before
F Issue opens = Wednesday ; Promoters still have to bring in = Part of their contribution ; Promoter = "I'll pay on Wednesday morning"
Q Is that in time?
+ No. It is due a day earlier
- Yes. The opening day is fine :: It must be in place a day earlier.
- Yes. It is due by the closing day :: It is due before the opening.
- No. It was due a month ago :: One day before the opening is the limit.
W Promoters must meet their contribution at least one day before the issue opens.
S Regulation 14(3) :: at least one day prior to the date of opening of the issue.
@IPO/LCK/121 | 2 | 0 | How long are the promoters tied in?
F Shares = The promoters' minimum 20% ; Issue money = Mostly to repay working capital loans ; Allotment = 1 July 2026
Q Until when are these shares locked in?
+ 18 months from allotment
- 6 months from allotment :: That is for what they hold above the minimum.
- 1 year from allotment :: That applies to the excess when the money goes mostly into capital spending.
- 3 years from allotment :: That needs most of the money to go into capital spending.
W The minimum contribution is locked in for 18 months, or three years if most of the money goes into capital expenditure.
S Regulation 16(1)(a) :: eighteen months from the date of allotment in the initial public offer
@IPO/LCK/122 | 3 | 1 | Building a plant
F Shares = The promoters' minimum 20% ; Issue money = 80% goes into a new plant ; Desk = "18 months, then free"
Q Is the desk right?
+ No. This lock-in is three years
- Yes. It is always 18 months :: Capital spending makes it longer.
- No. It is six months :: That is for shares above the minimum.
- No. It lasts until the plant opens :: The clock runs from allotment.
W If most of the fresh money is for capital expenditure, the lock-in on the minimum contribution is three years.
S Regulation 16(1)(a), proviso :: then the lock-in period shall be three years from the date of allotment in the initial public offer.
@IPO/LCK/123 | 2 | 0 | Above the 20%
F Promoters hold after the issue = 55% ; Minimum contribution = 20% ; Issue money = Not mainly for capital spending
Q How long is the extra 35% locked in?
+ Six months from allotment
- Not at all :: The excess is locked in too.
- 18 months from allotment :: That is for the 20 per cent.
- One year from allotment :: That needs capital spending as the main use.
W What promoters hold above the minimum is locked in for six months, or one year if the money is mostly for capital expenditure.
S Regulation 16(1)(b) :: holding in excess of minimum promoters’ contribution shall be locked-in for a period of
@IPO/LCK/124 | 2 | 0 | Shares from an option scheme
F Holder = A former employee ; Shares came from = The company's option scheme, before the IPO ; Scheme = Fully disclosed in the offer document
Q Are these shares under the six-month IPO lock-in?
+ No. Option shares are let off
- Yes. All pre-issue shares are locked :: Employee scheme shares are an exception.
- Yes. The person has left the company :: Former employees are covered as well.
- No, if under 1,000 shares :: The number doesn't matter.
W Shares from a disclosed employee option or purchase scheme are outside the six-month lock-in. Any lock-in in the scheme's own rules still applies.
S Regulation 17(1)(a) :: equity shares allotted to employees, whether currently an employee or not, under an employee stock option
@IPO/LCK/125 | 3 | 0 | The lock-in the system can't create
F Shares = Pre-issue shares that can't be locked in the system ; Depository gets = The issuer's instruction ; Clerk = "Then they stay free"
Q What should the depository do?
+ Record them as "non-transferable"
- Leave them free :: The lock-in must still work.
- Send them back to paper :: They stay in demat.
- Move them to the registrar's account :: No change of holder is asked for.
W Since March 2026, where a lock-in can't be created, the depositories mark the shares as non-transferable for that period.
S Regulation 17(2) :: record such securities as “non-transferable” for the duration of the applicable lock-in period.
@IPO/LCK/126 | 2 | 1 | Selling to another locked-in holder
F Seller = A fund whose pre-issue shares are locked in ; Buyer = Another fund that also holds locked-in shares ; Months left = Four
Q Can the transfer take place?
+ Yes. The lock-in moves too
- No. Locked-in shares can never move :: They may go to another locked-in holder.
- Yes, and the buyer gets them free :: The rest of the lock-in still applies.
- Yes, with a fresh six months :: Only the remaining period carries over.
W Locked-in shares of other holders may go to someone who also holds locked-in shares. The buyer waits out the rest.
S Regulation 22 :: may be transferred to any other person holding the specified securities which are locked-in
@IPO/LCK/127 | 3 | 1 | Lent for the green shoe
F Promoter lends = Locked-in shares to the stabilising agent ; Returned after = 30 days ; Desk = "The lock-in is over once they were lent"
Q Is the desk right?
+ No. The rest runs on return
- Yes. Lending ends the lock-in :: It is only paused.
- No. Locked-in shares can't be lent :: They can be, for the green shoe.
- No. A new full lock-in starts :: Only the remaining period applies.
W The lock-in is lifted while the shares are with the stabilising agent. The remaining period applies after they return.
S Regulation 18, proviso :: shall be locked-in for the remaining period from the date on which they are returned to the lender.
@IPO/DOC/128 | 1 | 0 | Time for comments
F Draft offer document = Filed and made public ; Banker wants to close comments = After 10 days ; Reason = "Nobody has written"
Q Can comments close after 10 days?
+ No. It is at least 21 days
- Yes. No one has commented :: The period doesn't depend on that.
- Yes, with SEBI's email :: The rule sets a minimum.
- No. The public gets 60 days :: The minimum is 21 days.
W The draft must stay open for public comments for at least 21 days from the public announcement.
S Regulation 26(1) :: shall be made public for comments, if any, for a period of at least twenty one days
@IPO/DOC/129 | 2 | 0 | Stale numbers
F Issue opens = 1 December 2026 ; Latest audited figures = Up to 31 March 2026 ; Banker = "They're this year's figures"
Q Are the figures fresh enough?
+ No. Six months is the limit
- Yes. They are from this year :: The age is counted from the opening date.
- Yes. One year is allowed :: The limit is six months.
- No. They must be from last month :: Up to six months is fine.
W The financial details in the offer document can't be more than six months old when the issue opens.
S Regulation 24(5) :: are not more than six months old from the issue opening date.
@IPO/DOC/130 | 2 | 0 | Observations in hand
F SEBI's observations = Issued on 10 January 2026 ; Issue plans to open = 5 March 2027 ; Issuer = "We already have our letter"
Q Can it open on that date?
+ No. It had 12 months to open
- Yes. The letter doesn't expire :: It lasts twelve months.
- Yes, if nothing has changed :: The time limit still applies.
- No. It had three months :: The window is twelve months.
W A public issue may open within twelve months from the date SEBI issues its observations.
S Regulation 44(1) :: a public issue may be opened within twelve months from the date of issuance of the observations by the Board
@IPO/DOC/131 | 2 | 0 | An outside eye
F Lead managers = Two, both associates of the issuer ; Both are = Registered merchant bankers ; Issuer = "They know us best"
Q Is this line-up allowed?
+ No. One must not be an associate
- Yes. Both are registered :: Registration isn't enough.
- Yes, if their link is disclosed :: An outsider is still needed.
- No. Associates can't take part at all :: They can, but only in marketing.
W At least one lead manager must not be an associate. A lead manager that is one can only market the issue.
S Regulation 23(3) :: At least one lead manager to the issue shall not be an associate
@IPO/DOC/132 | 2 | 1 | Wearing two hats
F Lead manager = Handles the work after the issue ; Also offers = To act as registrar to the same issue ; Price = Half the usual fee
Q Can it take both jobs?
+ No. It can't be the registrar too
- Yes. It knows the issue well :: The roles must be kept apart.
- Yes, if it is a registered registrar :: Registration doesn't remove the bar.
- Yes, with the issuer's consent :: Consent doesn't help.
W A lead manager handling post-issue work can't also act as registrar to that issue.
S Regulation 23(7), second proviso :: the lead manager shall not act as a registrar to the issue in which it is also handling the post-issue responsibilities.
@IPO/PRC/133 | 2 | 0 | A wide price band
F Floor price = ₹100 ; Cap price = ₹130 ; Issue type = Book built
Q Is the band allowed?
+ No. The cap can't pass ₹120
- Yes. The issuer sets the band :: The gap has a limit.
- Yes, if it is disclosed early :: The limit still applies.
- No. The cap can't pass ₹105 :: That is the lowest cap, not the highest.
W The cap can be at most 120 per cent of the floor price.
S Regulation 29(2) :: shall be less than or equal to one hundred and twenty per cent. of the floor price.
@IPO/PRC/134 | 3 | 1 | A very narrow band
F Floor price = ₹200 ; Cap price = ₹204 ; Banker = "Narrow bands are safer"
Q Is the band allowed?
+ No. The cap must be at least ₹210
- Yes. Only wide bands are limited :: There is a lowest cap as well.
- Yes. Any cap above the floor works :: It must be at least 5 per cent above.
- No. The cap must be at least ₹240 :: That is the highest cap allowed.
W The cap must be at least 105 per cent of the floor price.
S Regulation 29(2), proviso :: the cap of the price band shall be at least one hundred and five percent of the floor price.
@IPO/PRC/135 | 2 | 1 | Told the night before
F Issue opens = Thursday ; Price band announced = Wednesday evening ; Issuer = "Everyone will see it online"
Q Was the band announced in time?
+ No. Two working days are needed
- Yes. One day is enough :: That is for follow-on offers in some cases.
- Yes. It can come on opening day :: It must come before.
- No. It needs seven days' notice :: Two working days are needed.
W The floor price or price band must be announced at least two working days before the issue opens.
S Regulation 29(4) :: at least two working days before the opening of the issue in the pre-issue and price band advertisement
@IPO/PRC/136 | 2 | 0 | A discount for small investors
F Issue price for others = ₹500 ; Price for retail = ₹430 ; Issuer = "We want small investors in"
Q Is the retail discount allowed?
+ No. The retail price can't be under ₹450
- Yes. Any retail discount is fine :: The limit is 10 per cent.
- No. Everyone must pay one price :: A discount of up to 10 per cent is allowed.
- No. The retail price can't be under ₹475 :: The limit is 10 per cent, not 5.
W Retail investors and eligible employees can be offered a price up to 10 per cent lower than others.
S Regulation 30(1)(a) :: at a price not lower than by more than ten per cent. of the price at which net offer is made
@IPO/PRC/137 | 2 | 0 | A better price for the anchor?
F Anchor asks for = ₹10 less than other bidders ; Its order = ₹200 crore ; Reason = "We come in early"
Q Can the issuer agree?
+ No. Anchors get no discount
- Yes. Big orders earn a discount :: Size doesn't matter.
- Yes, up to 10 per cent :: That discount is for retail and employees.
- Yes, if the anchor holds for 90 days :: The lock-in doesn't buy a discount.
W The price offered to anchor investors can't be lower than the price offered to other applicants.
S Regulation 30(1)(b) :: offered to the anchor investors shall not be lower than the price offered to other applicants;
@IPO/PRC/138 | 2 | 0 | The band moves
F Bidding = Open since Monday, closes today, Wednesday ; Today = The issuer raises the price band ; Desk = "It still closes tonight"
Q Is the desk right?
+ No. It gets 3 more working days
- Yes. The closing date is fixed :: A new band needs more time.
- No. Bidding gets one more day :: One day is for things like a bank strike.
- No. Bidding must start all over :: It is extended, not restarted.
W When the price band changes, bidding is extended by at least three working days, up to ten in total.
S Regulation 46(2) :: for a minimum period of three working days, subject to the provisions of sub-regulation (1).
@IPO/PRC/139 | 3 | 0 | The banks are on strike
F Event = A bank strike on the closing day ; Price band = Unchanged ; Issuer wants = One more working day of bidding
Q Can it add just one day?
+ Yes. One day is enough here
- No. At least three days are needed :: That is for a change in the price band.
- No. The closing date can't move :: It can, with written reasons.
- Yes, without recording a reason :: The reasons must be written down.
W For a bank strike or a similar unforeseen event, the issue can be extended by at least one working day, with reasons recorded.
S Regulation 46(3) :: In case of force majeure, banking strike or similar … circumstances, the issuer may, for reasons to be recorded in writing, extend the bidding
@IPO/ALC/140 | 2 | 0 | The split in a normal book-built IPO
F Route = Regulation 6(1), with a profit record ; Net offer = ₹1,000 crore ; Question = The least that goes to retail
Q How much must be set aside for retail investors?
+ At least ₹350 crore
- At least ₹100 crore :: 10 per cent is the most for retail on the no-profit route.
- At least ₹150 crore :: That is for non-institutional investors.
- At least ₹500 crore :: 50 per cent is the most for QIBs.
W On this route retail gets at least 35 per cent, non-institutional investors at least 15 per cent, and QIBs at most 50 per cent.
S Regulation 32(1)(a) :: not less than thirty five per cent. to retail individual investors;
@IPO/ALC/141 | 2 | 0 | Retail in a loss-making company's IPO
F Route = Regulation 6(2), no profit record ; Net offer = ₹1,000 crore ; Retail demand = Very high
Q What is the most retail investors can be allocated?
+ ₹100 crore
- ₹350 crore :: That share is for issuers with a profit record.
- ₹150 crore :: That is the most for non-institutional investors.
- ₹750 crore :: That is the least for QIBs.
W On this route retail investors get at most 10 per cent of the net offer.
S Regulation 32(2)(a) :: not more than ten per cent. to retail individual investors;
@IPO/ALC/142 | 3 | 0 | A ₹6 lakh bid
F Bidder = An individual ; Bid = ₹6 lakh ; Category = Non-institutional
Q Which part of the category does the bid fall in?
+ The one-third for ₹2 lakh to ₹10 lakh
- The two-thirds for bigger bids :: That is for bids above ₹10 lakh.
- The retail part, as it is an individual :: Retail stops at ₹2 lakh.
- There are no parts. All bids share equally :: The category is split in two.
W One third of the non-institutional portion is for bids above ₹2 lakh and up to ₹10 lakh. The rest is for larger bids.
S Regulation 32(3A)(a) :: with application size of more than two lakh rupees and up to ten lakh rupees;
@IPO/ALC/143 | 2 | 0 | Staff at the lead manager
F Applicant = An employee of the lead manager ; Asks for = A place in the issuer's reserved employee quota ; Reason = "I worked on this IPO"
Q Can a quota be set aside for them?
+ No. They can't have a quota
- Yes. They are employees too :: The quota is for the issuer's own employees.
- Yes, up to ₹2 lakh :: That limit is for the issuer's employees.
- Yes, if it is disclosed :: Disclosure doesn't allow it.
W The issuer can't reserve shares for the lead managers, registrar, syndicate members or their employees.
S Regulation 33(1), proviso :: shall not make any reservation for the lead manager(s), registrar, syndicate member(s), their promoters, directors and employees
@IPO/ALC/144 | 3 | 1 | The parent's shareholders
F Issue size = ₹2,000 crore ; Set aside for shareholders of the listed parent = ₹300 crore ; Banker = "The parent built this business"
Q Is that reservation within the limit?
+ No. The most is ₹200 crore
- Yes. The parent is listed :: That makes a reservation possible, but with a limit.
- No. The most is ₹100 crore :: The 5 per cent limit is for employees, and is measured differently.
- No. Shareholders can't have a quota :: They can, up to 10 per cent.
W A reservation for shareholders of a listed parent or subsidiary can't be more than 10 per cent of the issue size.
S Regulation 33(2)(b) :: reservation for shareholders shall not exceed ten per cent. of the issue size;
@IPO/ALC/145 | 2 | 0 | Gifts for bidders
F A broker offers = A gift card for every IPO application ; Paid by = The issuer's marketing budget ; Value = ₹500
Q Is this allowed?
+ No. Rewards are barred
- Yes. It is a small amount :: There is no small-gift exception.
- Yes. It isn't cash :: Rewards in kind are barred too.
- Yes, if every applicant gets one :: Treating all alike doesn't help.
W No one connected with the issue may offer a reward, in cash, kind or services, for making an application.
S Regulation 37 :: whether in cash or kind or services or otherwise to any person for making an application in the initial public offer
@IPO/ALC/146 | 1 | 0 | "Almost sold out!"
F Issue = Still open ; Planned advertisement = "Subscribed 12 times. Hurry!" ; Marketing head = "The number is true"
Q Can the advertisement run?
+ No. Not while the issue is open
- Yes. The number is true :: Truth isn't the test here.
- Yes, if the exchange data is shown :: The advertisement is still barred.
- Yes, on the last day :: The issue is still open then.
W While the issue is open, no advertisement may suggest it is fully subscribed or show how investors are responding.
S Regulation 43(4) :: no advertisement shall be released giving an impression that the issue has been fully subscribed or oversubscribed
@IPO/ALC/147 | 3 | 1 | Too few allottees
F Money raised = 100% of the issue ; Prospective allottees = 700 ; Issue = Main board IPO
Q Can the issuer allot the shares?
+ No. It needs at least 1,000 allottees
- Yes. The issue is fully covered :: The number of allottees matters too.
- Yes. The minimum is 200 :: That is the minimum for an SME issue.
- No. It needs at least 5,000 allottees :: The minimum is 1,000.
W A main board public issue can't be allotted if there would be fewer than 1,000 allottees.
S Regulation 49(1) :: if the number of prospective allottees is less than one thousand.
@IPO/ALC/148 | 2 | 0 | The smallest application
F Issuer plans = A minimum application of ₹25,000 ; Issue = Main board ; Reason = "Fewer forms to handle"
Q Is that minimum allowed?
+ No. It must be ₹10,000 to ₹15,000
- Yes. The issuer sets the minimum :: The rules give a range.
- No. It must be above ₹2 lakh :: That is the SME rule.
- No. There can be no minimum :: There has to be one.
W On the main board the minimum application value must be between ₹10,000 and ₹15,000.
S Regulation 47(2) :: minimum application value of ten thousand rupees to fifteen thousand rupees.
@IPO/ALC/149 | 2 | 0 | Every retail bidder's share
F Retail portion = Oversubscribed three times ; A retail bidder asked for = Ten lots ; Clerk = "Give a third of ten lots"
Q How does retail allotment work first?
+ One minimum lot each
- In proportion to each bid :: That comes later, for any shares left over.
- The largest bids first :: Size gives no priority.
- The earliest bids first :: Timing gives no priority.
W Each retail investor should get at least the minimum bid lot, if shares are available. The rest goes out in proportion.
S Regulation 49(4) :: shall not be less than the minimum bid lot, subject to the availability of shares in retail individual investor category
@IPO/ALC/150 | 2 | 0 | Who watches the money?
F Fresh issue = ₹350 crore ; Issuer = A manufacturing company ; CFO = "Our auditor will check the spending"
Q Is the auditor enough?
+ No. A rating agency must monitor it
- Yes. Auditors check the accounts anyway :: A separate monitoring agency is needed.
- No. SEBI monitors it directly :: The issuer must appoint an agency.
- Yes. Monitoring starts at ₹500 crore :: It starts above ₹100 crore.
W Above ₹100 crore, leaving out the offer for sale, a SEBI-registered rating agency must monitor how the money is used.
S Regulation 41(1) :: exceeds one hundred crore rupees, the issuer shall make arrangements for the use of proceeds of the issue to be monitored
@IPO/ALC/151 | 3 | 1 | A promoter trade before the issue closes
F Promoter group member = Sells shares privately on Monday ; Draft offer document = Filed last month ; Company plans to report = At month end
Q When must the sale be reported to the exchanges?
+ Within 24 hours of the trade
- At month end :: It can't wait that long.
- Within seven days :: The limit is 24 hours.
- Only in the final prospectus :: It must also be reported right away.
W Trades by promoters and their group between the draft and the issue's close must be reported within 24 hours.
S Regulation 54(1) :: shall be reported to the stock exchange(s), within twenty-four hours of such transactions.
@IPO/ALC/152 | 3 | 1 | Listing refused
F Issue = Closed and subscribed ; Exchange = Refuses the listing application ; Issuer = "We will refund next month"
Q How fast must the money go back?
+ Within four days of the refusal
- Within 15 days :: The limit is four days.
- Within 30 days :: The limit is four days.
- When the issuer finds another exchange :: The refund can't wait.
W If listing is refused, all money must be refunded within four days of hearing from the exchange.
S Regulation 53(2) :: rejecting the application for listing of specified securities
@IPO/GSO/153 | 2 | 1 | How many extra shares?
F Issue = 1 crore shares ; Extra shares planned under the green shoe = 20 lakh ; Lender of the shares = The promoters
Q Is the extra amount allowed?
+ No. The most is 15 lakh shares
- Yes. The promoters agreed :: Consent doesn't lift the limit.
- Yes. The limit is 25 per cent :: It is 15 per cent.
- No. No extra shares are allowed :: Up to 15 per cent is fine.
W Extra shares under a green shoe option can't be more than 15 per cent of the issue size.
S Regulation 57(1)(d) :: which shall not be in excess of fifteen per cent. of the issue size;
@IPO/GSO/154 | 3 | 0 | Returning the borrowed shares
F Stabilisation ended = Friday ; Shares bought back = Held in the special demat account ; Agent = "I'll return them next month"
Q By when must they go back to the lenders?
+ Within two working days
- Within five working days :: The limit is two.
- Within 30 days :: That is the longest stabilisation period.
- When the lock-in ends :: The return doesn't wait for that.
W Shares bought for stabilisation go back to the lenders no later than two working days after the period ends.
S Regulation 57(5) :: not later than two working days after the end of the stabilization period.
@IPO/GSO/155 | 3 | 0 | What is left in the account
F Special bank account = ₹40 lakh left after all payments and costs ; Stabilising agent = "That is our profit"
Q Who gets the ₹40 lakh?
+ SEBI's investor protection fund
- The stabilising agent :: It gets its costs, not what is left.
- The promoters who lent shares :: They get their shares back.
- The issuer :: It has already been paid for any new shares.
W Money left after paying the issuer and the costs goes to the Investor Protection and Education Fund.
S Regulation 57(9) :: shall be transferred to the Investor Protection and Education Fund established by the Board
@IPO/ANC/156 | 3 | 0 | How many anchors?
F Anchor portion = ₹200 crore, main board ; Banker plans = 20 anchor investors ; Each gets = ₹10 crore
Q Is the plan allowed?
+ No. At most 15 for this size
- Yes. Each gets over ₹5 crore :: The number is limited too.
- Yes. There is no limit on numbers :: There is one.
- No. At most 2 for this size :: Two is the minimum.
W Up to ₹250 crore, there must be 2 to 15 anchors, with at least ₹5 crore each.
S Schedule XIII, Part A, para 10(c)(I)(i) :: minimum of 2 and maximum of 15 such investors shall be permitted for allocation up to two hundred fifty crore rupees
@IPO/ANC/157 | 3 | 0 | The banker's sister fund
F Lead manager's associate = A trading company, not a fund ; Wants to be = An anchor investor ; Money = Ready
Q Can it come in as an anchor?
+ No. This associate is barred
- Yes. It has the money :: Money isn't the test.
- Yes, if it waits until day two :: Anchors bid before the issue opens.
- No. No associate of any kind can :: Funds linked to the lead manager can.
W Associates of the lead managers can't be anchors. There are exceptions, such as mutual funds, insurers, AIFs, pension funds and most FPIs.
S Schedule XIII, Part A, para 10(k) :: shall apply under the Anchor Investors category.
@IPO/ANC/158 | 3 | 0 | A seat on the board
F Investor = A QIB ; Right it holds = To name a director at the issuer ; Wants to be = An anchor investor
Q Can it be an anchor?
+ No. It is tied to the promoters
- Yes. QIBs can always be anchors :: Not when they have rights like this.
- Yes. It isn't a promoter itself :: The right makes it a related person.
- Yes, if it gives up the discount :: Anchors get no discount anyway.
W A QIB that can name a director, has veto rights or has a pact with the promoters is treated as related to them.
S Schedule XIII, Part A, para 10(k), Explanation :: right to appoint any nominee director on the board of the issuer.
@IPO/ANC/159 | 2 | 0 | Allocation can wait?
F Anchor bids came in = Tuesday ; Lead manager = "We'll decide who gets what on Friday" ; Issue opens = Wednesday
Q Is that allowed?
+ No. It must be done on Tuesday
- Yes. Anchor allocation is flexible :: The choice is flexible. The timing isn't.
- Yes, before the issue closes :: It is due on the anchor bidding day.
- No. It is due by Thursday :: It is due the same day.
W Allocation to anchors must be finished on the day they bid.
S Schedule XIII, Part A, para 10(g) :: shall be completed on the day of the bidding by the anchor investors.
@IPO/BID/160 | 2 | 0 | Which bids are in the running?
F Final price = ₹250 ; Bid A = ₹255 ; Bid B = ₹250 ; Bid C = ₹245
Q Which bids are considered for allotment?
+ A and B
- Only A :: A bid at the final price counts as well.
- Only B :: Higher bids count too.
- A, B and C :: C is below the final price.
W All bids at or above the final price are considered for allotment.
S Schedule XIII, Part A, para 13(b) :: all bidders whose bids have been at and above the final price shall be considered for allotment
@IPO/BID/161 | 1 | 1 | "Any price is fine"
F Bidder = A retail investor ; Instruction = "Put me down at the cut-off price" ; Clerk = "You must name a price"
Q Can the bid go in at cut-off?
+ Yes. Retail bidders may
- No. Every bid needs a price :: Retail bidders don't have to name one.
- No. Only QIBs may do that :: It is for retail bidders.
- Yes, but on the last day only :: It works on any bidding day.
W Retail investors can bid at the cut-off price instead of naming a price.
S Schedule XIII, Part A, para 12(o) :: The retail individual investors may bid at the "cut off" price instead of a specific bid price.
@IPO/BID/162 | 2 | 0 | The QIB window shuts early
F Issue = Open for four working days ; Red herring prospectus = Says QIB bidding ends a day early ; FPI client sends its bid = On the last day
Q Can the client's QIB bid still go in?
+ No. Its window closed a day earlier
- Yes. All bidders have the same last day :: The issuer can close QIB bids a day early.
- Yes, if it goes through a stock broker :: The channel doesn't reopen the window.
- No. QIBs can only bid on day one :: They can bid until their window closes.
W An issuer may close QIB bidding one day early if it says so in advance and everyone gets at least three days.
S Schedule XIII, Part A, para 12(m) :: may decide to close the bidding by the qualified institutional buyers one day prior to the closure of the issue
@IPO/BID/163 | 1 | 0 | Who is bidding?
F Journalist asks = Which funds have bid so far ; Lead manager has = The full list ; Issue = Still open
Q Can the lead manager share the names of the QIB bidders?
+ No. The names stay private
- Yes. The bid data is public :: The totals are public. The names aren't.
- Yes, after the first day :: The names stay private.
- Yes, for foreign bidders only :: No QIB names are shared.
W The names of QIBs making bids can't be made public.
S Schedule XIII, Part A, para 12(n) :: The names of the qualified institutional buyers making the bids shall not be made public.
@IPO/SME/164 | 2 | 0 | Too big for the SME board
F Paid-up capital after the issue = ₹32 crore ; Plan = IPO on an SME exchange ; Issuer = "We are a medium business"
Q Can it use the SME chapter?
+ No. The ceiling is ₹25 crore
- Yes. The issuer decides what it is :: The capital decides.
- Yes, if profits are small :: The test is capital, not profit.
- No. The ceiling is ₹10 crore :: Issuers up to ₹25 crore may use it.
W The SME chapter is open to issuers with post-issue paid-up capital of up to ₹25 crore.
S Regulation 229(2) :: capital is more than ten crore rupees and upto twenty five crore rupees, may also issue specified securities in accordance with provisions of this Chapter.
@IPO/SME/165 | 2 | 0 | A small bid in an SME issue
F Issue = SME IPO ; Investor wants to apply for = ₹1 lakh ; Broker = "That's within the retail limit"
Q Can the investor apply for ₹1 lakh?
+ No. The minimum is above ₹2 lakh
- Yes. It is a retail bid :: SME issues work differently.
- Yes. The minimum is ₹15,000 :: That is the main board range.
- No. The minimum is ₹10 lakh :: It is two lots, worth more than ₹2 lakh.
W In an SME IPO the smallest application is two lots, and it must be worth more than ₹2 lakh.
S Regulation 267(2), proviso :: the minimum application size shall be above ₹2 lakhs.
@IPO/SME/166 | 3 | 1 | Allottees in an SME issue
F Issue = SME IPO, fully subscribed ; Allottees = 150 ; Banker = "The SME minimum is 50"
Q Can the shares be allotted?
+ No. It needs at least 200 allottees
- Yes. The minimum is 50 :: That was the older figure.
- Yes. It is fully subscribed :: The number of allottees matters too.
- No. It needs at least 1,000 allottees :: That is the main board figure.
W An SME IPO can't be allotted with fewer than 200 allottees.
S Regulation 268(1) :: if the number of allottees in an initial public offer is less than … two hundred
@IPO/SME/167 | 2 | 0 | How long must someone quote prices?
F Issue = Just listed on an SME exchange ; Market maker asks = To stop after one year ; Reason = "Trading is thin"
Q Can market making stop after one year?
+ No. It must last at least three years
- Yes. One year is the minimum :: The minimum is three years.
- Yes, if the issuer agrees :: Agreement doesn't shorten it.
- No. It must last as long as it is listed :: Three years is the minimum.
W Compulsory market making lasts at least three years from listing on the SME exchange.
S Regulation 261(1) :: for a minimum period of three years from the date of listing of the specified securities
@IPO/SME/168 | 3 | 0 | Mostly an exit
F SME issue = ₹50 crore ; Offer for sale part = ₹20 crore ; Fresh issue part = ₹30 crore
Q Is the offer for sale part too big?
+ Yes. The most is ₹10 crore
- No. The fresh part is larger :: That isn't the test.
- No. The most is half the issue :: Half is the limit on each seller's own holding.
- Yes. No offer for sale is allowed :: Up to 20 per cent is fine.
W In an SME IPO the offer for sale can't be more than 20 per cent of the total issue.
S Regulation 230(1)(f) :: shall not exceed twenty per cent of the total issue size;
@IPO/SME/169 | 3 | 1 | Paying back the founder
F SME issuer's plan = Use ₹8 crore of the issue to repay a loan ; Lender = The promoter ; Disclosure = Full
Q Is this use of the money allowed?
+ No. Not to repay a promoter's loan
- Yes. It is fully disclosed :: Disclosure doesn't help.
- Yes. Repaying loans is always fine :: Not when the lender is a promoter or related party.
- Yes, up to ₹10 crore :: No amount is allowed.
W An SME issuer can't use issue money to repay loans from promoters, their group or related parties.
S Regulation 230(1)(h) :: its objects of the issue should not consist of repayment of loan taken from promoter
@IPO/SME/170 | 2 | 0 | Small anchor on the SME board
F Issue = SME IPO, book built ; Investor applies for = ₹3 crore as an anchor ; Desk = "Anchors need ₹10 crore"
Q Is the desk right?
+ No. Here ₹2 crore is enough
- Yes. The minimum never changes :: ₹10 crore is for the main board.
- No. Here ₹1 crore is enough :: That is the minimum allotment, not the application.
- Yes. SME issues have no anchors :: They can have them.
W An anchor must apply for at least ₹10 crore on the main board and ₹2 crore on the SME exchange.
S Schedule XIII, Part A, para 10(a) :: an application for a value of at least two crore rupees in case of a public issue on the SME exchange
@IPO/SME/171 | 3 | 1 | Moving up to the main board
F Company = Listed on an SME exchange, paid-up capital ₹15 crore ; Votes of non-promoters = 60 lakh for, 40 lakh against ; Resolution = Special, by postal ballot
Q Can the company move to the main board?
+ No. It needs a two-to-one vote
- Yes. Most of them voted for it :: A simple majority of them isn't enough.
- Yes. The promoters also voted for it :: Their votes don't count for this test.
- No. SME companies can't move :: They can, with the right vote.
W Among shareholders other than promoters, votes for the move must be at least two times the votes against.
S Regulation 277, proviso :: amount to at least two times the number of votes cast
@IPO/RTS/172 | 2 | 1 | The entitlement arrives
F Client holds = 1,000 shares on the record date ; Rights issue opens = Monday ; Rights entitlements = Not in the demat account yet, on Friday evening
Q When should the entitlements be credited?
+ Before the issue opens
- When the issue closes :: Holders need them to apply or sell.
- After the client applies :: The credit comes first.
- On the day the new shares list :: By then the entitlements are gone.
W Rights entitlements must be in the shareholders' demat accounts before the issue opens.
S Regulation 77A(1) :: shall be credited to the demat account of the shareholders before the date of opening of the issue.
@IPO/RTS/173 | 3 | 1 | Second thoughts after the record date
F Company = Announced a record date for its rights issue ; Now = Wants to withdraw the issue ; CFO = "We'll do a preferential issue next month and list it"
Q What follows if it withdraws?
+ A 12-month bar on new listings
- Nothing. It can go ahead :: A withdrawal has a cost.
- A fine of 1% of the issue :: The rule sets a listing bar instead.
- Its shares are delisted :: The existing listing isn't touched.
W A company that withdraws after announcing the record date can't apply to list most new securities for twelve months.
S Regulation 68(2) :: shall not be eligible to make an application for listing of any of its specified securities on any stock exchange for a period of twelve months
@IPO/RTS/174 | 2 | 0 | No form came
F Shareholder = Never received the rights application form ; Issue = Still open ; Has = A plain sheet of paper and the money
Q Can they still apply?
+ Yes. A plain paper application is allowed
- No. The printed form is a must :: Plain paper is allowed.
- No. They must sell the entitlement :: They can still apply.
- Yes, but only after the issue closes :: They must apply while it is open.
W A shareholder who didn't get the form can apply in writing on plain paper, with the details asked for.
S Regulation 78(1) :: may make an application in writing on a plain paper, along with the requisite application money.
@IPO/BNS/175 | 2 | 1 | Bonus from a revaluation
F Company = Revalued its land and booked a ₹50 crore gain ; Plan = Issue bonus shares out of that gain ; Free reserves = Nil
Q Can the bonus come from this gain?
+ No. That reserve can't be used
- Yes. It is a reserve in the books :: This kind is left out.
- Yes, if a valuer signs :: A valuation doesn't change that.
- Yes, for half the gain :: No part can be used.
W Bonus shares come from genuine profits or premium received in cash. Revaluation reserves can't be used.
S Regulation 294(3) :: reserves created by revaluation of fixed assets shall not be capitalised for this purpose.
@IPO/BNS/176 | 2 | 0 | Bonus instead of dividend
F Company = Short of cash this year ; Idea = "Give bonus shares in place of the dividend" ; Reserves = Plenty
Q Can bonus shares replace the dividend?
+ No. That swap isn't allowed
- Yes. Reserves are plenty :: The purpose is the problem.
- Yes, if shareholders vote for it :: A vote doesn't allow it.
- Yes, for one year only :: It isn't allowed in any year.
W Bonus shares can't be issued in lieu of dividends.
S Regulation 294(4) :: bonus shares shall not be issued in lieu of dividends.
@IPO/BNS/177 | 2 | 1 | Calling off the bonus
F Company = Announced a 1:1 bonus last week ; Since then = The share price fell ; Board wants to = Cancel it
Q Can it cancel the bonus?
+ No. It can't be withdrawn
- Yes. The board decides :: Not once it has been announced.
- Yes, before the record date :: The announcement is what counts.
- Yes, with the exchange's approval :: The rule has no such exception.
W Once announced, a bonus issue can't be withdrawn.
S Regulation 295(2) :: A bonus issue, once announced, shall not be withdrawn.
@IPO/BNS/178 | 3 | 0 | Bonus shares on paper
F Shareholder = Holds paper shares ; Asks for = Bonus shares on paper too ; Registrar = "We can print them"
Q Can the bonus shares be issued on paper?
+ No. They come in demat only
- Yes. The old holding is on paper :: The new shares still come in demat.
- Yes, on a written request :: A request doesn't change it.
- Yes, for under 100 shares :: There is no small-lot exception.
W Shares in a bonus issue can only be allotted in demat form.
S Regulation 294(6) :: The allotment of shares in a bonus issue shall be made only in the dematerialised form.
@IPO/QIP/179 | 2 | 1 | Selling QIP shares early
F Client = A fund that got shares in a QIP ; Months since allotment = Three ; Buyer = Another fund, in an off-market deal
Q Can the custodian deliver the shares off market?
+ No. For a year, only on an exchange
- Yes. QIP shares have no limits :: They do, for one year.
- No. They can't be sold at all for a year :: They can be sold on an exchange.
- Yes, if the buyer is a QIB :: The buyer's type doesn't matter.
W For one year from allotment, QIP shares can only be sold on a recognised stock exchange.
S Regulation 178 :: shall not be sold by the allottee for a period of one year from the date of allotment, except on a recognised stock exchange.
@IPO/QIP/180 | 3 | 1 | One big buyer
F QIP size = ₹200 crore ; Planned allotment = ₹140 crore to one fund, ₹60 crore to another ; Allottees = Two, not related
Q Is the split allowed?
+ No. Half is the most for one
- Yes. Two allottees are enough :: The number is fine. The share isn't.
- No. It needs five allottees :: Five are needed above ₹250 crore.
- Yes, if shareholders approve :: The limit still applies.
W A QIP of up to ₹250 crore needs at least two allottees, and none can get more than 50 per cent.
S Regulation 180(1), proviso :: no single allottee shall be allotted more than fifty per cent. of the issue size.
@IPO/QIP/181 | 2 | 0 | Mutual funds in a QIP
F QIP = ₹500 crore ; Mutual funds bid for = ₹100 crore ; Issuer wants to give them = Nothing
Q How much must be allotted to mutual funds?
+ At least ₹50 crore
- Nothing. The issuer picks :: Mutual funds have a minimum share.
- At least ₹25 crore :: The 5 per cent share is from the IPO rules.
- All ₹100 crore :: The minimum is 10 per cent.
W At least 10 per cent of a QIP goes to mutual funds. What they don't take can go to other QIBs.
S Regulation 179(2)(a) :: minimum of ten per cent. of eligible securities shall be allotted to mutual funds
@IPO/QIP/182 | 3 | 1 | Back so soon
F First QIP = Closed on 1 December ; Second QIP planned = 9 December ; Shareholder approval = Covers both
Q Can the second QIP go ahead on that date?
+ No. There must be a two-week gap
- Yes. The approval covers both :: The gap is still needed.
- No. There must be a six-month gap :: That was the rule until 2020.
- Yes, if it is smaller :: Size doesn't matter.
W A company must wait two weeks from one QIP before making the next.
S Regulation 172(3) :: shall not make any subsequent qualified institutions placement until the expiry of … two weeks
@IPO/PRF/183 | 2 | 0 | The preferential allottee's lock-in
F Client = An FPI, not a promoter ; Got = Shares in a preferential issue ; Trading approval = 1 August 2026
Q How long are the new shares locked in?
+ Six months from trading approval
- One year from trading approval :: That was the older period.
- 18 months from trading approval :: That is for promoters.
- 90 trading days from trading approval :: That is for shares held before the issue.
W Shares allotted to people other than promoters are locked in for six months from the date of trading approval.
S Regulation 167(2) :: equity shares allotted pursuant to exercise of options attached to warrants issued on preferential basis to such persons shall be locked-in for a period of … six months … from the date of trading approval.
@IPO/PRF/184 | 3 | 0 | The old shares too
F Client = Held 10,000 shares before the preferential issue ; Got = 50,000 new shares in it ; Wants to sell = The 10,000 old shares next week
Q Can the old shares be delivered?
+ No. They are locked in too
- Yes. Only the new shares are locked :: The old ones are caught as well.
- Yes, if sold on the exchange :: The lock-in covers any sale.
- No. They are locked in for 18 months :: It ends 90 trading days after trading approval.
W An allottee's earlier holding is locked in until 90 trading days after the trading approval.
S Regulation 167(6) :: The entire pre-preferential allotment shareholding of the allottees, if any, shall be locked-in from the relevant date
@IPO/PRF/185 | 3 | 1 | Sold last month, wants in now
F Investor = A private company ; Sold = Some of the issuer's shares 20 trading days before the relevant date ; Now wants = Shares in the preferential issue
Q Can it be an allottee?
+ No. It sold within 90 trading days
- Yes. It isn't a promoter :: The bar covers anyone who sold.
- Yes, if it sold at a loss :: The price doesn't matter.
- No. Past sellers are barred for good :: The bar covers 90 trading days.
W Shares can't go to anyone who sold the issuer's shares in the 90 trading days before the relevant date. Mutual funds and some others are excepted.
S Regulation 159(1) :: shall not be made to any person who has sold or transferred any equity shares of the issuer during the … 90 trading days … preceding the relevant date
"""
M = """
@IPO/ASB/186 | 2 | 0 | Using a relative's account
F Applicant = An individual investor ; Money blocked in = A cousin's bank account ; Demat account = The applicant's own
Q What happens to the application?
+ It is likely to be rejected
- It is accepted. The money is blocked :: The account must be the applicant's own.
- It is accepted if the cousin agrees :: Consent doesn't help.
- It moves to the cousin's name :: Applications aren't moved.
W An applicant must use only their own bank account or UPI ID. Third-party accounts can lead to rejection.
S Chapter 10, para 8.2 :: Applications made using third party bank account or using third party linked bank account UPI ID are liable for rejection.
@IPO/ASB/187 | 2 | 0 | The two PANs don't match
F PAN on the demat account = Ends in 41K ; PAN on the bank account = Ends in 88M ; Amount = Blocked on time
Q How does the registrar treat the application?
+ As an invalid application
- As valid. The money is blocked :: The PANs must match too.
- As valid, but last in the queue :: It isn't in the queue at all.
- As two applications :: It is one invalid application.
W The registrar compares the PAN in the demat account with the PAN in the bank account. A mismatch makes it invalid.
S Chapter 11, para 6 :: such applications shall continue to be considered as invalid applications for finalising the basis of allotment.
@IPO/ASB/188 | 2 | 0 | No shares, money still stuck
F Issue closed = Monday, 1 June ; Allotment to the client = Nil ; Bank = "We unblock after a week"
Q By when should the bank release the money?
+ By the close of 3 June
- By the close of Monday, 8 June :: A week is too long.
- When the shares list, on 4 June :: The release comes a day earlier.
- On the day the issue closes :: Allotment isn't known yet.
W The bank must unblock the money for bids with no or part allotment by the close of the bank day on T+2.
S Chapter 10, para 13.10.3 :: is completed by the closing hours of bank day on T+2.
@IPO/ASB/189 | 3 | 1 | The bank forgot the bid
F Bank = Blocked a retail client's money but never sent the bid ; Issue price = ₹300 ; Listing price = ₹280 ; Client asks for = Compensation
Q Is minimum compensation due under the formula?
+ No. There was no listing gain
- Yes. The bank made the mistake :: The formula is about the listing gain missed.
- Yes, at 15% a year on the money :: That is for a bank that resolves the claim late.
- Yes, a fixed ₹100 a day :: That is for late unblocking.
W The formula pays for the gain missed. There is none when the listing price is below the issue price.
S Chapter 5, para 5 :: No compensation would be payable to the applicant in case the listing price is below the issue price.
@IPO/ASB/190 | 1 | 0 | One signature
F Application = Made by three joint holders ; Signed by = The first holder only ; Clerk = "All three must sign"
Q Is the clerk right?
+ No. The first holder is enough
- Yes. Every holder must sign :: Only the first bidder signs.
- Yes, unless one is a minor :: The rule is the same for joint holders.
- No. No signature is needed at all :: The first bidder's is needed.
W Only the first bidder signs, and is taken to sign for the joint holders.
S Chapter 9, para 6.1.6 :: signature of only the first bidder would be required.
@IPO/ASB/191 | 2 | 0 | UPI for a bigger bid
F Bidder = An individual, bidding in the non-institutional category ; Bid = ₹8 lakh ; Wants to use = UPI
Q Can the money be blocked through UPI?
+ No. UPI stops at ₹5 lakh
- Yes. Individuals can always use UPI :: There is an amount limit.
- No. Only retail bidders can use UPI :: Other individuals can, up to the limit.
- No. UPI stops at ₹2 lakh :: That was the older limit.
W Individuals can use UPI for IPO bids of up to ₹5 lakh at present. Above that, a bank blocks the money directly.
S Chapter 10, para 3.1 :: the limit for … (Presently it … 5 lakhs)
@IPO/RTS/192 | 1 | 0 | Can they be sold?
F Client = Has 500 rights entitlements in demat ; Doesn't want = The new shares ; Issue = Open, day two
Q What can the client do with them?
+ Sell them on the exchange or off market
- Nothing. They can only be used to apply :: They can be given up for a price.
- Return them to the company for cash :: The company doesn't buy them back.
- Hold them until next year :: They lapse after the issue closes.
W Rights entitlements can be renounced by selling them on the exchange or by an off-market transfer.
S Chapter 2, para 1.9.2 :: by trading on stock exchange platform or off-market transfer.
@IPO/RTS/193 | 2 | 0 | Trading in entitlements
F Rights issue closes = Friday ; Client wants to sell its entitlements on the exchange = On Thursday ; Working days = Every weekday
Q Is Thursday in time for an exchange sale?
+ No. Exchange trading has already ended
- Yes. Trading runs until the issue closes :: It ends at least three working days earlier.
- Yes. Trading runs until the day before :: It ends at least three working days earlier.
- No. Entitlements never trade on an exchange :: They do, from the opening day.
W Exchange trading in rights entitlements starts when the issue opens and ends at least three working days before it closes.
S Chapter 2, para 1.9.1 :: shall be closed at least three working days prior to the closure of the rights issue.
@IPO/RTS/194 | 1 | 1 | The client did nothing
F Client = Neither applied nor sold its 800 entitlements ; Rights issue = Closed yesterday ; Client = "Sell them today"
Q What has happened to the entitlements?
+ They have lapsed
- They turned into shares by themselves :: An application was needed.
- They stay valid for 30 days :: They end with the issue.
- The registrar paid out their value :: No payment is made under this rule.
W Entitlements that are neither used nor renounced lapse once the issue closes. This is why reminders matter in custody.
S Annexure I A, para B(l) :: shall be lapsed after closure of the Rights Issue.
@IPO/RTS/195 | 3 | 0 | A frozen demat account
F Shareholder's demat account = Frozen on the record date ; Entitlement = 300 ; Registrar = "Then nothing is credited"
Q Where do the entitlements go?
+ To the company's suspense escrow account
- Nowhere. They are cancelled :: They are kept, and the holder is told.
- To the shareholder's broker :: The broker has no claim to them.
- To the investor protection fund :: They go to a suspense account of the company.
W If the account is frozen or unknown, entitlements go to a suspense escrow demat account and the holder is told.
S Annexure I A, para B(j) :: then REs shall be credited in a suspense escrow demat account of the Company
@IPO/RTS/196 | 2 | 0 | Half an entitlement
F Ratio = 1 new share for every 4 held ; Client holds = 1,003 shares ; Exact entitlement = 250.75
Q How many entitlements are credited?
+ 250
- 251 :: The part is dropped, not rounded up.
- 250.75 :: Parts aren't credited.
- 250, and cash for the rest :: This rule only drops the fraction.
W Fractions of an entitlement are ignored by rounding down.
S Annexure I A, para B(g) :: the fractional part shall be ignored by rounding down the entitlement.
@IPO/RTS/197 | 2 | 0 | How long is the window?
F Company = Plans a rights issue ; Wants it open for = Four days ; Reason = "Our shareholders are quick"
Q Is a four-day window allowed?
+ No. The minimum is seven days
- Yes. Three days is the minimum :: That is for an IPO.
- Yes, if all holders agree :: The minimum still applies.
- No. The minimum is 15 days :: It is seven days.
W A rights issue stays open for at least seven and at most thirty days.
S Chapter 2, para 1.6 :: for a minimum period of seven days and for a maximum period of thirty days.
@IPO/BNS/198 | 2 | 0 | When can the bonus shares be sold?
F Record date = Monday ; Tuesday and Wednesday = Working days ; Client asks = "When can I sell the bonus shares?"
Q From which day can they be traded?
+ Wednesday
- Monday :: That is only the record date.
- Tuesday :: That is the deemed allotment date.
- The next Monday :: The process is faster now.
W Bonus shares are allotted on the working day after the record date (T+1) and can be traded on T+2.
S Chapter 14, para 2.6 :: shall be made available for trading on the next working date of allotment (T+2 day).
@IPO/BNS/199 | 3 | 1 | Which ISIN for bonus shares?
F Company = Issues bonus equity shares ; Operations desk expects = A temporary ISIN first ; Depository = Credits them straight away
Q Into which ISIN do they go?
+ Straight into the existing ISIN
- A temporary ISIN for a few days :: That step was dropped for bonus issues.
- A new permanent ISIN :: They share the existing one.
- The rights entitlement ISIN :: That is only for rights issues.
W Bonus equity shares no longer pass through a temporary ISIN. They are credited to the existing one.
S Chapter 14, para 2.7 :: credit of shares directly in permanent ISIN (existing ISIN) shall be permitted in case of bonus issue of equity shares.
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = (P(T, "IPO", "SEBI (Issue of Capital and Disclosure Requirements) Regulations, 2018, ", "ICDR Regs 2018, ", "BDACCADBDBCAACBDBADC")
       + P(M, "IPO", "SEBI ICDR Master Circular 9 Feb 2026, HO/49/14/14(2)2026-CFD-POD2/I/4518/2026, ", "ICDR Master Circular 9 Feb 2026, ", "ACBDDBCA"))
