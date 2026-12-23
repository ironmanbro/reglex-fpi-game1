"""More FPI cases, December 2026: position limits, currency and commodity derivatives, limit breaches, PAN and KYC records, the SWAGAT
pension list, and corners of the FPI Regulations not covered before. Also net settlement for mutual funds (chapter MF, from 1 April 2027).
Card format: see cards.py. Quotes are verbatim; tools/check_quotes.py fpi_more DIR compares them."""
import os, runpy
DERIV = """
@INV/POS/701 | 2 | 0 | Stock futures limit for a pension fund
F FPI = Category I pension fund ; Wants = Futures and options on one share ; Desk note = "Our cap is 20% of the market wide limit"
Q What is its cap in that share?
+ 30% of the market wide limit
- 20% of the market wide limit :: That was the old Category I figure.
- 15% of the market wide limit :: 15% is used for index futures, not single shares.
- There is no cap for Category I :: Every category has a cap.
W A Category I FPI can hold up to 30% of the market wide position limit (MWPL) in a single share. The figure rose from 20% on 1 October 2025.
S para 5.8.1.3 :: Trading Member (Proprietary + Client) / FPI (Category I) / MF: 30% of MWPL
@INV/POS/702 | 2 | 0 | Stock futures limit for a Category II fund
F FPI = Regulated fund in Category II ; Not = An individual, family office or corporate ; Trade = Options on one share
Q What is its cap in that share?
+ 20% of the MWPL
- 30% of the MWPL :: That is for Category I.
- 10% of the MWPL :: That is for individuals, family offices and corporates.
- 5% of the MWPL :: 5% was the old figure for family offices and corporates.
W Category II funds get 20% of the market wide position limit in a single share. Family offices, individuals and corporates get less.
S para 5.8.1.4 :: FPI (Category II - other than FPIs in sub-category individuals, family offices, corporates): 20% of MWPL
@INV/POS/703 | 2 | 0 | Stock futures limit for a family office
F FPI = Family office, Category II ; Trade = Futures on one share ; Its manager says = "Category II gets 20%"
Q What is its cap in that share?
+ 10% of the MWPL
- 20% of the MWPL :: That is for other Category II FPIs.
- 30% of the MWPL :: That is for Category I.
- Zero. It can't trade derivatives :: It can, within its own cap.
W Inside Category II, individuals, family offices and corporates have a lower cap: 10% of the market wide position limit.
S para 5.8.1.5 :: FPI (Category II - FPIs in sub-category individuals, family offices, corporates): 10% of MWPL
@INV/POS/704 | 3 | 2 | Working out the market wide limit
F Free float = 100 lakh shares ; 15% of free float = 15 lakh shares ; 65 times average daily delivery = 13 lakh shares
Q What is the market wide limit for this share?
+ 13 lakh shares
- 15 lakh shares :: It is the lower of the two, not the higher.
- 20 lakh shares :: 20% of free float was the old rule.
- 28 lakh shares :: The two figures are compared, not added.
W The limit is the lower of 15% of free float and 65 times average daily delivery. 13 lakh is lower, and it is above the 10% floor.
S para 5.2.3 :: The MWPL shall be lower of 15% of free float and 65x Average Daily Delivery Value (ADDV) across CCs with a floor limit of 10% of free float.
@INV/POS/705 | 3 | 2 | A share that hardly trades
F Free float = 100 lakh shares ; 15% of free float = 15 lakh shares ; 65 times average daily delivery = 4 lakh shares
Q What is the market wide limit for this share?
+ 10 lakh shares, the floor
- 4 lakh shares, the lower figure :: The limit can't fall below 10% of free float.
- 15 lakh shares, the higher figure :: The rule starts from the lower figure.
- Nil. The share leaves derivatives :: The formula gives a floor, not a ban.
W The lower figure is 4 lakh, but the limit can never be under 10% of free float. So it is 10 lakh.
S para 5.2.3 :: with a floor limit of 10% of free float.
@INV/POS/706 | 1 | 1 | How often the limit is reset
F Share = Delivery volumes have doubled ; Last reset = Two months ago ; Trader expects = A new limit tomorrow
Q When is the market wide limit worked out again?
+ Every three months
- Every trading day :: It uses a rolling average, reset quarterly.
- Every month :: The cycle is three months.
- Once a year :: That would be too slow for this measure.
W The limit is recalculated every three months, using delivery data from the three months before.
S para 5.2.4 :: This metric shall be recalculated every three months based on the rolling ADDV for the preceding three month period.
@INV/POS/707 | 2 | 1 | Trading during a ban period
F Share = Went into a derivatives ban yesterday ; FPI's position = Long 10 on a delta basis ; Order today = Moves it to long 6
Q Is today's trading allowed?
+ Yes. It cuts the position
- No. All trading stops in a ban :: Trades that reduce the position are fine.
- Yes. Any trade is allowed for FPIs :: Everyone must reduce, FPIs included.
- Only with SEBI's written approval :: No approval is needed to reduce.
W In a ban period, trading must leave the day-end position smaller. Going from 10 to 6 does that.
S para 5.3.2 :: should result in reduction of FutEq OI on end of day basis.
@INV/POS/708 | 3 | 2 | Flipping sides in a ban
F Share = In a derivatives ban ; Position last night = Long 10 on a delta basis ; Position tonight = Short 4
Q The trader says "4 is smaller than 10". Is that right?
+ No. It can go to zero, not past it
- Yes. Only the size counts :: A change of sign isn't accepted as a reduction.
- Yes, if done through options only :: The type of contract doesn't matter.
- No. Positions are frozen in a ban :: Reducing towards zero is allowed.
W In a ban, a position can shrink to zero. Changing from long to short isn't treated as a reduction.
S para 5.3.2 :: Change in sign of delta value would not be considered an acceptable instance of reduction of delta position.
@INV/POS/709 | 3 | 1 | The position that grew by itself
F Share = In a derivatives ban ; FPI traded = Nothing today ; Its measured position = Higher, because the price rose
Q Has it breached the ban rule?
+ No. A passive rise isn't a breach
- Yes. The position went up :: Only trading that adds is a problem.
- Yes, unless it sells by day end :: It doesn't have to act on a passive rise.
- Only if the rise is above 5% :: No such figure is in the rule.
W When only the price moves, the higher figure isn't held against the investor.
S para 5.3.2 :: passive increase in FutEq OI on account of movement in the scrip shall not be considered a breach.
@INV/POS/710 | 2 | 0 | Index futures cap for a Category I fund
F FPI = Category I sovereign fund ; Total open interest in that index's futures = ₹10,000 crore ; Wants = The largest index futures position
Q What is its cap in index futures?
+ ₹1,500 crore
- ₹500 crore :: It gets the higher figure, and 15% is higher here.
- ₹1,000 crore :: 10% is the Category II rate.
- ₹7,500 crore :: That is a trading member's figure.
W Category I gets the higher of 15% of open interest and ₹500 crore. 15% of ₹10,000 crore is ₹1,500 crore.
S para 5.5.2.1 :: FPI Category I / Mutual Funds / Trading Member (Proprietary) / Clients - higher of 15% of futures OI for that index or ₹500 cr.
@INV/POS/711 | 3 | 1 | Index futures cap for a family office
F FPI = Family office, Category II ; Total open interest in that index's futures = ₹4,000 crore ; 5% of that = ₹200 crore
Q What is its cap in index futures?
+ ₹500 crore
- ₹200 crore :: It gets the higher of the two figures.
- ₹400 crore :: 10% is for other Category II FPIs.
- ₹100 crore :: That was the old minimum for family offices.
W The cap is the higher of 5% of open interest and ₹500 crore. Here ₹500 crore is higher.
S para 5.5.2.3 :: FPI Category II (Individuals, family offices and corporates) higher of 5% of futures OI or ₹500 cr.
@INV/POS/712 | 2 | 1 | Index options at the day's end
F FPI = Category I hedge fund ; Net index options position tonight = ₹1,800 crore, delta-based ; Shares or cash held against it = None
Q Is it within the limit?
+ No. The net limit is ₹1,500 crore
- Yes. The net limit is ₹5,000 crore :: That is the limit during the day.
- Yes. The net limit is ₹10,000 crore :: That is the gross limit.
- No. The net limit is ₹500 crore :: That was only proposed in the consultation.
W At the day's end, a net index options position can't be above ₹1,500 crore on a delta basis, unless shares or cash cover the extra.
S para 5.5.1.1 :: Net end of day FutEq OI limit for options to be ₹1,500 cr. and gross FutEq OI to be ₹10,000 cr.
@INV/POS/713 | 3 | 1 | One fund, three managers, one limit
F FPI = One entity with three registrations for three managers ; PAN = The same for all three ; Each manager = Plans ₹1,200 crore net long in the same index's options
Q Does each registration get its own index options limit?
+ No. The limit is set per PAN
- Yes. Each registration is separate :: They share one PAN, and the limit follows the PAN.
- Yes, if they use different brokers :: The broker makes no difference.
- No. FPIs can't trade index options :: They can, within the limit.
W Index options limits apply at PAN level. The three positions count together against one ₹1,500 crore net limit.
S para 5.5.1 :: following limits have been stipulated for index options at PAN level:
@INV/POS/714 | 2 | 1 | Extra short positions in an index
F FPI = Already at its index limits ; Holds = ₹900 crore of Indian shares ; Wants = Extra short index futures
Q Can it go further short?
+ Yes, up to the shares it holds
- No. The limits are absolute :: Extra exposure is allowed against holdings.
- Yes, with no upper limit :: It is capped by the value of its shares.
- Yes, up to the cash it holds :: Cash supports long positions, not short ones.
W Extra short index positions are allowed as long as they don't exceed the value of the shares held.
S para 5.5.3.1 :: shall not exceed (FutEq terms for Index options and gross notional terms for Index futures) the holding of stocks.
@INV/POS/715 | 3 | 1 | Extra long positions in an index
F FPI = Already at its index limits ; Holds = Treasury bills and cash ; Wants = Extra long index futures
Q What sets the size of the extra long position?
+ Its cash, G-Secs and T-bills
- The Indian shares it holds :: Shares support extra short positions.
- Its total global assets :: Only specified holdings count.
- Nothing. No extra is allowed :: Extra exposure is allowed against holdings.
W Extra long index positions can go up to the cash, government securities, treasury bills and similar instruments held.
S para 5.5.3.2 :: the holding of cash and cash equivalent, government securities, T-Bills and similar instruments.
@INV/POS/716 | 3 | 2 | The market shrank, not the position
F FPI's index futures position = Unchanged all day ; Market open interest = Fell sharply ; Result = FPI is now above 15% of the market
Q Is this a violation?
+ No. It is a passive breach
- Yes. It must be cut within an hour :: No such rule applies to passive breaches.
- Yes. The limit is checked every second :: A drop in the market's own figure is allowed for.
- No. FPIs have no index limit :: They do have one.
W If the market's open interest falls and the investor added nothing, going over the limit isn't a violation.
S para 5.5.2.5.3 :: Such cases of passive breaches shall not be considered as violation.
@INV/POS/717 | 2 | 1 | How options are measured
F Position = Long call options worth ₹100 crore of the index ; Delta = 0.5 ; Old habit = Count the full ₹100 crore
Q How much counts as open interest?
+ ₹50 crore
- ₹100 crore :: Options are now adjusted by delta.
- ₹200 crore :: Delta reduces the figure here.
- Nil, because options were bought :: Bought options count too.
W Open interest is now measured on a delta basis. A ₹100 crore call position with a delta of 0.5 counts as ₹50 crore.
S para 5.1.1 :: computing the net Delta adjusted open positions across … futures and options for an underlying at a given point in time.
"""
INTRA = """
@INV/POS/718 | 2 | 0 | Index options during the day
F Time = 11:30 am ; FPI's net index options position = ₹3,200 crore, delta-based ; Day-end plan = Down to ₹1,200 crore
Q Is the midday position within limits?
+ Yes. The daytime net limit is higher
- No. ₹1,500 crore applies all day :: ₹1,500 crore is the day-end limit.
- Yes. Only the day-end counts :: There is a daytime limit too.
- No. ₹1,000 crore applies in the day :: That was only a proposal.
W During the day the net limit is ₹5,000 crore. The ₹1,500 crore limit applies at the end of the day.
S para 4.1 :: Intraday Net position limit (FutEq basis) for each entity shall be ₹5,000 cr.
@INV/POS/719 | 2 | 1 | When the exchange looks
F Rule = Daytime limits on index options ; Trader hopes = Exchanges look only at noon ; Trading hours = Until 3:30 pm
Q How are the daytime limits checked?
+ Four or more random snapshots a day
- One snapshot at noon every day :: There are at least four, and the times are random.
- Only a check of the closing position :: Daytime positions are looked at as well.
- Reports sent by each FPI's custodian :: The exchanges do the checking.
W Exchanges take at least four random snapshots a day, and one must fall between 2:45 pm and 3:30 pm.
S para 4.3 :: through a minimum of four random snapshots during the trading day
@INV/POS/720 | 3 | 0 | A breach on expiry day
F Day = Index options expire today ; FPI's net position at 2:50 pm = ₹6,000 crore, delta-based ; Shares or cash held against it = None
Q What can follow, beyond questions from the exchange?
+ A penalty or extra deposit
- Nothing. Daytime breaches are ignored :: On expiry day they cost money.
- Automatic loss of FPI registration :: The rule sets a penalty or deposit.
- A ban on trading for one full year :: No such ban is in the framework.
W On other days a breach brings questions. On expiry day it also brings a penalty or an extra surveillance deposit.
S para 4.7 :: On the day of expiry of options contracts, the breaches of aforesaid position limits shall additionally attract penalty/additional surveillance deposit
@INV/POS/721 | 2 | 1 | Which contracts the daytime rule covers
F FPI = Holds only index futures ; Colleague says = "The ₹5,000 crore daytime limit applies to you" ; Options held = None
Q Is the colleague right?
+ No. It covers index options only
- Yes. It covers all derivatives :: The framework is limited to index options.
- Yes. It covers index futures and options :: Futures have their own limits.
- No. It covers single shares only :: It isn't about single shares.
W The September 2025 daytime framework applies to index options and nothing else.
S para 4.10 :: The aforesaid framework shall be restricted to index options only.
"""
CURR = """
@INV/CUR/722 | 2 | 1 | The currency limit that shrank
F FPI = Holds no Indian securities ; Desk note = "USD 100 million is allowed without exposure" ; Date = December 2026
Q How much can it hold in rupee currency derivatives?
+ USD 5 million
- USD 100 million :: That was the limit before November 2026.
- USD 20 million :: No such limit applies here.
- Nothing without Indian assets :: A small position needs no underlying.
W Since SEBI's November 2026 circular, only USD 5 million can be held without showing an underlying exposure. Older notes that say USD 100 million are out of date.
S para 5.3.3.1 :: without having to establish the existence of underlying exposure, up to a … single limit of USD 5 million equivalent of notional value (outstanding at any point), across all currency pairs involving INR, put together, and combined across all recognised stock exchanges.
@INV/CUR/723 | 3 | 2 | Splitting it across exchanges
F On exchange one = USD 3 million, dollar-rupee ; On exchange two = USD 3 million, euro-rupee ; Indian securities held = None
Q Is each position fine on its own?
+ No. Together they exceed USD 5 million
- Yes. Each exchange has its own limit :: All exchanges are added together.
- Yes. Each currency pair has its own limit :: All rupee pairs are added together.
- No. FPIs can only use one exchange :: They can use several.
W The USD 5 million limit covers all rupee pairs on all exchanges together. This FPI has USD 6 million.
S para 5.3.3.1 :: across all currency pairs involving INR, put together, and combined across all recognised stock exchanges.
@INV/CUR/724 | 3 | 1 | A big short in the dollar-rupee pair
F FPI = Holds USD 80 million of Indian shares ; Wants = A USD 12 million short position in rupee pairs ; Reason given = "We have the underlying"
Q Can it go USD 12 million short on the exchanges?
+ No. Short positions stop at USD 5 million
- Yes. Its shares cover the position :: Underlying shares help only with long positions.
- Yes, after telling its custodian :: Telling the custodian doesn't lift the cap.
- Yes, up to USD 80 million :: Holdings don't raise the short limit.
W An FPI's short positions in rupee pairs can't exceed USD 5 million. Having Indian securities lets it go further long, not short.
S para 5.3.3.2 :: FPIs shall ensure that their short positions at all stock exchanges across all contracts in FCY-INR pairs do not exceed USD 5 million.
@INV/CUR/725 | 2 | 1 | Hedging a mutual fund holding
F FPI = Holds units of Indian equity mutual funds ; Units worth = USD 30 million ; Wants = A USD 20 million long position in dollar-rupee
Q Do mutual fund units count as underlying exposure?
+ Yes. They count
- No. Only shares held directly count :: Fund units are named in the rule.
- No. Only government bonds count :: Debt, equity and fund units all count.
- Yes, but only debt fund units :: Equity fund units count too.
W To go long above USD 5 million, an FPI needs exposure in Indian debt or equity. Units of equity or debt mutual funds are included.
S para 5.3.3.4 :: FPIs shall be required to have an underlying exposure in Indian debt or equity securities, including units of equity/debt mutual funds.
"""
MC = """
@INV/CUR/726 | 2 | 1 | Who adds up the currency positions
F FPI = Trades currency derivatives on two exchanges ; Each exchange's clearing house = Sees only its own trades ; Designated bank = Needs the total
Q Who adds up the positions and tells the bank?
+ The FPI's custodian
- The FPI's stock broker :: The rule gives this job to the custodian.
- SEBI, at the end of each month :: SEBI doesn't do this.
- The larger of the two exchanges :: Each exchange sees only its own side.
W The custodian adds up the FPI's positions from all exchanges, sends them to the designated bank, and gives the value of the underlying holdings.
S Part C, para 13(vi) :: The custodian of the FPI shall aggregate the positions taken by the FPI on the currency derivatives segments of all the stock exchanges and forward such details to the designated bank of the FPI.
@INV/CUR/727 | 2 | 1 | Who is responsible for a currency breach
F FPI = Over its currency derivatives limit ; Its defence = "The exchange should have stopped us" ; Law involved = FEMA
Q Who carries the responsibility?
+ The FPI itself
- The exchange that took the trade :: Exchanges monitor, but the duty is the FPI's.
- The custodian that sent the data :: The custodian reports. It isn't the one liable.
- The clearing corporation :: It supplies the figures only.
W The duty to stay within the limits rests with the FPI. RBI can act against it under FEMA.
S Part C, para 13(vii) :: The onus of complying with the above provisions shall rest with the FPI
@INV/CUR/728 | 2 | 0 | Currency pairs without the rupee
F FPI = Wants to trade euro-dollar futures on an Indian exchange ; Pair = Doesn't involve the rupee ; Broker = Unsure if FPIs can
Q Can the FPI trade it?
+ Yes. Euro-dollar is allowed
- No. Only rupee pairs are open to FPIs :: Three cross-currency pairs are open too.
- No. Only in GIFT City :: It is allowed on domestic exchanges.
- Yes. Any currency pair is allowed :: Only the named pairs are.
W FPIs can trade futures and options in three cross pairs: euro-dollar, pound-dollar and dollar-yen.
S Part C, para 13(v) :: FPIs are allowed to take positions in the exchange traded cross-currency futures and option contracts in the EUR-USD, GBP-USD and USD-JPY currency pairs
@INV/CMD/729 | 2 | 0 | A family office in crude oil futures
F FPI = Family office ; Client-level limit in that contract = 1,000 lots ; Wants = 600 lots
Q How many lots can it hold?
+ 200
- 600 :: That is over its share of the limit.
- 1,000 :: The full client limit is for other FPIs.
- 500 :: The share is 20%, not half.
W Individuals, family offices and corporates get 20% of the client-level limit in a commodity contract. Other FPIs get the full client limit.
S Part C, para 14(iii) :: FPIs belonging to categories viz. individuals, family offices and corporates will be allowed position limit of 20 per cent of the client level position limit in a particular commodity derivative contract.
@INV/DBT/730 | 2 | 1 | The bond trading platform quota
F FPI = Trades corporate bonds in the secondary market ; Traded this quarter = ₹500 crore ; Through the exchange quote platform = ₹30 crore
Q Has it used the Request for Quote platform enough?
+ No. It needed ₹50 crore
- Yes. Any use of it is enough :: There is a 10% minimum.
- Yes. The minimum is 5% :: The minimum is 10%.
- No. It needed all ₹500 crore :: Only a part must go through it.
W At least 10% of an FPI's secondary market corporate bond trades, by value, must use the platform each quarter. 10% of ₹500 crore is ₹50 crore.
S Part C, para 9(iv) :: FPIs shall undertake at least 10% of their total secondary market trades in Corporate Bonds by value by placing/seeking quotes on the ‘Request for Quote’ platform of stock exchange, on a quarterly basis.
@INV/LIM/731 | 3 | 1 | Sharing out the excess
F Foreign buyers that day = 1,000 shares in all ; Above the sector limit = 400 shares ; This FPI bought = 250 shares
Q How many must this FPI sell?
+ 100
- 250 :: Only the excess is shared out.
- 400 :: The excess is split across all buyers.
- None, if it bought early in the day :: The time of purchase doesn't matter.
W The excess is spread evenly over the day's net foreign buyers. 400 out of 1,000 is 40%, and 40% of 250 is 100.
S Part C, para 2(O) :: the disinvestment of the breached quantity shall be uniformly spread across all foreign Investors/FPIs/NRIs which are net buyers of the shares of the scrip on the day of the breach.
@INV/LIM/732 | 3 | 1 | Undoing the trade
F Company = Foreign limit crossed by today's trades ; FPI asks = "Cancel our purchase instead" ; Trades = Done on the exchange
Q Can the exchange cancel the trades?
+ No. The trades stand
- Yes, at the FPI's request :: A request makes no difference.
- Yes, on the same day only :: Same-day cancellation isn't offered either.
- Yes, if SEBI is told first :: There is no cancelling for a limit breach.
W Trades that cross a foreign investment limit aren't cancelled. The buyers must sell the excess instead.
S Part C, para 2(X) :: There shall be no annulment of the trades which have been executed on the trading platform of the stock exchanges and which are in breach of the sectoral caps/aggregate FPI limits/aggregate NRI limits.
@INV/LIM/733 | 3 | 2 | Buying the morning after a breach
F Foreign limit crossed = Monday ; Breach found and announced = Tuesday evening ; This FPI bought = 300 shares on Tuesday morning
Q How much of Tuesday's purchase must it sell?
+ All 300 shares
- None. The breach was on Monday :: Purchases made before the announcement are caught too.
- Only its share of Monday's excess :: Sharing applies to buyers on the breach day.
- Half of it, 150 shares :: There is no half rule.
W By Tuesday the limit was already full. Foreign investors who bought that day must sell everything they bought.
S Part C, para 2(T) :: to disinvest their entire holding arising from purchases on T+1 day.
@INV/LIM/734 | 2 | 1 | Missing the sale window
F Company = Total FPI limit crossed ; FPI told to sell = 80 shares ; Five trading days later = Nothing sold
Q What happens to the matter now?
+ It goes to SEBI
- The company buys the shares back :: No such buyback is provided for.
- The depository sells them itself :: The depository doesn't sell for the FPI.
- The FPI gets five more days :: There is no second window.
W When FPIs don't sell the excess within five trading days, the matter is referred to SEBI.
S Part C, para 2(Y) :: the identified FPIs have failed to disinvest within 5 trading days, then the matter shall be referred to SEBI.
@INV/LIM/735 | 1 | 0 | Where the headroom is shown
F Company = Under a red flag ; FPI wants = To see how many shares foreigners can still buy ; Time = Before placing an order
Q Where can it look?
+ Depository and exchange websites
- The company's own annual report :: That is far too old for this.
- Only by writing to SEBI in Mumbai :: The figure is public.
- The FPI's own registration certificate :: It says nothing about headroom.
W Once a company is under a red flag, depositories and exchanges show the room left on their websites, and update it at the end of each day.
S Part C, para 2(K)(g) :: the depositories and exchanges shall display the available investment headroom, in terms of available shares, for all companies for which the red flag has been activated, on their respective websites.
@EXT/WRO/736 | 3 | 1 | Reporting a write-off
F FPI = Leaving India ; Shares = Can't be sold, so written off ; Custodian asks = How to report this
Q How does the custodian report it?
+ As a sale for nil
- As a gift to the company :: It isn't a gift.
- As an off-market transfer :: The shares don't move to anyone.
- It needs no reporting :: SEBI and RBI must both be told.
W Written-off securities are reported to SEBI and RBI as a sale trade with nil sale proceeds.
S Part C, para 18(ii) :: Securities written off should be reported to SEBI and RBI as sale trade with NIL sale proceeds.
@EXT/WRO/737 | 3 | 1 | Bonus shares after a write-off
F FPI's shares = Written off last year, still in a frozen account ; Company = Now issues bonus shares ; Custodian = Receives them
Q What happens to the bonus shares?
+ They stay in the demat account
- They go to SEBI's investor fund :: Only money goes there.
- They go to the former FPI :: It gave up all its rights.
- They are sent back to the company :: Nothing in the process says so.
W Cash benefits go to SEBI's investor protection fund. Benefits that aren't cash, such as bonus shares, collect in the demat account.
S Part C, para 18(vi) :: Non-monetary corporate benefits if received shall accumulate in the demat account.
"""
KYC = """
@ONB/KRA/738 | 2 | 1 | The default setting at the KRA
F FPI = Newly uploaded to the KYC Registration Agency (KRA) ; Consent setting = Never touched ; A broker = Wants to download the KYC file
Q Can the broker download it straight away?
+ No. Consent is on by default
- Yes. The default is no consent :: The default is "Yes", so consent is needed.
- Yes. Brokers never need consent :: All intermediaries go through the same step.
- No. Brokers can't use the KRA :: They can, once consent comes.
W The consent setting starts at "Yes". The FPI's representative gets an email and must approve before anyone new can download.
S Part B, para 6(b) :: Download Consent Flag – Yes / No (Default value is set as “Yes”)
@ONB/KRA/739 | 3 | 1 | An update that skips consent
F Custodian = Updates the FPI's KYC file ; Consent setting = Yes ; A broker = Downloaded the file last year
Q Does the broker need fresh consent to get the update?
+ No. Updates go out automatically
- Yes. Every download needs consent :: Past users get updates without it.
- Yes, after twelve months have passed :: There is no such time limit.
- No, but only if the FPI resets the setting :: The setting makes no difference here.
W When a KYC file changes, the KRA sends the new version to everyone who has uploaded, downloaded or changed it before, whatever the consent setting.
S Part B, para 6(f) :: even when the Download Consent Flag is set as “Yes” or otherwise.
@ONB/KRA/740 | 2 | 0 | After the account is closed
F FPI = Closed its account with a broker ; The broker = Still gets its KYC updates ; FPI wants = That to stop
Q What should be done?
+ Tell the KRA to delink the broker
- Wait. It stops by itself in a year :: It goes on until the KRA is told.
- Surrender the FPI registration :: That is far more than needed.
- Ask SEBI to delete the KYC file :: The file is still needed elsewhere.
W When an account is closed, the FPI or the intermediary tells the KRA to delink it, so the updates stop.
S Part B, para 6(g) :: the FPI or the intermediary shall inform KRA to delink the KYC of such FPI, so that unsolicited download request can be discontinued.
@ONB/KRA/741 | 1 | 1 | How many email addresses
F FPI = Wants consent requests sent to its manager and lawyer too ; Main address = Already recorded ; KRA form = Has room for more
Q How many addresses can be recorded in total?
+ Three
- One :: One is the minimum, not the maximum.
- Two :: One more is allowed.
- Any number :: There is a cap.
W Up to three email addresses can be recorded: one is compulsory and two are optional.
S Part B, para 6(a) :: Up to 3 email ids of the FPI can be recorded with 1 mandatory id and 2 optional email ids
@ONB/KYC/742 | 3 | 1 | The same entity's FDI account
F Entity = Registered as an FPI ; Also has = An FDI securities account in India ; Compliance team = Plans a separate, heavier KYC for FDI
Q Which KYC standard applies to the FDI account?
+ The FPI's own risk-based KYC
- A full Category II KYC every time :: It follows the entity's FPI standard.
- No KYC at all for FDI accounts :: KYC still applies.
- The KYC used for resident Indians :: The entity isn't resident.
W If the same entity is registered as an FPI, the FPI risk-based KYC also applies to its FDI, FVCI, depository receipt and convertible bond accounts.
S Part B, para 1, note x :: Existing risk based KYC requirement applicable to FPIs should also be made applicable to securities account of FDI, FVCI/DR and FCCB accounts/entities if the same entities are registered as FPIs.
@ONB/MIM/743 | 2 | 1 | A second manager, a second custodian
F Entity = Registered as an FPI with custodian A ; New registration = For another manager, with custodian B ; Asked = Must it fill everything in again?
Q What does custodian B need from the first registration?
+ A certified copy of the form
- Nothing. It must start afresh :: The earlier details can be reused.
- Custodian A's internal KYC notes :: The application form is what is passed on.
- SEBI's permission to share data :: No permission is needed.
W Custodian B gets a certified true copy of the first application form, from the investor or from custodian A.
S Part A, para 3(ii) :: the investor or existing custodian/DDP shall provide certified true copy of the application form to new custodian/DDP.
@ONB/IFS/744 | 2 | 1 | Two markets, one custodian to tell
F FPI = Trades in India's main market ; Plan = Also trade in GIFT City ; New approval needed = None
Q Whom must it keep informed?
+ Its custodian
- Nobody, as no approval is needed :: The custodian must still know.
- The Reserve Bank, every month :: No such report is asked for.
- Every company it holds :: Companies aren't told.
W An FPI that also trades in GIFT City keeps its funds and securities separate, and tells its custodian, who checks this.
S Part E, para iii :: Such FPIs shall keep their respective custodians informed about their participation in IFSC.
@ONB/IFS/745 | 2 | 1 | Paying for commodity trades in GIFT City
F FPI = Trades gold futures on a GIFT City exchange ; Offers = To settle in rupees ; Contract = Cash settled
Q Can the trades be in rupees?
+ No. Foreign currency only
- Yes. Rupees are always accepted :: The rule asks for foreign currency.
- Yes, if the custodian agrees :: The custodian can't waive it.
- No. Only in gold :: These contracts are settled in cash.
W Commodity derivatives for foreign investors in GIFT City must be in foreign currency.
S Part E, para iv(c) :: All the transactions shall be denominated in foreign currency only.
"""
PAN = """
@ONB/PAN/746 | 2 | 1 | A country with no tax number
F FPI = From a country that doesn't issue tax numbers ; PAN form = The tax number field is compulsory ; Date = October 2026
Q What goes in the field?
+ Ten zeros
- A made-up number of its own :: The clarification gives a fixed entry.
- The custodian's own PAN :: That belongs to someone else.
- Nothing. The FPI can't get a PAN :: The clarification solves this.
W The tax department told SEBI that the field can be filled with "0000000000" when no such number exists in the country.
S point 4 :: In cases where TIN or its equivalent is not applicable for a jurisdiction, the TIN field may be filled with “0000000000” value.
@ONB/PAN/747 | 2 | 1 | Who is the representative?
F FPI = Filling in the 2026 PAN form ; New field = Asks for an authorised representative ; FPI has = Nobody in India
Q Whose name can it give?
+ Whoever may sign its application form
- A chartered accountant it must appoint :: No new appointment is needed.
- The custodian's compliance officer :: The FPI's own signatory is enough.
- An Indian resident director of the FPI :: No resident is needed.
W The authorised signatory already named in the Common Application Form is enough, and no extra papers are needed for this.
S point 1 :: the name of Authorised Signatory (AS) as captured in the CAF*, who has been authorized by the FPI to sign the CAF shall suffice.
@ONB/PAN/748 | 3 | 1 | Is the signatory liable for tax?
F Person = Signs the FPI's application form ; PAN form = Names this person as representative ; Worry = "Will I owe the fund's tax?"
Q How far does the liability go?
+ Only the PAN application
- All the FPI's Indian tax :: The clarification rules this out.
- Tax for the first year only :: No tax liability is attached at all.
- Any penalty SEBI may impose :: It is limited to applying for PAN.
W Being named in that field makes the signatory responsible only for the PAN application.
S point 1 :: the liability of the AS named in the RA/AR field is solely limited to the purpose of applying for PAN.
@ONB/PAN/749 | 2 | 0 | No mobile number
F FPI = A fund with only an office landline ; PAN form = Mobile number is compulsory ; Staff = Won't share private numbers
Q What can the fund enter?
+ Its landline number
- An employee's private number :: That isn't needed.
- The custodian's helpline number :: The FPI's own number is used.
- Ten zeros :: That is for the tax number field.
W If the FPI has no mobile number, its landline number can go in that field.
S point 5 :: landline number can be provided (in place of mobile number) in the contact details.
"""
DSC = """
@ONB/DSC/750 | 1 | 1 | Getting a digital signature
F Applicant = Wants to sign the application form digitally ; Has = No Indian digital signature certificate ; Year = 2026
Q Where can it apply for one?
+ On the application portal itself
- Only in person at an Indian embassy :: No visit is needed.
- Only after the registration is granted :: It is meant for the registration itself.
- Nowhere. Foreign funds can't get one :: They can.
W Since January 2026, the Common Application Form portal also takes the application for a digital signature certificate.
S text of the release :: applicants can now directly apply for DSC while submitting CAF in the Portal.
"""
REG2 = """
@ONB/ELG/751 | 3 | 1 | A sovereign fund from an unlisted country
F Applicant = Sovereign wealth fund ; Its country's regulator = No IOSCO or SEBI agreement ; Government of India = Has approved the country
Q Can it register?
+ Yes. The approval is enough
- No. The regulator test has no exceptions :: Government investors have one.
- Yes, but only in Category II :: Government investors are Category I.
- No. It must use the FDI route :: The FPI route is open here.
W A government or government-related investor can register if India's government has approved its country, even without the usual regulator agreement.
S Regulation 4(d), proviso :: an applicant being Government or Government related investor shall be considered as eligible for registration, if such applicant is a resident in the country as may be approved by the Government of India;
@ONB/ELG/752 | 3 | 1 | A central bank outside the BIS
F Applicant = A country's central bank ; Not a member of = Bank for International Settlements (BIS) ; Country = Meets the other tests
Q Does the BIS membership matter?
+ No. Central banks are excused
- Yes. All banks need BIS membership :: That test is about other banks.
- Yes. It moves to Category II :: The category doesn't change for this.
- No. BIS isn't used in the rules :: It is used, for commercial banks.
W Other banks must come from a country whose central bank is a BIS member. A central bank applying for itself doesn't need to be one.
S Regulation 4(e), proviso :: a central bank applicant need not be a member of Bank for International Settlements;
@ONB/ELG/753 | 3 | 1 | An Indian mutual fund as investor
F Applicant = Fund in GIFT City ; One investor = Mutual fund registered with SEBI ; Officer says = "Residents can't invest in an FPI"
Q Can the mutual fund be an investor in the applicant?
+ Yes, on SEBI's conditions
- No. No resident can invest in it :: The rules make room for mutual funds.
- Yes, with no conditions at all :: SEBI can set conditions.
- No, unless it is 100% owner :: No such rule exists.
W Since December 2025, a mutual fund registered with SEBI can also be a constituent of an FPI, on conditions SEBI sets.
S Regulation 4(c), proviso :: may also be constituent of the applicant, subject to such conditions as may be specified by the Board from time to time:
@ONB/ELG/754 | 3 | 1 | Manager's money in a GIFT City retail scheme
F Applicant = Retail scheme in GIFT City ; Indian fund management entity = Wants to put in 8% ; Measured against = The scheme's assets under management
Q Is 8% allowed?
+ Yes. The cap is 10%
- No. The cap is 5% :: 5% was the old cap for one type of fund.
- No. Only funds for the rich qualify :: Retail schemes were added in December 2025.
- Yes. There is no cap :: There is one.
W A resident fund management entity can hold up to 10% of the assets of a GIFT City retail scheme that registers as an FPI.
S Regulation 4(c), proviso :: 10% of the Assets under Management in case the applicant is a Retail scheme;
@ONB/ELG/755 | 1 | 1 | A regulated status by definition
F Applicant = Fund set up in GIFT City ; Question on the checklist = "Is it appropriately regulated?" ; DDP = Unsure how to answer
Q What is the answer?
+ Yes. It is deemed to be
- No. GIFT City is outside SEBI :: The Regulations treat it as regulated.
- Only after RBI confirms it :: No confirmation is needed.
- Only if a foreign regulator agrees :: Its location in GIFT City is enough.
W The Regulations treat an applicant set up in an International Financial Services Centre as appropriately regulated.
S Regulation 5(b), Explanation :: An applicant incorporated or established in an International Financial Services Centre shall be deemed to be appropriately regulated.
@ONB/CAT/756 | 3 | 1 | The manager's promise
F Fund = Unregulated, from a FATF member country ; Its manager = Regulated and a Category I FPI ; Manager says = "We won't answer for the fund's acts"
Q Can the fund be Category I on this basis?
+ No. The manager must take responsibility
- Yes. The manager's registration is enough by itself :: An undertaking is needed as well.
- Yes, if the fund promises to behave well :: The promise must come from the manager.
- No. Unregulated funds are always in Category II :: They can be Category I with the right manager.
W An unregulated fund gets Category I through its manager only if the manager takes responsibility for everything the fund does.
S Regulation 5(a)(iv), proviso :: the investment manager undertakes the responsibility of all the acts of commission or omission of such unregulated fund;
@ONB/CAT/757 | 1 | 0 | A charity applies
F Applicant = Foreign charitable foundation ; Regulated = No ; Asks for = Category I
Q Which category fits?
+ Category II
- Category I :: Charities and foundations aren't on that list.
- Neither. Charities can't register :: They can.
- Category III :: FPIs have only two categories.
W Charitable organisations, endowments and foundations are listed under Category II.
S Regulation 5(b) :: endowments and foundations;
@ONB/GRV/758 | 2 | 1 | Stuck with the DDP
F Applicant = Unhappy with how the DDP reads a rule ; Application = Still open, not rejected ; DDP = Also unsure
Q Where can either of them go for an answer?
+ To SEBI
- To the Reserve Bank :: FPI registration is SEBI's subject.
- To the depository :: It can't interpret the Regulations.
- To another DDP :: Another DDP has no such authority.
W An applicant with a grievance, or a DDP with a question on what a rule means, can approach SEBI for instructions.
S Regulation 7(4) :: it may approach the Board for appropriate instructions.
@ONB/REJ/759 | 3 | 1 | Rejected on the merits
F Reason for rejection = DDP says the applicant isn't fit and proper ; Papers = Complete ; Letter received = 1 December
Q What can the applicant do?
+ Ask SEBI to look again within 30 days
- Nothing. The DDP's decision is always final :: SEBI can reconsider it.
- Ask SEBI to look again within 90 days :: The limit is 30 days.
- Appeal to the depository within 30 days :: The request goes to SEBI.
W A rejected applicant has 30 days from the letter to ask SEBI for reconsideration. This isn't open when the reason was technical, such as missing papers or fees.
S Regulation 8(3) :: within a period of thirty days from the date of receipt of communication under sub-regulation (2), apply to the Board for reconsideration of the decision
@ONB/CRT/760 | 1 | 1 | A new line on the certificate
F Certificate = Issued in December 2026 ; Compared with one from 2025 = It has an extra detail ; Applicant = A company
Q What was added in July 2026?
+ Its date of incorporation
- An expiry date for the certificate :: The certificate has no expiry date.
- Its bank account number :: That isn't on the certificate.
- The names of all its investors :: Investors aren't listed there.
W Since 7 July 2026, the certificate shows the FPI's date of birth, incorporation or formation.
S First Schedule, para IV :: The date of Birth/Incorporation/Agreement/Partnership or Trust Deed/Formation of Body of Individuals
@EXT/WRO/761 | 3 | 1 | Still holding shares after the last date
F FPI = Registration no longer valid ; Time given to sell = 360 days, now over ; Still holds = Shares in two companies
Q What happens to those shares?
+ They are treated as written off
- They become FDI automatically :: That applies to breaches of the 10% limit.
- The FPI gets another 360 days :: There is no second period.
- The custodian must buy them :: The custodian has no such duty.
W An FPI that lets its registration lapse and still doesn't sell in the time allowed is deemed to have written off the securities.
S Regulation 7(8) :: shall be deemed to have written off the securities in such manner as may be specified by the Board from time to time.
"""
REG4 = """
@INV/SEC/762 | 2 | 1 | Units of a Category II AIF
F FPI = Wants units of an Indian private credit fund ; Fund = Category II Alternative Investment Fund (AIF) ; Claimed route = The FPI list of permitted securities
Q Is a Category II AIF on that list?
+ No. Only Category III AIFs are
- Yes. All AIF units are on it :: The list names Category III only.
- Yes, up to 25% of the fund :: The 25% cap is for Category III funds.
- No. No AIF units are on it :: Category III units are.
W The FPI list covers units of REITs, InvITs and Category III AIFs. A Category II fund would need another foreign investment route.
S Regulation 20(1)(e) :: units of real estate investment trusts, infrastructure investment trusts and units of Category III Alternative Investment Funds registered with the Board;
@INV/SEC/763 | 2 | 0 | Indian Depository Receipts
F Security = Receipts listed in India, backed by a foreign company's shares ; FPI asks = Can we buy these? ; Broker = Has never been asked
Q Can the FPI buy them?
+ Yes. They are on the list
- No. The company is foreign :: These receipts are named in the list.
- No. Only residents can buy them :: FPIs can too.
- Yes, but only in GIFT City :: No such limit applies.
W Indian Depository Receipts are on the list of securities an FPI can buy.
S Regulation 20(1)(f) :: Indian Depository Receipts;
@INV/SLB/764 | 2 | 1 | Lending out shares
F FPI = Long-term holder of Indian shares ; Offer = Earn a fee by lending them ; Platform = SEBI's lending and borrowing framework
Q Can an FPI lend its shares this way?
+ Yes, within SEBI's framework
- No. FPIs can only borrow :: Lending and borrowing are both open.
- No. That would be short selling :: Lending isn't a short sale by the lender.
- Yes, by a private deal too :: It must be under SEBI's framework.
W An FPI can lend or borrow securities, as long as it follows SEBI's framework.
S Regulation 20(10) :: A foreign portfolio investor may lend or borrow securities in accordance with the framework specified by the Board in this regard.
@INV/BRK/765 | 2 | 1 | Answering a takeover offer
F Buyer = Has sent a takeover offer letter to all shareholders ; FPI = Wants to accept ; Broker = Not involved
Q Can the FPI accept without a stock broker?
+ Yes. Takeover offers are exempt
- No. All sales need a broker :: This one is on the exempt list.
- Yes, but only for small holdings :: Size doesn't matter.
- No. FPIs can't accept offers :: They can.
W Selling in response to a takeover offer letter is one of the exceptions to the rule that FPIs deal only through brokers.
S Regulation 20(4)(d)(ii) :: sale of securities in response to a letter of offer sent by an acquirer in accordance with the Securities and Exchange Board of India (Substantial Acquisition of Shares and Takeovers) Regulations, 2011;
@INV/BRK/766 | 2 | 1 | The government sells its stake
F Seller = Central Government, reducing its stake ; FPI = Wants to bid ; Adviser says = "You must go through a broker"
Q Does the broker rule apply?
+ No. These bids are exempt
- Yes. The broker rule has no gaps :: It has a list of exceptions.
- Yes, unless the FPI is a sovereign fund :: The exception is for every FPI.
- No. FPIs can't take part at all :: They can.
W A bid in a government share sale is exempt from the broker rule. It covers sales by the Central Government and State Governments.
S Regulation 20(4)(d)(vi) :: any bid for, or acquisition of, securities in response to an offer for disinvestment of shares made by the Central Government or any State Government;
@INV/BRK/767 | 2 | 1 | The electronic bond book
F Issue = Corporate bonds sold on an exchange's electronic book platform ; FPI = Wants to bid ; Broker = None appointed
Q Can the FPI use the platform without a broker?
+ Yes. It is an exempt channel
- No. Exchange platforms need a broker :: This platform is on the exempt list.
- Yes, but only for government bonds :: It is used for private placements of debt.
- No. FPIs can only buy listed bonds :: To-be-listed bonds are open to them as well.
W Deals on the exchanges' electronic book provider platform are exempt from the broker rule.
S Regulation 20(4)(d)(ix) :: transactions on the electronic book provider platform of recognised stock exchanges;
"""
REG6 = """
@DDO/REC/768 | 3 | 1 | How long a DDP keeps its files
F Client = Left six years ago ; Assistant says = "FPIs keep records for five years, so do we" ; Files = Registration records
Q Can the DDP destroy them?
+ No. A DDP keeps them at all times
- Yes. Five years have passed :: That period is for the FPI's own records.
- Yes, after telling the former client :: Telling the client isn't enough.
- No. The limit is exactly eight years :: No such limit is given for a DDP.
W The FPI's own records have a five-year period. The DDP's registration records must be kept at all times.
S Regulation 32(3) :: every designated depository participant shall preserve the books of accounts, physical or electronic records and documents specified in this regulation at all times.
@DDO/SBX/769 | 2 | 0 | Testing a new idea
F Firm = Wants to test a new onboarding product with real clients ; Problem = It doesn't fit the FPI Regulations ; Asks SEBI for = A two-year exemption
Q How long can the exemption be?
+ Twelve months at most
- Two years, as asked :: It can't go beyond twelve months.
- Six months at most :: The limit is twelve months.
- As long as the test runs :: There is a fixed limit.
W SEBI can exempt a firm from the Regulations for a sandbox test, but not for more than twelve months.
S Regulation 43A(1) :: for a period as may be specified but not exceeding twelve months, for furthering innovation
@OBL/RLX/770 | 3 | 1 | Is cost a good reason?
F FPI = Missed a rule ; Reason given = "Following it was expensive" ; Asks SEBI = To relax the rule
Q Is that a ground for relaxation?
+ No. Cost isn't one of the grounds
- Yes. SEBI looks at business hardship :: The Regulations give only two grounds.
- Yes, once the fee has been paid :: The fee doesn't replace the grounds.
- No. SEBI can never relax its rules :: It can, on two grounds.
W SEBI can relax a rule if the failure was beyond the FPI's control, or if the requirement is only procedural or technical.
S Regulation 43B(1) :: the non-compliance is caused due to factors beyond the control of the entity; or
"""
FEES = """
@FEE/REG/771 | 2 | 1 | When the first fee is paid
F Applicant = New Category II fund ; Applying in = February 2027 ; Form = Ready to submit, fee not yet paid
Q Must the fee come with the form?
+ No. It is due before the certificate
- Yes. No form is taken without it :: That was the rule until January 2027.
- No. It is due after the certificate :: It must be paid before the grant.
- No. It is due after the first trade :: Trading comes much later.
W From 3 January 2027 the fee is due before the certificate is granted. Until then it was due when the form was submitted.
S Second Schedule, Part A(1) :: prior to the grant of certificate of registration] to the designated depository participant.
@FEE/LAT/772 | 2 | 1 | Ten days late in Category I
F FPI = Category I ; Fee paid = 10 days after expiry ; Date = March 2027
Q What is the late fee?
+ ₹45,000
- ₹5,000 :: ₹500 a day is the Category II rate.
- ₹4,500 :: That is for a single day.
- ₹2,30,000 :: That is the registration fee.
W From 3 January 2027 a Category I FPI pays ₹4,500 for each day it is late. Ten days make ₹45,000.
S Second Schedule, Part A(4), proviso :: Rs. 4,500 in eligible foreign exchange equivalent] per day for Category I
@FEE/REM/773 | 3 | 1 | Passing on the first fee
F Fee received = Monday 1 February 2027 ; Certificate granted = Monday 15 February 2027 ; DDP asks = When does our five-day clock start?
Q From which date does it count?
+ 15 February, the grant date
- 1 February, the receipt date :: That is for later fees and late fees.
- 28 February, the month end :: The monthly cycle ends in January 2027.
- The date of the FPI's first trade :: Trading doesn't matter here.
W For a new registration, the DDP sends the fee to SEBI within five working days of granting the certificate. For later blocks, the clock starts when the fee is received.
S Second Schedule, Part A(5)(a) :: in the case of initial registration, within five working days from the date of grant of certificate of registration to the foreign portfolio investor
"""
SWG = """
@SWG/PEN/774 | 2 | 1 | A Japanese corporate pension fund
F Applicant = Japanese employees' pension fund ; Wants = SWAGAT-FI status as a pension fund ; DDP needs = Proof of its status
Q Whose approval can the DDP rely on?
+ Japan's health and labour ministry
- Only the Bank of Japan's approval :: The procedure points to the ministry.
- The Tokyo Stock Exchange's listing team :: A listing doesn't show pension status.
- Only a letter from India's own embassy :: No embassy letter is asked for.
W These funds are approved by the Ministry of Health, Labour and Welfare, and the DDP can rely on that approval.
S Annexure C, Japan :: DDPs can rely on the approval from Ministry of Health, Welfare and Labour to ascertain their status as a pension.
@SWG/PEN/775 | 3 | 1 | A UK pension fund behind a login
F Applicant = UK pension fund ; Regulator's website = Shows the entry only after a client login ; DDP = Can't check it alone
Q What can the fund give instead?
+ A certified copy of the web page
- Its login name and password :: Passwords should never be shared.
- A verbal confirmation by phone :: The DDP needs a document.
- Nothing. It can't qualify :: The procedure covers this case.
W The fund can give a certified copy of the website extract, showing the website address.
S Annexure C, United Kingdom :: client can furnish a certified copy of the website extract, containing the URL of the website, if the Custodian/DDP is not able to independently verify
@SWG/FEE/776 | 2 | 1 | Renewing both licences
F SWAGAT-FI = Holds an FPI and an FVCI registration ; Ten-year block = Ending ; FPI part of the renewal fee = USD 2,500
Q What does the operating procedure give as the total?
+ USD 2,600
- USD 5,000 :: That is for two fresh registrations.
- USD 2,500 :: The FVCI part is missing.
- USD 100 :: That is the FVCI part alone.
W The table in the procedure shows USD 2,500 for the FPI and USD 100 for the FVCI, so USD 2,600 plus taxes. The FPI part changes to rupees from 3 January 2027.
S Section 3, B(5) :: Renewal 2500 100 2600
"""
CMD = """
@CMD/ETC/777 | 2 | 1 | More than one broker
F FPI = Wants to trade delivery-based metal futures ; Brokers = Three trading members ; Agreement signed with = One of them
Q Can it use all three from 1 June 2027?
+ Yes. Only one takes over positions
- No. It must pick one broker for all trades :: Trading through several members is allowed.
- Yes, if all three sign the takeover agreement :: Only the designated member signs.
- No. FPIs can only trade directly on it :: They trade through members.
W An FPI can trade through several members. One designated member takes over any position left open before the delivery period.
S para 4.2.3(i)(c) :: the FPI may trade in non-cash settled commodity derivatives through multiple trading members; however, there shall be only one designated TM/TCM
@CMD/ETC/778 | 3 | 1 | The extra margin on day one
F Broker = Takes over an FPI's open position tonight ; Its margin need = Jumps at once ; Shortfall = On the first day only
Q Must it pay a margin penalty for that day?
+ Not necessarily. It may be waived
- Yes. Margin penalties are never waived :: The first day is treated differently.
- Yes, at double the normal rate :: No double rate exists here.
- No. The FPI must pay it instead :: The position is no longer the FPI's.
W When margins rise only because of a position taken over from an FPI, clearing corporations may leave out the penalty for the first day.
S para 2.4 :: may not be levied by clearing corporations for the first day.
@CMD/ETC/779 | 2 | 1 | The normal way out
F FPI = Holds delivery-based futures ; Delivery period = Starts on Friday ; Trader says = "We just let the broker take it over"
Q What is the main way out meant to be?
+ Closing or rolling over in time
- Letting the broker take it over :: That is only the safety net.
- Taking delivery of the goods :: FPIs don't take part in delivery.
- Asking SEBI for more time :: There is no such extension.
W The FPI should close or roll over its position itself, up to the close of the day before the delivery period. The takeover is only a safeguard.
S para 4.2.3(ii)(a) :: This voluntary square-off or rollover is, and shall remain, the primary mode of exit for FPIs from such expiring contracts.
"""
MF = """
@MF/NET/780 | 2 | 2 | One scheme buys and sells
F Scheme buys = Share A, ₹10 crore ; Scheme sells = Share C, ₹20 crore ; Date = May 2027, same settlement cycle
Q Can the scheme settle only the net money?
+ Yes. Both are one-way trades
- No. Funds always settle trade by trade :: Net settlement of money starts on 1 April 2027.
- Yes, and the shares are netted as well :: Shares still settle one by one.
- No. Only FPIs can settle net :: Mutual funds have their own framework.
W From 1 April 2027 a scheme can settle the net money for one-way trades. Buying only A and selling only C counts as one-way trading in each.
S para 3 :: it has been decided to permit net settlement of funds, at the level of an individual mutual fund scheme, for outright transactions undertaken in the cash segment of stock exchanges
@MF/NET/781 | 2 | 2 | Two schemes of one fund house
F Scheme one = Sells ₹50 crore of shares ; Scheme two = Buys ₹40 crore of shares ; Fund house wants = One net payment
Q Can the two be netted?
+ No. Netting stays inside a scheme
- Yes. They have the same trustee :: The trustee makes no difference.
- Yes, if the custodian is the same :: The custodian makes no difference.
- No. Schemes can't trade on one day :: They can.
W Money can be netted only within one scheme and one settlement cycle, never between schemes.
S para 7.2 :: No netting shall be permitted across different schemes of the same mutual fund.
@MF/NET/782 | 3 | 1 | Working out the scheme's payment
F Buys only = Share A, ₹1,000 ; Buys and sells = Share B, buy ₹1,000 and sell ₹2,000 ; Sells only = Share C, ₹2,000
Q How much must the scheme pay in under net settlement?
+ ₹1,000
- ₹2,000 :: That is the figure without netting.
- Nil :: Share B's purchase must still be paid for.
- ₹3,000 :: That is the money it receives.
W A and C are netted, so A needs no payment. B was bought and sold, so its ₹1,000 purchase is paid in full.
S Annexure, para 3.3 :: Security B has both buy and sell transactions and shall be excluded from netting.
@MF/NET/783 | 3 | 2 | Using what is left over
F One-way sales = ₹30 crore ; One-way purchases = ₹18 crore ; Another share = Bought ₹10 crore and also sold that day
Q Can the ₹12 crore left over pay for the ₹10 crore purchase?
+ No. That purchase is paid separately
- Yes. It is the same scheme's money :: The rule keeps these purchases apart.
- Yes, up to half of it :: No part of it can be used.
- No. The ₹12 crore goes to the trustee :: It is paid out to the scheme.
W Extra sale money can't be used for shares that were both bought and sold. Those purchases are funded on their own.
S para 8.2 :: such excess outright sale proceeds shall not be adjusted against non-outright purchase obligations.
@MF/NET/784 | 2 | 1 | Tax on netted trades
F Scheme = Nets its money from April 2027 ; Accountant asks = "Is tax now on the net amount?" ; Tax = Securities Transaction Tax
Q How is the tax charged?
+ On delivery, as before
- On the net amount only :: Netting changes the money flow, not the tax.
- Not at all on netted trades :: The tax still applies.
- At the intraday trading rate :: The trades are still delivery trades.
W Securities Transaction Tax and stamp duty are still charged on a delivery basis.
S para 9.2 :: Securities Transaction Tax and stamp duty shall continue to be charged on delivery basis, as applicable.
@MF/NET/785 | 2 | 1 | Who keeps the trail
F Scheme = Uses net settlement ; Auditor asks for = Gross amounts, net amounts and the trades left out ; Fund house = Points to someone else
Q Who must keep that audit trail?
+ The custodian
- The stock exchange :: The circular gives this to the custodian.
- The registrar :: The registrar handles unit holders.
- SEBI :: SEBI doesn't keep a scheme's records.
W The custodian keeps a clear trail of gross obligations, netted obligations and the trades that were excluded.
S para 10.2 :: The custodian shall maintain a clear audit trail of gross obligations, netted fund obligations and excluded non-outright transactions.
@MF/NET/786 | 2 | 1 | Futures in the mix
F Scheme = Sold shares in the cash market ; Also owes = Money on index futures ; Wants = To net the two
Q Can the futures payment be netted?
+ No. Derivatives are left out
- Yes. Both belong to one scheme :: The type of trade matters too.
- Yes, if they settle on the same day :: The day makes no difference.
- Only for index futures :: No derivatives are included.
W The framework covers only one-way cash market trades. Derivatives, securities lending and short sales are outside it.
S para 6 :: shall not apply to transactions such as derivative transactions, securities lending and borrowing transactions, short sale-related transactions
@MF/NET/787 | 1 | 1 | Who writes the detailed standards
F Circular = Net settlement for mutual funds ; Still needed = File formats, cut-off times and exception steps ; Start date = 1 April 2027
Q Who draws up these standards?
+ AMFI, with others in the market
- Each fund house on its own, without others :: There is one common standard.
- The custodians' forum acting on its own :: That forum did this for FPIs.
- The Reserve Bank, with the tax department :: This is a SEBI framework.
W The mutual fund industry body, AMFI, writes them in consultation with clearing corporations, exchanges and custodians.
S para 11.1 :: Implementation standards for this framework shall be formulated by AMFI in consultation with recognised Clearing Corporations, recognised Stock Exchanges, custodians and other relevant stakeholders.
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
R, r = "SEBI (Foreign Portfolio Investors) Regulations, 2019, ", "FPI Regs 2019, "
M, m = "SEBI FPI Master Circular 30 May 2024, SEBI/HO/AFD/AFD-PoD-2/P/CIR/P/2024/70, ", "Master Circular (30 May 2024) "
c = lambda name, no: ("SEBI circular " + name + ", " + no + ", ", "SEBI circular " + name + ", " + no + ", ")
CASES = (P(DERIV, "IV", *c("29 May 2025 (equity derivatives limits)", "SEBI/HO/MRD/TPD-1/P/CIR/2025/79"), "CADBBDACDBAC")
       + P(INTRA, "IV", *c("1 Sep 2025 (intraday index options limits)", "SEBI/HO/MRD/TPD/CIR/P/2025/122"), "BDCA")
       + P(CURR, "IV", *c("5 Nov 2026 (currency derivatives limits)", "HO/(561)2026-MRD-POD2/I/25177/2026"), "CADB")
       + P(MC, "IV", M, m, "ADBCCABDDCAB")
       + P(KYC, "II", M, m, "BCADDABC")
       + P(PAN, "II", "SEBI press release 15 May 2026 (PAN for FPIs), PR No. 30/2026, ", "SEBI press release 15 May 2026, PR No. 30/2026, ", "DBAC")
       + P(DSC, "II", "SEBI press release 8 Jan 2026 (digital signatures), PR No. 03/2026, ", "SEBI press release 8 Jan 2026, PR No. 03/2026, ", "B")
       + P(REG2, "II", R, r, "ACDBBDCADCAB")
       + P(REG4, "IV", R, r, "CBDADC")
       + P(REG6[:REG6.index("@OBL")], "VI", R, r, "BD") + P(REG6[REG6.index("@OBL"):], "V", R, r, "A")
       + P(FEES, "FEE", R, r, "CAB")
       + P(SWG, "SW", "SWAGAT-FI Standard Operating Procedure, May 2026, ", "SWAGAT-FI SOP, May 2026, ", "DBC")
       + P(CMD, "VI", *c("27 Nov 2026 (non-cash settled commodity derivatives; effective 1 Jun 2027)", "HO/47/16/13(17)2026-MRD-POD1/I/26650/2026"), "ACD")
       + P(MF, "MF", *c("5 Nov 2026 (net settlement for mutual funds, from 1 Apr 2027)", "HO/24/13/(1)2026-IMD-POD-2/I/25242/2026"), "BDACCABD"))
