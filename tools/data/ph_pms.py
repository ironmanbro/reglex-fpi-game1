"""Portfolio management cases for product heads, December 2026. Format: cards2.py.
Cards on the Master Circular of July 2025 apply today. Cards that reuse an existing case rest on the 2026 regulations, in force from 1 April 2027."""
import os, runpy
TEXT = """
%pmsmc para 2.5.1.1 :: the first single lump- sum investment amount received as funds or securities from clients should not be less than ₹50 Lakh
@2|1|C|Fifty lakh in five parts
F Client = Not accredited ; Plan = ₹10 lakh a month for five months ; Total = ₹50 lakh
Q Is there a problem with opening the account on this plan?
+ Yes. The first payment itself must be ₹50 lakh
- No. The total reaches ₹50 lakh :: The minimum is on the first single amount, not on the total.
- No, if the plan is in the agreement :: The agreement can't lower the minimum.
- Yes. ₹50 lakh a year is needed :: There is no yearly minimum.
W The first single lump sum, in money or securities, has to be ₹50 lakh.
%pmsmc para 2.5.1.2 :: Portfolio Managers shall not organize investment portfolios as ‘Schemes’ akin to Mutual Fund Schemes while marketing their services to clients.
@2|1|E|A familiar kind of brochure
F Brochure headline = "Growth Scheme, now open for units at ₹10" ; Sender = A portfolio manager
Q What is wrong with it?
+ It sells the portfolio like a mutual fund scheme
- It leaves out the fund's expense ratio :: A PMS has no scheme expense ratio to show.
- It should say the units are ₹100 each :: A PMS has no units at all.
- Nothing, if the returns shown are true :: The form of the offer is the problem.
W Portfolio managers can't market portfolios as schemes in the way mutual funds do.
%pmsmc para 2.2.2.4 :: Portfolio Managers shall reconcile the client-wise funds with the funds in the aforesaid bank account on daily basis.
@2|1|N|Matching the pooled account
F Client money = Held together in one separate bank account ; Records = Kept client by client ; Reconciled = Every Friday
Q Is the reconciliation too rare?
+ Yes. It has to be done every day
- No. Weekly is the usual standard :: The circular asks for daily matching.
- No. Client statements go out monthly :: Statements are monthly at least, but matching is daily.
- Yes. Client money can't share an account :: It can, with separate records and daily matching.
W A common client bank account is allowed only with client-wise records that are matched daily.
%pmsmc para 2.2.2.2 :: Portfolio Managers shall not use the funds of one client for another client
@2|2|C|Just until tomorrow
F Client A = Buy trade settles today, money arrives tomorrow ; Client B = Has spare cash in the common account ; Desk's idea = Use B's cash for one day
Q Can the desk do this?
+ No. One client's money can't serve another
- Yes, if B is paid interest for the day :: Paying for it doesn't make it allowed.
- Yes. The money never leaves the account :: It would still be used for someone else.
- No. It needs the principal officer's approval :: No approval can allow it.
W Even in a common account, each client's money is used only for that client.
%pmsmc para 2.3.3 :: At the time of on-boarding of clients directly, no charges except statutory charges shall be levied.
@2|1|C|Walking in without a distributor
F Client = Comes to the manager directly ; Bill on day one = Stamp duty, and an "account opening charge" of ₹10,000
Q Which charge has to go?
+ The account opening charge
- Both of them :: Stamp duty is a statutory charge, so it can stay.
- The stamp duty :: That is statutory and allowed.
- Neither, as both are in the agreement :: The agreement can't add a charge at direct entry.
W A client who comes in directly pays only statutory charges at that point.
%pmsmc para 2.4.1.2 :: Pay fees or commission to distributors only on trail-basis.
@2|1|T|Paying the distributor up front
F Client's money = ₹2 crore ; Distributor's deal = 1 per cent on day one, nothing later ; Paid by = The portfolio manager
Q Does the deal break a rule?
+ Yes. Commission can only be a trail
- No. The manager pays it, not the client :: Who pays doesn't settle how it is paid.
- No. 1 per cent is a modest rate :: The rate isn't the issue. The timing is.
- Yes. Portfolio managers can't pay distributors :: They can, on a trail basis.
W Distributors are paid only over time, and only out of the fees the manager has received.
@3|2|T|Paying the distributor from the wrong pocket
F Distributor's deal = 0.4 per cent a year for as long as the client stays ; Client = Told about it ; Paid from = The client's account, as a separate charge
Q What is wrong with the deal?
+ It has to come out of the manager's own fee
- It has to be paid once, on day one :: A yearly trail is the right form.
- It has to be below 0.25 per cent a year :: The circular has no such number.
- Nothing. It is a trail and it was disclosed :: Those parts are right, but the source is wrong.
W Any commission is paid only from the fees the portfolio manager receives.
%pmsmc para 2.4.1.6 :: within 15 [calendar] … days from the end of every financial year, a self-certification is also received from distributors
@3|1|N|The distributors' yearly promise
F Financial year ended = 31 March 2026 ; Needed = Each distributor's own certificate on the Code of Conduct
Q By when should the manager have it?
+ 15 April 2026
- 30 April 2026 :: The time is 15 calendar days.
- 30 May 2026 :: Sixty days is for the manager's own compliance certificate.
- 30 September 2026 :: Six months is for the net worth certificate.
W Distributors certify their own compliance within 15 calendar days of the year's end.
%pmsmc para 2.4A.1 :: Any person or entity involved in the distribution of portfolio management services shall obtain registration with APMI.
@2|1|C|A mutual fund distributor steps across
F Distributor = Registered with AMFI ; Wants to sell = A portfolio management service ; APMI registration = None
Q Can it start?
+ No. It needs APMI registration too
- Yes. AMFI registration covers all products :: That one is for mutual funds.
- Yes, if the portfolio manager vouches for it :: The manager must check the registration exists.
- No. It needs SEBI registration as an adviser :: The rule asks for registration with APMI.
W Anyone who distributes portfolio management services registers with APMI.
%pmsmc para 2.6.2.4 :: Deviations, if any, shall be on account of exigency only and require prior written approval of the Principal Officer and Compliance officer
@3|2|E|A change after the order was placed
F Order = 1,000 shares, 500 each for A and B ; Final allocation = 700 to A and 300 to B ; File note = "Approved by the fund manager by phone, next day"
Q What is missing from the file?
+ Written approval beforehand by two officers
- The clients' consent to the new split :: The circular looks to the manager's own approvals.
- Approval by the board of the company :: The board approves the policy, not each change.
- Nothing. The fund manager can change the split :: A change needs an emergency and two approvals.
W A change from the planned split needs prior written approval of the principal officer and the compliance officer, with reasons.
%pmsmc para 2.7.2.2.2 :: Mobile phones or any other communication devices other than the recorded telephone lines shall not be allowed inside the dealing room.
@2|1|C|Phones on silent
F Dealing room rule = "Mobiles allowed, on silent" ; Orders = Placed only on recorded lines
Q Is the room's rule good enough?
+ No. Mobiles can't come into the room
- Yes. Orders are on recorded lines :: That is needed, but mobiles are barred as well.
- Yes, if calls are logged by hand :: A log doesn't make them allowed.
- No. Orders have to be placed by email :: Recorded lines are fine.
W Only recorded lines are allowed in the dealing room.
%pmsmc para 2.7.3.1 :: Portfolio Managers with assets under management of INR 1000 crores or more under discretionary and non-discretionary services, shall have in place an automated system
@3|3|N|Do we need the automated system?
F Discretionary assets = ₹620 crore ; Non-discretionary assets = ₹450 crore ; Advisory assets = ₹900 crore ; Orders = Managed on spreadsheets
Q Must it have an automated order system?
+ Yes. ₹1,070 crore counts, over the line
- No. Discretionary assets alone are below ₹1,000 crore :: Non-discretionary assets are added.
- Yes. ₹1,970 crore counts, over the line :: Right outcome, wrong sum. Advisory assets aren't counted.
- No. The rule starts at ₹5,000 crore :: It starts at ₹1,000 crore.
W Discretionary and non-discretionary assets are added: ₹1,070 crore, above ₹1,000 crore.
@3|2|T|The same firm, a different mix
F Discretionary assets = ₹620 crore ; Non-discretionary assets = ₹150 crore ; Advisory assets = ₹1,200 crore ; Orders = Managed on spreadsheets
Q Must it have an automated order system?
+ No. Only ₹770 crore counts
- Yes. Its assets are ₹1,970 crore in all :: Advisory assets are left out.
- No. Only ₹620 crore counts :: Right outcome, wrong sum. Non-discretionary is added.
- Yes. Every portfolio manager must have one :: The rule starts at ₹1,000 crore.
W Advisory assets don't count, so the total is ₹770 crore and the rule isn't triggered.
%pmsmc para 2.9.2 :: Portfolio Managers shall mandatorily use valuation services obtained only from one or more of such empanelled valuation agencies for the purpose of valuation of debt and
@3|1|C|Who prices the bonds?
F Portfolio = Corporate bonds ; Price used = The average of three dealers' quotes ; Agency on APMI's panel = Not used
Q Is the pricing acceptable?
+ No. It has to come from an agency on the panel
- Yes. Three quotes are better than one :: The circular doesn't leave the source open.
- Yes, if an auditor checks it each year :: An audit doesn't replace the source.
- No. The custodian has to set the price :: The rule names empanelled valuation agencies.
W Debt prices come from valuation agencies empanelled by APMI. The manager stays responsible for a fair value.
%pmsmc para 3.1.2 :: at least 10% (by value) of their secondary market trades in CBs in current month and immediate preceding two months
@3|3|N|Ten per cent on the platform
F Bond trades in March = ₹40 crore ; In April = ₹30 crore ; In May = ₹30 crore ; Through the request-for-quote platform = ₹4, ₹2 and ₹5 crore
Q Does the manager pass the test for May?
+ Yes. ₹11 crore of ₹100 crore, over three months
- No. April was below 10 per cent :: The three months are taken together.
- Yes. May alone was above 10 per cent :: Right outcome, wrong test. It is a three-month figure.
- No. The platform must carry 25 per cent :: The level is 10 per cent.
W The test looks at the current month and the two before it: 11 per cent.
@3|2|T|The same trades, one weak month
F Bond trades in March = ₹40 crore ; In April = ₹30 crore ; Platform share = ₹1, ₹2 and ₹5 crore ; In May = ₹30 crore
Q Does the manager fail the test for May?
+ Yes. It is ₹8 crore of ₹100 crore
- No. May alone was above 10 per cent :: One good month isn't enough.
- Yes. March alone was below 10 per cent :: Right outcome, wrong test. The three months are added.
- No. Two of the three months are close enough :: The total decides.
W Over the three months it is only 8 per cent, below the 10 per cent needed.
%pmsmc para 3.1.1.3 :: All transactions in CBs wherein Portfolio Managers is on both sides of the trade shall be executed through RFQ in OTO mode.
@3|1|C|Portfolio manager to portfolio manager
F Trade = Corporate bonds ; Buyer and seller = Both portfolio managers, agreed between them ; Plan = Settle it off the platform
Q How should it be done?
+ On the request-for-quote platform, one to one
- Off the platform, as the price is agreed :: Such trades have to go through the platform.
- On the platform, but only one to many :: One to one is the mode for this trade.
- Through a broker, with a contract note :: The mode of trade is laid down.
W When both sides are portfolio managers, the bond trade goes through the platform in one-to-one mode.
%pmsmc para 3.2.3 :: The total exposure of the portfolio client in derivatives should not exceed his portfolio funds placed with the Portfolio Manager
@2|1|N|Futures against the portfolio
F Client's portfolio = ₹80 lakh ; Derivatives exposure planned = ₹70 lakh ; Agreement = Allows derivatives
Q Is the plan over the limit?
+ No. Exposure can go up to ₹80 lakh
- No. The agreement allows derivatives :: It can, but only up to the portfolio's size.
- No. Only the margin counts :: The limit is on exposure, not on margin.
- Yes. Clients can't use derivatives at all :: They can, on recognised exchanges.
W A client's derivative exposure can't be more than the funds placed with the manager. It should invest, not borrow.
%pmsmc para 3.3.2.1 :: Portfolio Managers shall appoint SEBI registered Custodians before dealing in Exchange Traded Commodity Derivatives.
@2|1|T|Advisory on paper, commodities in practice
F Manager = Discretionary ; New plan = Exchange traded commodity derivatives for clients ; Custodian = To be appointed next quarter
Q Can the trading start now?
+ No. The custodian has to be appointed first
- Yes. No goods will be held at first :: The circular asks for the custodian beforehand.
- Yes, if clients sign an addendum :: The addendum is also needed, but it isn't enough.
- No. Portfolio managers can't trade commodities :: They can, on exchanges, for clients.
W A SEBI-registered custodian comes before any dealing in commodity derivatives.
%pmsmc para 3.3.2.5 :: The responsibility of liquidating the physical goods shall be with the Portfolio Manager.
@2|1|C|Who sells the copper?
F Client's contract = Settled by delivery ; Goods = Copper, in an approved warehouse ; Client = "It's my copper, but you sort it out"
Q Who has to sell the goods?
+ The portfolio manager, in the agreed time
- The custodian, as it holds them :: Holding them doesn't make it the seller.
- The client, as the owner :: The circular puts it on the manager.
- The exchange, in its next auction :: The exchange has no such duty.
W The portfolio manager has to sell the goods as early as possible, within the time agreed with the client.
%pmsmc para 3.4.2 :: Equity 15% 25% … Equity + Debt + Hybrid 30%
@3|3|N|Shares of one sister company
F Client's assets = ₹2 crore ; Shares of one associate = ₹36 lakh ; Other associates = None ; Client's consent = Given
Q Is the holding over a limit?
+ Yes. One associate stops at ₹30 lakh
- No. All associates together can reach ₹50 lakh :: That is the total. One associate has a lower limit.
- No. The client has agreed :: Consent is needed, but it doesn't lift the limit.
- Yes. One associate stops at ₹20 lakh :: The limit is 15 per cent, not 10.
W One associate's equity is limited to 15 per cent of the client's assets: ₹30 lakh.
@3|2|T|Three sisters, shares and bonds
F Client's assets = ₹2 crore ; Associates' shares = ₹40 lakh, over three companies ; Associates' bonds = ₹26 lakh, over three companies ; Client's consent = Given
Q Are the holdings over a limit?
+ Yes. Together they can't pass ₹60 lakh
- No. Shares are under 25 per cent and so are bonds :: Each passes alone, but they have a joint limit.
- Yes. The shares can't pass ₹30 lakh :: 15 per cent is for one associate, not for several.
- No. The joint limit is ₹1 crore :: The joint limit is 30 per cent.
W Shares, debt and hybrids of all associates together stop at 30 per cent: ₹60 lakh. This client has ₹66 lakh.
%pmsmc para 3.4.3 :: not to any investments in the Mutual Funds.
@3|1|T|Units of the group's mutual fund
F Client's assets = ₹2 crore ; Holding = ₹90 lakh in units of a mutual fund run by the manager's group ; Plan = Direct
Q Does the 30 per cent limit on associates apply?
+ No. It covers shares and debt, not fund units
- Yes. The fund house is an associate :: The limit is on direct holdings of securities of associates.
- Yes. 45 per cent is above the limit :: The limit doesn't apply to these units.
- No. The limit applies only to unlisted shares :: Listed ones count too. Fund units don't.
W The limits on associates don't apply to investments in mutual funds.
%pmsmc para 3.4.4 :: Hybrid securities includes units of Real Estate Investment Trusts (REITs), units of Infrastructure Investment Trusts (InvITs), convertible debt securities
@3|1|T|Which box does the REIT go in?
F Rule = Portfolio manager's limits on associates ; Holding = Units of a REIT run by an associate
Q How is it classed for these limits?
+ As a hybrid security
- As equity, as in mutual funds :: Mutual funds now treat REITs as equity-related. This circular says hybrid.
- As debt, as it pays regular income :: Regular income doesn't make it debt.
- As a fund unit, outside the limits :: Only mutual fund investments are outside.
W For a portfolio manager's associate limits, REIT and InvIT units are hybrids. Mutual fund rules class REITs differently.
%pmsmc para 3.5.1 :: Portfolio Managers shall obtain a one-time prior positive consent of client in the format specified
@3|1|C|The client who didn't reply
F Request sent = "We may buy our group's shares. Tell us if you object" ; Client = Hasn't answered in 30 days
Q Can the manager buy group shares for this client?
+ No. The client has to say yes
- Yes. Silence after 30 days is consent :: The consent must be positive.
- Yes, within 15 per cent :: The limit applies after consent, not in place of it.
- No. Consent is needed for each purchase :: One prior consent is enough, once it is given.
W A clear yes is needed once, before the first such investment.
%pmsmc para 3.5.7 :: a rebalancing of the portfolio shall be completed by Portfolio Managers within a period of 90 [calendar] … days from the date of such breach.
@3|2|T|The price pushed it over
F Associate's shares = 14 per cent of the client's assets when bought ; Now = 17 per cent, after a rise ; Waiver from the client = None
Q What does the manager have to do?
+ Bring it back within 90 days
- Nothing, as it was a passive breach :: A passive breach has to be put right, unless the client waived it.
- Bring it back within 30 days :: Thirty days is for some AIFs, not for PMS.
- Sell the whole holding at once :: Only the excess has to go.
W A passive breach is rebalanced within 90 calendar days.
@3|2|T|The same breach, a different client
F Associate's shares = 14 per cent when bought, now 17 per cent ; Cause = Only the rise in price ; Client's consent form = Waives the rebalancing of passive breaches
Q What does the manager have to do?
+ Nothing now. The client's waiver covers it
- Bring it back within 90 days :: That applies when there is no waiver.
- Get a new waiver for this breach :: The waiver is given beforehand, in the consent form.
- Bring it back, as limits can't be waived :: Passive breaches can be.
W A client can give an informed, prior consent to waive rebalancing after a passive breach. The breach is still recorded.
%pmsmc para 3.6.2 :: Portfolio Managers offering discretionary portfolio management services shall not make any investment in below investment grade securities.
@2|1|T|High yield, manager decides
F Service = Discretionary ; Bond = Listed, rated below investment grade ; Client = Asks for higher income
Q Can the manager buy it?
+ No. Junk bonds are barred in this service
- Yes, up to 10 per cent of assets :: 10 per cent is for unlisted unrated paper in the other service.
- Yes, if the client signs for the risk :: Consent doesn't lift the bar.
- No. It can buy it only if it is unlisted :: Unlisted wouldn't help either.
W In discretionary services, nothing below investment grade can be bought.
%pmsmc para 3.6.3 :: Portfolio Manager may invest up to 10% of the assets under management of such clients in unlisted unrated securities of issuers other than associates/related parties of Portfolio Manager.
@3|2|T|No rating, client decides
F Service = Non-discretionary ; Client's assets = ₹5 crore ; Bond = Unlisted and unrated, ₹40 lakh ; Issuer = Not related to the manager
Q Can the manager buy it for the client?
+ Yes. It is under 10 per cent of the assets
- No. Unrated paper is barred in every service :: This service has a 10 per cent window.
- Yes. Unlisted paper can go to 25 per cent :: 25 per cent is the total for unlisted. The unrated part stops at 10.
- No. The issuer has to be listed :: The window is for unlisted unrated paper.
W Non-discretionary clients can hold up to 10 per cent in unlisted unrated paper of outsiders: ₹50 lakh here.
@3|3|T|The same bond from a sister company
F Service = Non-discretionary ; Client's assets = ₹5 crore ; Bond = Unlisted and unrated, ₹40 lakh ; Issuer = An associate of the manager
Q Can the manager buy it for the client?
+ No. The window is closed to associates
- Yes. It is under 10 per cent of the assets :: The size is fine, but the issuer isn't.
- Yes, with the client's consent :: Consent can't open unrated paper of associates.
- Yes. It is under the 15 per cent limit :: That limit is for rated debt of associates.
W Unrated paper of an associate can't be bought in any service.
%pmsmc para 3.7.1 :: shall not be applicable for advisory portfolio management services, co-investment portfolio management services
@3|1|C|Do the associate limits reach advice?
F Service = Advisory only ; Advice = Buy bonds of the manager's sister company ; Client's assets = ₹3 crore, 20 per cent in that company
Q Does the 15 per cent limit apply?
+ No, but the conflict has to be disclosed
- Yes. It applies to every service :: Advisory and co-investment services are let off.
- No, and nothing needs to be said :: The conflict of interest must be disclosed.
- Yes, unless the client is accredited :: Accreditation isn't the test here.
W Advisory clients are outside the limits, but the manager must disclose the conflict, and the credit rating.
%pmsmc para 4.1.1 :: change in control of the Portfolio Manager, Principal Officer, fees charged, charges associated with the services offered, investment approaches offered
@2|1|C|Is this change material?
F Change = A new investment approach is offered to clients ; Everything else = The same
Q Is this a material change to the Disclosure Document?
+ Yes. Investment approaches are on the list
- No. Only a change in control counts :: The list is longer than that.
- No. It adds a choice and takes nothing away :: Adding an approach is still a material change.
- Yes, but only if the fee goes up :: The approach itself is on the list.
W Changes in control, principal officer, fees, charges or investment approaches are material.
%pmsmc para 4.2.2 :: It is felt that every client should have the prerogative to question the decision of portfolio manager and the exercise of discretion by him.
@3|1|E|Final, and never to be questioned
F Agreement says = "The manager's decision is final and can never be called in question" ; Client = Suspects a conflict of interest
Q What is wrong with the clause?
+ It leaves out fraud, conflict and gross negligence
- It should apply only after the agreement ends :: The timing isn't the fault.
- It should need the client's signature on that page :: A signature doesn't cure it.
- Nothing. Discretion means the manager decides :: The client can still question some decisions.
W Good-faith decisions can be made final, except on grounds of bad faith, fraud, conflict of interest or gross negligence.
%pmsmc para 4.3.1 :: The fees and charges shall be shown for 3 scenarios viz. when the portfolio value increases by 20%, decreases by 20% or remains unchanged.
@2|1|E|The fee example with one happy ending
F Annexure on fees = One example ; Sample portfolio = ₹50 lakh ; Growth shown = Up 20 per cent
Q What is missing?
+ The cases where value falls or stays flat
- A sample portfolio of ₹1 crore :: The sample is ₹50 lakh.
- A case where value doubles :: The circular uses a 20 per cent rise.
- Nothing. The example uses the right numbers :: Two of the three cases are missing.
W Fees are shown for three cases: up 20 per cent, down 20 per cent and unchanged.
%pmsmc para 4.3.4 :: handwritten, in case the client is on-boarded through physical mode.
@3|2|T|A note in the client's own hand
F Client = New, signing on paper ; Fee annexure = Signed ; Line saying "I have understood the fees" = Printed by the manager
Q Is the annexure in order?
+ No. On paper the client writes that line by hand
- Yes. The client's signature is enough :: The added note is also needed.
- Yes. A printed line is clearer :: On paper it must be handwritten.
- No. The line has to be typed by the client :: Typing is for digital sign-up.
W On paper the client handwrites the note. In digital sign-up it is typed or written on the screen.
%pmsmc para 5.1.2 :: within 7 working days of the end of each month
@2|0|N|The monthly report
F Month ended = Tuesday 30 June 2026 ; Holidays = Only weekends
Q What is the last day to upload the report to SEBI?
+ Thursday 9 July
- Tuesday 7 July :: That is seven calendar days. The rule counts working days.
- Friday 10 July :: Seven working days end on the 9th.
- Wednesday 15 July :: The time is shorter than 15 days.
W Seven working days from 1 July: 1, 2, 3, 6, 7, 8 and 9 July.
%pmsmc para 5.2.1.1 :: certifying the net- worth as on March 31, every year based on audited account within 6 months from the end of Financial Year.
@2|1|T|The net worth certificate
F Year ended = 31 March 2026 ; Document = Chartered accountant's certificate of net worth
Q What is the last date?
+ 30 September 2026
- 30 May 2026 :: Sixty days is for the compliance certificate.
- 30 April 2026 :: Thirty days is for the corporate governance report.
- 30 June 2026 :: Three months isn't the period.
W The net worth certificate is due within six months of the year's end.
%pmsmc para 5.2.1.2 :: duly signed by the Principal Officer, within 60 [calendar] days of end of each financial year.
@3|2|T|The compliance certificate
F Year ended = 31 March 2026 ; Document = Certificate of compliance with the regulations ; Signed by = The compliance officer
Q What is wrong?
+ The principal officer has to sign it
- A chartered accountant has to sign it :: That is the net worth certificate.
- Nothing, if it is sent by 30 May :: The date is right, but the signature isn't.
- Nothing, if it is sent by 30 September :: Both the date and the signature are wrong.
W The principal officer signs this one, and it goes in within 60 calendar days.
%pmsmc para 5.3.2 :: clients of both discretionary and non-discretionary portfolio management services) for the purpose of audit of firm-level performance data.
@3|1|C|Which clients are in the audit?
F Audit = Firm-level performance ; Left out by the manager = Three loss-making discretionary clients, "as they are closing" ; Advisory results = Not published anywhere
Q Is anything wrong with the scope?
+ Yes. The three clients have to be included
- No. Clients on their way out can be left out :: All discretionary and non-discretionary clients count.
- Yes. Advisory clients have to be included too :: They can be left out if their results aren't published.
- No. The manager chooses the sample :: The audit isn't of a sample it chooses.
W All managed portfolios go into the firm-level audit.
%pmsmc para 6.1.3.3 :: Operating expenses excluding brokerage, over and above the fees charged for Portfolio Management Service, shall not exceed 0.50% per annum of the client’s average daily AUM.
@3|2|N|What the extras can add up to
F Average daily assets = ₹4 crore ; Brokerage = ₹1.6 lakh ; Custody, audit and other costs = ₹2.4 lakh ; Management fee = Charged apart
Q Are the extras over the cap?
+ Yes. Other costs stop at ₹2 lakh
- No. The cap is ₹4 lakh :: It is 0.50 per cent, not 1.
- Yes. Brokerage pushes it to ₹4 lakh :: Brokerage isn't counted in the cap.
- No. Only the management fee is capped :: Operating costs have this cap.
W The cap is 0.50 per cent of average daily assets, leaving out brokerage: ₹2 lakh.
@3|1|T|The same costs, a busier broker
F Average daily assets = ₹4 crore ; Brokerage = ₹3.1 lakh ; Custody, audit and other costs = ₹1.7 lakh ; Management fee = Charged apart
Q Are the extras within the cap?
+ Yes. Only ₹1.7 lakh counts to the ₹2 lakh
- No. The extras come to ₹4.8 lakh :: Brokerage is charged at actuals, outside the cap.
- No. Brokerage alone is above ₹2 lakh :: Brokerage has no part in this cap.
- Yes. There is no cap on any extras :: There is, on operating costs.
W Brokerage is charged at actual cost and is left out of the 0.50 per cent cap.
%pmsmc para 6.1.3.4 :: shall be capped at 20% by value per associate (including self) per service.
@3|2|N|Trading through the family broker
F Year's brokerage, all clients = ₹10 crore ; Paid to the manager's own broking arm = ₹2.6 crore ; Rate = The same as outside brokers
Q Is this over a limit?
+ Yes. One associate stops at ₹2 crore
- No. The rate is the same as outsiders' :: That is needed too, but the share is also capped.
- No. One associate can take ₹5 crore :: The cap is 20 per cent, not 50.
- Yes. Associates can't be paid for services :: They can, within 20 per cent for each service.
W Any one associate can take up to 20 per cent by value of a service.
%pmsmc para 6.1.3.6 :: The portfolio manager shall charge performance based fee only on increase in portfolio value in excess of the previously achieved high water mark.
@3|2|N|Up, down and up again
F Start = ₹1 crore ; End of year 1 = ₹1.3 crore, fee charged ; End of year 2 = ₹1.1 crore ; End of year 3 = ₹1.4 crore
Q On what gain can the year 3 performance fee be charged?
+ ₹10 lakh
- ₹30 lakh :: That is the rise from year 2. The old peak of ₹1.3 crore counts.
- ₹40 lakh :: That is the rise from the start. ₹30 lakh was already charged.
- Nil, as year 2 was a loss :: The value has gone above the old peak.
W The fee is only on what is above the highest earlier value: ₹1.4 crore less ₹1.3 crore.
@3|3|T|Up, down and halfway back
F Start = ₹1 crore ; End of year 1 = ₹1.3 crore, fee charged ; End of year 2 = ₹1.1 crore ; End of year 3 = ₹1.28 crore
Q On what gain can the year 3 performance fee be charged?
+ None
- ₹18 lakh :: The rise in the year is still below the old peak.
- ₹28 lakh :: The rise from the start was already covered in year 1.
- ₹2 lakh :: The value is ₹2 lakh below the peak, not above it.
W The value hasn't passed the high water mark of ₹1.3 crore.
@2|1|C|Every month, a share of the gain
F Fee = A share of profits over the high water mark ; Charged = At the end of every month
Q What is wrong?
+ It can't be charged more often than each quarter
- It can't be charged more often than each year :: Quarterly is allowed.
- It can't be based on profit at all :: It can, above the high water mark.
- Nothing, as the high water mark is used :: The timing is still wrong.
W Performance fees can be charged at quarterly gaps or longer.
%pmsmc para 6.1.3.8 :: High Water Mark shall be applicable for discretionary and non- discretionary services and not for advisory services.
@3|0|T|A success fee on advice
F Service = Advisory ; Fee = Based on gains, with no high water mark ; Client = Agreed in writing
Q Does the high water mark rule bite here?
+ No. Advisory services are left out
- Yes. Every gain-based fee needs it :: Only the two managed services do.
- No. The client agreed to go without it :: Right outcome, wrong reason. Consent isn't what decides it.
- Yes, unless the client is accredited :: The rule turns on the service.
W The high water mark applies to discretionary and non-discretionary services, not to advice.
%pmsmc para 6.1.4.1 :: In the first year of investment, maximum of 3% of the amount … redeemed. … In the second year of investment, maximum of 2% of the amount
@2|1|N|Leaving in month 14
F Client joined = 14 months ago ; Takes out = ₹40 lakh of ₹90 lakh ; Agreement = Exit load of 3 per cent in the first two years
Q What is the most that can be charged?
+ ₹80,000
- ₹1,20,000 :: 3 per cent is only for the first year.
- ₹1,80,000 :: The load is on the amount taken out, not on the whole portfolio.
- ₹40,000 :: 1 per cent is for the third year.
W In the second year the load stops at 2 per cent of the amount redeemed: ₹80,000.
@2|0|T|Leaving in month 38
F Client joined = 38 months ago ; Takes out = ₹40 lakh of ₹90 lakh ; Agreement = Exit load of 1 per cent at any time
Q What is the most that can be charged?
+ Nothing
- ₹40,000 :: 1 per cent is the limit in the third year only.
- ₹80,000 :: 2 per cent is for the second year.
- ₹90,000 :: The load is never on the part that stays.
W After three years there is no exit load.
%pmsmc para 6.1.5 :: In case of large value accredited investors, the quantum and manner of exit load applicable to the client of the Portfolio Manager shall be governed through bilaterally negotiated contractual terms
@3|0|T|The same exit, a very large client
F Client = Large value accredited investor ; Joined = 14 months ago ; Agreement = Exit load of 4 per cent for two years
Q Can the 4 per cent be charged?
+ Yes. This client's terms are negotiated
- No. In the second year 2 per cent is the most :: The step-down limits don't apply to this client.
- No. 3 per cent is the most in any year :: That is the first-year limit for others.
- Yes. The agreement always decides the load :: Right outcome, wrong reason. For other clients the limits win.
W For large value accredited investors the exit load is whatever both sides agree.
%pmsmc para 7.1.2 :: In case of any dispute regarding fees and charges, the same shall be referred to arbitration for settlement as per the terms of the agreement, under the Arbitration and Conciliation Act, 1996.
@2|1|C|A quarrel about the fee
F Dispute = How the performance fee was worked out ; Talks = Failed
Q Where does it go next?
+ To arbitration, as the agreement provides
- To the Securities Appellate Tribunal :: That hears appeals from SEBI's orders.
- To the custodian, as the neutral party :: The custodian doesn't decide fee disputes.
- To APMI, which sets the fee formats :: APMI doesn't settle a client's dispute.
W Disputes over fees and charges go to arbitration under the agreement.
%pmsmc para 7.2.1 :: The information shall be made available by 07th of the succeeding month.
@2|0|N|Complaints on the website
F Month = June 2026 ; Complaints received = None
Q What does the website need?
+ The June figures by 7 July, even at nil
- Nothing, as there were no complaints :: The table is put up every month.
- The June figures by the end of the quarter :: It is a monthly disclosure.
- The June figures by 15 July :: The date is the 7th.
W Complaint data go up every month by the 7th.
%=PMS/MIN/001
%=PMS/MIN/008
@3|0|T|The accredited investor's twenty lakh
F Client = Accredited investor ; Brings = ₹20 lakh ; Service = Ordinary PMS ; Disclosure Document = Covers such clients
Q Can the manager accept it?
+ Yes. The ₹50 lakh minimum isn't for this client
- No. Every client needs ₹50 lakh :: Accredited investors are let off.
- No. An accredited investor needs ₹10 crore :: That is for a large value accredited investor.
- Yes. ₹20 lakh is above the PRIM minimum :: The PRIM minimum is ₹25 lakh, and it isn't the test.
W The minimum doesn't apply to an accredited investor, if it is disclosed and agreed.
%=PMS/DEF/103
@3|1|N|Which kind of accredited client?
F Client = Accredited investor ; Investment = ₹8 crore ; Wants = 100 per cent in unlisted shares
Q Can the manager agree to that mix?
+ No. That freedom starts at ₹10 crore
- Yes. Any accredited investor can choose it :: It is only for the large value kind.
- Yes. ₹8 crore is above the ₹50 lakh minimum :: The minimum isn't the test for this freedom.
- No. Unlisted shares are barred in every PMS :: Some clients can hold them.
W A large value accredited investor brings at least ₹10 crore. Only that client can go up to 100 per cent unlisted.
%=PMS/FEE/010
@2|1|E|A fee by another name
F Invoice on day one = "Set-up and research charge, ₹1 lakh" ; Sent by = A sister company of the manager
Q What is wrong?
+ It is an up-front fee, charged indirectly
- It should have been sent by the manager itself :: Then it would be a direct up-front fee.
- It should be under 0.50 per cent :: Size doesn't cure it.
- Nothing. A sister company isn't the manager :: The rule covers indirect charges.
W No up-front fee can be charged, directly or indirectly.
%=PMS/OFF/012
@3|2|T|The standing instruction
F Client = Signed a general consent last year to trades with the manager's other clients ; Today = Such a trade is planned ; Fresh consent = None
Q Can the trade go ahead?
+ No. Consent is needed for this very trade
- Yes. A consent lasts for the whole agreement :: This one has to be given trade by trade.
- Yes, if it is at the market price :: A fair price doesn't replace consent.
- No. Clients can't trade with each other :: They can, with specific consent.
W Specific consent is needed for each such transaction.
%=PMS/AGG/013
@3|2|N|One order, two clients, three prices
F Order = 900 shares, 600 for A and 300 for B ; Bought = 300 at ₹100, 300 at ₹104, 300 at ₹108 ; Desk's plan = A gets the first two lots
Q At what price should A's shares be booked?
+ ₹104
- ₹102 :: That is what A pays if it gets the cheaper lots. That isn't allowed.
- ₹106 :: That is the average of the last two lots.
- ₹100 :: The first price isn't given to any one client.
W Everyone gets the day's weighted average price: ₹104. The shares are split pro rata.
@3|1|N|The order that was half filled
F Order = 1,000 shares, 700 for A and 300 for B ; Bought today = Only 500
Q How are the 500 shared?
+ 350 to A and 150 to B
- 500 to A, as its order is larger :: Size decides the proportion, not who goes first.
- 250 to each :: The split follows the orders, not the number of clients.
- 300 to B and 200 to A, small orders first :: There is no small-order rule.
W A partly filled order is shared pro rata: 70 per cent and 30 per cent.
%=PMS/OPN/014
%=PMS/MFU/015
@2|1|E|Units through a distributor
F Client's portfolio = Mutual fund units, regular plan ; Commission = Passed back to the client in full
Q Is there a problem with this?
+ Yes. It has to be the direct plan
- No. The client gets the commission back :: Passing it back doesn't make the plan right.
- No. The client pays nothing extra :: The regular plan itself isn't allowed.
- Yes. A portfolio manager can't buy fund units :: It can, in direct plans.
W Portfolio managers use only direct plans.
%=PMS/REL/018
@3|1|T|Rated, but by whom?
F Bond = Issued by the manager's associate ; Rating = None from an agency. The manager's own team gives it "AA" ; Client's consent = Given
Q Can the manager buy it for the client?
+ No. It is unrated paper of an associate
- Yes. AA is investment grade :: The team's own view isn't a rating.
- Yes. The client has consented :: Consent doesn't open unrated paper of associates.
- No. Paper of an associate is always barred :: Rated paper can be bought, with consent and within limits.
W Client money can't go into unrated securities of an associate.
%=PMS/CUS/144
@2|1|T|Three managers, one question
F A = Advisory only ; B = Co-investment manager ; C = Discretionary, with four clients ; Custodians = None of them has one
Q Who is breaking the rule?
+ Only C
- A and C :: Advice-only firms are exempt.
- B and C :: Co-investment managers are let off.
- None, as C has very few clients :: The number of clients doesn't matter.
W A custodian is needed by every portfolio manager except one that only advises. Co-investment managers are let off too.
%=PMS/EFM/021
@3|1|T|The fund that came without a custodian
F Portfolio manager = Also manages an eligible investment fund ; Fund's own custodian = None yet ; It invests in = Indian shares
Q Does the manager have to appoint a custodian for it?
+ Yes. The let-off needs one already in place
- No. Funds of this kind are always let off :: Only if they already have a custodian.
- No. The fund has to do it, not the manager :: The duty stays with the manager here.
- Yes, but only if it also buys foreign shares :: Indian securities are what matters.
W The manager is excused only when the fund has already appointed a custodian under its own rules.
%=PMS/COI/022
%=PMS/PRM/024
@2|1|T|Thirty lakh, two plans
F Client = Not accredited ; Money = ₹30 lakh ; Wants = Either ordinary PMS, or a portfolio of mutual funds only
Q Which one can it have?
+ Only the mutual-fund-only service
- Either of them :: Ordinary PMS needs ₹50 lakh.
- Neither of them :: The fund-only service starts at ₹25 lakh.
- Only the ordinary PMS :: That needs ₹50 lakh.
W The mutual-fund-only route starts at ₹25 lakh. Ordinary PMS starts at ₹50 lakh.
%=PMS/PRM/025
@3|1|T|What fits in the fund-only service?
F Service = PRIM ; Basket = An index fund, a gold ETF, a specialised investment fund strategy and a sovereign bond ; Plans = All direct
Q Which one has to go?
+ The sovereign bond
- The gold ETF :: Exchange traded funds are allowed.
- The specialised investment fund strategy :: It is on the list.
- None. All four are safe holdings :: Safety isn't the test.
W PRIM holds only mutual funds in direct plans, including index funds, ETFs and specialised investment funds.
%=PMS/PRM/168
@3|1|N|Is the smaller net worth enough?
F Applicant's net worth = ₹3.4 crore ; Plans = Fund-only portfolios now, and stock picking for a few clients next year
Q What does its ₹3.4 crore allow?
+ Only the fund-only service, for now
- Both services, as they use one licence :: Ordinary PMS needs a higher net worth.
- Neither service :: The fund-only one needs ₹2 crore.
- Stock picking, but only for accredited clients :: The kind of client doesn't lower the net worth.
W ₹2 crore is enough for PRIM. Ordinary portfolio management needs ₹5 crore.
%=PMS/REP/026
%=PMS/WTH/027
%=PMS/WTH/150
%=PMS/DOC/029
@2|1|N|Telling clients about a new boss
F Principal officer changed = 1 June 2026 ; Clients told = Not yet
Q What is the last date to tell them?
+ 16 June 2026
- 8 June 2026 :: The time is fifteen days, not seven.
- 1 July 2026 :: Thirty days would be too late.
- 30 September 2026 :: Six months is for the yearly update.
W A material change is disclosed to clients within fifteen calendar days of making it.
%=PMS/DOC/124
@2|1|T|The yearly update of the document
F Year ended = 31 March 2027 ; Nothing has changed = No new fees, no new people
Q Does the Disclosure Document still need work?
+ Yes. It is updated yearly, by 30 September
- No. It is updated only when something changes :: There is a yearly update as well.
- Yes. It is updated yearly, by 15 April :: The time is six months.
- No. It is valid for three years :: The three-year cycle is for the fee.
W The document is updated every year within six months of the year's end.
%=PMS/REG/112
@3|1|N|When to pay for the next block
F Current three-year block ends = 30 September 2028 ; Payment planned = 15 May 2028
Q Is that the right time?
+ No. It is too early. The window opens on 1 July
- Yes. Any time before it ends will do :: The payment falls within the last three months.
- No. It is too late :: The block hasn't ended.
- Yes. It has to be six months ahead :: The window is three months.
W The fee for the next block is paid within the three months before the current one ends.
%=PMS/REG/114
@2|1|N|A slow start
F Registered = 1 June 2027 ; First client expected = August 2030
Q Is the plan all right?
+ No. Business must start by June 2030
- Yes. The licence doesn't expire :: It doesn't, but business has to start in time.
- No. Business must start by June 2028 :: The time is three years, not one.
- Yes, if the fee is paid :: Paying the fee doesn't extend the start.
W Business has to begin within three years of registration.
%=PMS/INV/139
@2|1|T|Off the exchange
F Client = Exporter ; Wants = A currency option written by a bank, over the counter ; Purpose = Hedging
Q Can the portfolio manager arrange it in the portfolio?
+ No. Only exchange traded derivatives fit
- Yes. Hedging is always allowed :: The purpose is fine, but the market isn't.
- Yes, if the bank is well rated :: The rating doesn't change the rule.
- No. PMS can't use any derivatives :: Exchange traded ones are allowed.
W Portfolio managers can use derivatives that trade on an exchange.
%=PMS/AUD/155
%=PMS/AGR/164
%=PMS/REP/152
%=PMS/TRD/141
@3|2|T|Whose margin is it?
F Client A's shares = Pledged as margin ; Trade = Futures ; Trade belongs to = Client B, of the same family
Q Does the pledge break a rule?
+ Yes. A's shares can back only A's trades
- No. The two are one family :: Each client is separate, family or not.
- No, if both have signed an agreement :: The rule allows only the client's own positions.
- Yes. Client shares can never be used as margin :: They can, for the client's own positions.
W Client securities can be used as margin only for that client's own positions.
%=PMS/COI/146
@3|1|T|Can one person do both jobs?
F Firm = Discretionary portfolio manager, small ; Principal officer = Also named as compliance officer ; Reason = To save cost
Q Is this allowed?
+ No. Only co-investment managers can combine them
- Yes. Small firms can combine the two :: Size isn't the test.
- Yes, with the board's approval :: The board can't allow it.
- No. No portfolio manager can ever combine them :: A co-investment manager can.
W The two roles stay apart, with one exception: a co-investment portfolio manager.
%=PMS/INS/170
%pms26 Regulation 17(4)(a)(i) :: voluntary or compulsory termination of portfolio management services by the portfolio manager or the client;
@3|2|T|The client ends it in year one
F Contract = Locked in for three years ; Now = Year one ; Step taken = The client has ended the service, as returns are poor
Q Can the client take its money and shares back now?
+ Yes. Ending the service opens the lock-in
- No. The contract fixes three years :: The right holds whatever the contract says.
- No. Only a suspended licence opens it :: That is one of the events. Ending the service is another.
- Yes, if the manager agrees to it :: The client doesn't need the manager's consent.
W A client can withdraw early when either side ends the service, whatever the agreement says.
%=PMS/MIN/009
@2|1|N|Thirty in cash, twenty-two in shares
F Client = Not accredited ; Brings = ₹30 lakh in cash and ₹22 lakh in shares ; Service = Ordinary PMS
Q Is the account short of the minimum?
+ No. Cash and shares come to ₹52 lakh
- Yes. The cash alone has to be ₹50 lakh :: Shares count too.
- No. The minimum is only ₹25 lakh :: That is for the mutual-fund-only route.
- No, if the shares are likely to rise :: Only today's worth counts.
W Money and securities are added, and here they come to ₹52 lakh, above the ₹50 lakh minimum.
%=PMS/WTH/150
@3|1|T|Rolling over, above the line
F Agreement = Ends today, client wants three more years ; Portfolio now = ₹52 lakh ; Client = Not accredited, first came in with ₹50 lakh
Q Can it be renewed?
+ Yes. ₹52 lakh meets the test afresh
- Yes. The test was met at the start :: Right outcome, wrong reason. The test is run again.
- No. Fresh money of ₹50 lakh is needed :: What is already there counts as the new investment.
- No. The minimum is higher on renewal :: It is the same.
W A renewal counts as a fresh investment, so the portfolio's worth today has to meet the minimum. It does.
%pmsmc para 1.3.1.2 :: common directors should not be in majority in both the Boards.
@3|1|N|Two portfolio managers in one group
F Applicant = Sister company of a registered portfolio manager ; Boards = Five directors each, two of them shared ; Staff and systems = Separate
Q Do the shared directors block a second registration?
+ No. They aren't a majority on both boards
- Yes. One group can hold only one registration :: A group can have more than one, on conditions.
- Yes. No director can be shared :: Some can, if they aren't the majority.
- No. Shared directors are never looked at :: The boards have to be independent.
W A group can hold two registrations if the boards, staff, systems and dealings are independent. Two of five is not a majority.
%pmsmc para 1.4.1.1 :: intends to act as Co-investment Portfolio Manager and offer Co-investment services through portfolio management route, shall do so only under prior intimation to SEBI.
@3|1|T|Already a portfolio manager
F Firm = Manages a Category II AIF ; Also holds = A SEBI portfolio manager registration ; Now wants = To offer co-investment through PMS
Q What does it need from SEBI?
+ Only to tell SEBI beforehand
- A fresh registration :: That is for a firm with no portfolio manager registration.
- Prior approval :: The circular asks for prior intimation here.
- Nothing, as it is already registered :: It must still tell SEBI first.
W A registered portfolio manager that also runs a Category I or II AIF starts co-investment on prior intimation.
@3|1|T|Not yet a portfolio manager
F Firm = Manages a Category II AIF ; Portfolio manager registration = None ; Now wants = To offer co-investment through PMS
Q What does it need from SEBI?
+ Registration as a portfolio manager
- Only to tell SEBI beforehand :: That is for a firm that is already registered.
- Nothing, as the AIF is registered :: The AIF's registration doesn't cover PMS.
- A change to the AIF's category :: The category isn't the point.
W Without a portfolio manager registration, it has to apply for one before offering co-investment this way.
%pmsmc para 1.5.1.4 :: give an option to exit without … any exit load, within a period of not less than 30 calendar days, from the date of such communication.
@3|2|C|New owners, old clients
F Change = The portfolio manager is being sold ; SEBI = Has approved ; Clients told = Two weeks after the sale closed, with 30 days to leave free
Q What went wrong?
+ Clients have to be told before the change
- The free exit has to be open for 90 days :: 30 calendar days is enough.
- Clients have to vote on the sale :: They get a choice to leave, not a vote.
- Nothing. The exit was free and long enough :: The exit terms are fine, but it came too late.
W Clients are told before the change takes effect, and get at least 30 calendar days to leave without exit load.
%pmsmc para 1.5.1.2 :: The prior approval granted by SEBI shall be valid for a period of six months from the date of such approval.
@2|1|N|The sale that dragged on
F SEBI's approval for new owners = 10 January 2026 ; Sale completed = 25 August 2026
Q Had the approval run out?
+ Yes. It ended on 10 July 2026
- No. It is good for one year :: Six months is the period.
- Yes. It ended on 10 April 2026 :: Three months is for in-principle approval before an NCLT filing.
- No. An approval has no end date :: This one has.
W SEBI's prior approval for a change in control is valid for six months.
%pmsmc para 1.5.1.5.3 :: The validity of such in-principle approval shall be three months from the date of such approval, within which the relevant application shall be made to NCLT
@3|1|T|The same sale, through a court scheme
F Route = Merger that needs the NCLT's sanction ; SEBI's in-principle approval = 10 January 2026 ; NCLT application = Not made yet ; Today = 25 April 2026
Q Can the company file with the NCLT on this approval?
+ No. It had three months to file
- Yes. It has six months to file :: Six months is for the final approval.
- Yes. The NCLT decides, not SEBI :: SEBI's approval comes first and has to be live.
- No. The NCLT comes before SEBI :: SEBI's in-principle approval comes first.
W When a court scheme is needed, the in-principle approval lasts three months, within which the NCLT application is made.
%pmsmc para 1.2.2 :: The portfolio manager shall mention its registration number contained in the certificate of registration in all the correspondence with SEBI, other authorities, Stock Exchanges and the clients of the portfolio manager.
@2|1|E|A letter to a client
F Letter = Quarterly report to a client ; Shows = Name, address, website ; Missing = "Nothing important", says the drafter
Q What did the drafter miss?
+ The SEBI registration number
- The names of all directors :: The circular doesn't ask for those.
- The custodian's address :: That isn't required on letters.
- The number of clients :: That isn't required on letters.
W The registration number goes on letters to clients, SEBI, other authorities and exchanges.
%pmsmc para 4.5.3.1 :: Consider all cash holdings and investments in liquid funds, for calculation of performance.
@2|2|E|Leaving out the lazy money
F Portfolio = 80 per cent shares, 20 per cent cash and liquid funds ; Return on the shares = 18 per cent ; Return reported = 18 per cent
Q What is wrong with the figure?
+ It leaves out the cash and liquid funds
- It should be shown before fees :: It has to be after fees.
- It should be the best client's figure :: Picking one client isn't allowed.
- Nothing. Cash isn't an investment :: Cash counts in performance.
W Performance includes all cash and liquid fund holdings.
%pmsmc para 4.5.3.2 :: Report performance data net of all fees and all expenses (including taxes).
@2|3|N|Which return goes in the brochure?
F Return before costs = 16 per cent ; Fees = 2 per cent ; Expenses and taxes = 1.5 per cent ; Brochure = Has room for one figure
Q Which figure should it show?
+ 12.5 per cent
- 16 per cent :: That is before all costs.
- 14 per cent :: Expenses and taxes come off as well.
- 14.5 per cent :: Fees come off as well.
W Performance is shown net of all fees and expenses, taxes included.
%pmsmc para 4.6A.2 :: Each IA shall be tagged to one and only one Strategy from the Strategies as above.
@2|1|C|One tag too many
F Investment approach = Mixes shares and bonds ; Tagged as = Both "Equity" and "Debt"
Q What is wrong with the tag?
+ It can have only one, such as Hybrid
- It needs a third tag, for cash :: One tag is the rule.
- APMI has to choose the tag :: The portfolio manager chooses it.
- Nothing, as it describes the mix :: An approach can't carry two tags.
W Each investment approach is tagged to just one of Equity, Debt, Hybrid or Multi Asset.
%pmsmc para 4.6A.5 :: the tagging shall be changed only after offering an option to subscribers to the IA to exit without any exit load.
@3|2|C|A kinder benchmark
F Investment approach = Has trailed its benchmark for two years ; Plan = Switch to an easier benchmark ; Past record = To be shown against the new one
Q What is wrong with using the past record?
+ The record from before the change can't be used
- It has to be shown for five years, not two :: Length isn't the problem.
- It has to be approved by SEBI first :: The bar is on using the old record at all.
- Nothing, if clients got a free exit :: The free exit is needed, but the old record still goes.
W After a change of tag, clients get a free exit and the earlier track record can't be used in performance reporting.
%pmsmc para 4.7.3 :: is updated in the Disclosure Document and uploaded on their respective websites within 7 [calendar]
@3|1|T|A change in sister-company holdings
F Changed = Details of client money in the group's own companies ; Change is material = Yes ; Website still shows = The old table
Q How soon must the website be updated?
+ Within 7 calendar days
- Within 7 working days :: Working days are used for the monthly report.
- Within 15 calendar days :: That is for telling clients of other material changes.
- By the end of the quarter :: That is too late.
W Material changes in related party investments go into the document and onto the website within 7 calendar days.
%pmsmc para 4.7A.1 :: Portfolio Manager shall additionally provide to its client a “Most Important Terms and Conditions (MITC)” document, which shall be duly acknowledged by the client.
@2|2|C|Everything is in the agreement
F Given to the client = Disclosure Document and the full agreement ; Signed = Both ; Short summary of key terms = Not given, "it's all in there"
Q Is anything missing?
+ Yes. The document on the most important terms
- No. The agreement has every term :: A separate key-terms document is needed too.
- Yes. A copy of the 2020 regulations :: Clients don't have to be given the regulations.
- No. A summary is only for retail clients :: It is for every client.
W The client also gets, and acknowledges, a Most Important Terms and Conditions document.
%pmsmc para 5.4.3 :: Portfolio Managers shall submit data as per the specified formats for all its clients on quarterly basis
@3|1|T|Data for offsite inspection
F Quarter ended = 30 June 2026 ; Firm = Only a co-investment manager ; Desk = Preparing offsite inspection data
Q Does the firm have to send it?
+ No. Purely co-investment managers are let off
- Yes. Every portfolio manager sends it :: Exclusive co-investment managers don't.
- Yes, but once a year :: For those who send it, it is quarterly.
- No. The AIF's custodian sends it instead :: The custodian has no such duty.
W Others send the data within 15 calendar days of the quarter's end. Firms that do only co-investment don't.
%pmsmc para 5.6.2 :: Portfolio Manager shall present the Extended Internal Rate of Return (‘XIRR’) for each IA the investor invests in when reporting performance to an investor.
@3|1|T|Which return goes in the client's own report?
F Reader = One client ; Money = Came in on four different dates ; Report shows = Only the approach's time-weighted return
Q What has to be added?
+ The client's own XIRR
- The model portfolio's return :: Model returns can't be shown at all.
- The best client's return :: Picking one client isn't allowed.
- Nothing, as time-weighted is the standard :: That is for the approach. A client's report also needs XIRR.
W A client's own report shows XIRR for its money, along with the approach's time-weighted return.
%pmsmc para 5.6.1 :: Portfolio Manager shall present the Time-weighted Rate of Return (‘TWRR’) of the IA along with the trailing return of the selected benchmark
@3|1|T|Which return goes in the advertisement?
F Reader = The public ; Figure in the draft = The average XIRR of all clients ; Benchmark = Shown beside it
Q What should replace the figure?
+ The approach's time-weighted return
- The highest XIRR of any client :: One chosen client can't be shown.
- The model portfolio's return :: Model returns can't be shown.
- Nothing. XIRR is fine for the public :: XIRR belongs in a client's own report.
W An investment approach's published performance is the time-weighted return with the benchmark's trailing return.
%pmsmc para 5.6.3 :: Model Portfolio returns … The performance of one or more cherry-picked investor(s)
@2|1|E|Our happiest client
F Slide = "A client who joined in 2021 has doubled their money" ; Figure = True, and checked by the auditor
Q Does the slide break a rule?
+ Yes. It picks out one client's result
- No. The auditor has checked it :: Being true doesn't make it allowed.
- No, if the name isn't shown :: The bar isn't about the name.
- Yes. It needs a benchmark next to it :: A benchmark wouldn't cure it.
W Portfolio managers can't show the results of chosen clients or of model portfolios.
%pmsmc para 5.6.6 :: Portfolio Managers shall also submit the monthly reports to APMI in addition to SEBI within 7 working days from the end of each month.
@2|1|C|One report, two readers
F Monthly report = Uploaded to SEBI on the 5th working day ; APMI = "They can take it from SEBI"
Q Is the manager done?
+ No. APMI has to get it too, in the same time
- Yes. SEBI shares it with APMI :: The manager sends it to both.
- No. APMI gets it 15 days later :: The time is the same: 7 working days.
- Yes. APMI membership is optional :: The report to APMI isn't.
W The monthly report goes to SEBI and to APMI within 7 working days.
%=PMS/SEG/132
@3|1|T|Parking cash in a short bond fund
F Client money = Waiting to be invested, pooled for several clients ; Parked in = A short duration bond fund ; Reason = Slightly higher return
Q Does the let-off for pooled parking cover this?
+ No. It is only for liquid funds
- Yes. Any mutual fund will do :: The let-off names liquid funds.
- Yes, if it is for under 30 days :: The type of fund matters, not only the time.
- No. Pooled money can't be parked at all :: It can, in liquid funds, with records.
W Pooled short-term parking is let off only for liquid mutual funds used for cash management.
%=PMS/NWT/032
@3|1|N|Is the liquid part enough?
F Minimum net worth = ₹5 crore ; Actual net worth = ₹9 crore ; Free bank deposits = ₹55 lakh ; Pledged deposits = ₹80 lakh
Q Is the liquid assets test met?
+ Yes. ₹55 lakh is above ₹50 lakh
- No. It needs ₹90 lakh :: The 10 per cent is on the minimum, not on the actual net worth.
- Yes. ₹1.35 crore is above ₹90 lakh :: Pledged deposits don't count.
- No. It needs ₹1 crore :: 10 per cent of ₹5 crore is ₹50 lakh.
W 10 per cent of the minimum net worth has to be in free liquid assets: ₹50 lakh.
%=PMS/DEF/104
@3|2|N|Two directors, one company
F Company = Unlisted, wants to sell bonds to the manager's clients ; Director 1 holds = 12 per cent ; Director 2 holds = 11 per cent
Q Is the company an associate of the manager?
+ Yes. Together they hold 23 per cent
- No. Neither director is above 20 per cent :: Their holdings are added.
- No. It takes more than 50 per cent :: The line is 20 per cent.
- Yes. Any holding by a director is enough :: Right outcome, wrong reason. It has to pass 20 per cent.
W Holdings of the manager's directors are added, and the line is above 20 per cent.
%=PMS/AGR/165
@3|1|T|Leaving things out of the agreement
F Client = Accredited investor, investing ₹6 crore ; Draft agreement = Drops several items on the regulations' list ; Reason = "The client is accredited"
Q Can the items be dropped?
+ No. That freedom needs ₹10 crore
- Yes. Every accredited investor has it :: Only a large value one does.
- Yes, if the client initials each page :: Initials don't change the rule.
- No. No client can have a shorter agreement :: A large value accredited investor can.
W Only an agreement with a large value accredited investor is free of the list, and that starts at ₹10 crore.
%=PMS/COI/147
@3|1|T|A friend of the fund
F Service = Co-investment PMS beside an AIF ; New client = Has co-invested before, but sold its AIF units last month
Q Can it be taken on for a new co-investment?
+ No. It has to be an investor in the AIF
- Yes. It was an investor until last month :: The service is only for the AIF's investors.
- Yes, with a minimum of ₹10 crore :: Size doesn't open this service.
- No. It has to wait for the next scheme :: Waiting isn't the test. Being an investor is.
W A co-investment portfolio manager serves only investors of its own Category I or II AIF.
%=PMS/INV/135
@3|1|T|Research from a sister firm
F Fund manager = Buys whatever the group's research company tells it to ; Own analysis = None on file ; Service = Discretionary
Q What is the problem?
+ It invests on another entity's advice
- The research company isn't listed :: That has nothing to do with it.
- The client didn't choose the shares :: In a discretionary service it doesn't have to.
- Nothing, as both are in one group :: Being in one group doesn't help.
W A portfolio manager can't invest client money on the advice of another entity. It can use research, but has to decide for itself.
%=PMS/PHD/301
@2|1|T|Fifty lakh, then a little each month
F Client = Not accredited ; First payment = ₹50 lakh, in one go ; Later payments = ₹2 lakh a month
Q Are the later payments too small?
+ No. Only the first one has to be ₹50 lakh
- Yes. Every payment has to be ₹50 lakh :: The minimum is on the first single amount.
- Yes. Each one has to be ₹10 lakh :: No such figure is given for later payments.
- No. A client can start with any amount :: The start is just where the minimum applies.
W The first lump sum has to be ₹50 lakh. The line doesn't set a floor for what follows.
%=PMS/PHD/303
@2|2|T|Matched daily, but only in total
F Client money = Held together in one separate bank account ; Matched every day = The account's total balance ; Client by client = Matched once a month
Q Does the daily check fall short?
+ Yes. It has to go client by client
- No. It is done every day :: Daily is right, but the match has to be client-wise.
- No, as long as the total agrees :: A right total can hide two wrong clients.
- Yes. It has to be done twice a day :: Once a day is what the circular asks for.
W Each client's funds are matched with the bank account every day, not just the total.
%=PMS/PHD/304
@2|1|T|Whose money is it?
F Client A = Buy trade settles today ; Money used = A's own, from yesterday's sale ; Kept in = The common client account
Q Can this money pay for A's trade?
+ Yes. It is A's own money
- No. Pooled money can't pay for trades :: It can, for the client it belongs to.
- Yes. Any money in the pool will do :: Another client's money wouldn't do.
- No. It has to go back to A first :: Nothing asks for that.
W The bar is on using one client's money for another. A's money can serve A.
%=PMS/PHD/308
@3|1|T|All but one
F Financial year ended = 31 March 2026 ; Certificates in by 10 April = From 19 of 20 distributors ; The last one = Came on 22 April
Q Was any of them late?
+ Yes. The last was due by 15 April
- No. 22 April is within 30 days :: The period is 15 calendar days.
- No. Most of them came early :: Each distributor has to certify in time.
- Yes. They were all due by 31 March :: The 15 days start when the year ends.
W Every distributor certifies its own compliance within 15 calendar days of the year's end.
%=PMS/PHD/310
@3|2|T|Signed by both, but why?
F Order = 1,000 shares, 500 each for A and B ; Final allocation = 700 to A and 300 to B ; Reason on file = "A is our larger client" ; Approval = In writing beforehand, by both officers
Q Is the new split in order?
+ No. That reason isn't an exigency
- Yes. Both officers signed beforehand :: Approval is needed, but so is a real exigency.
- Yes. A larger client can come first :: Size doesn't earn a better allocation.
- No. The split can never be changed :: It can, in an exigency and with approval.
W A change from the planned split is only for an exigency, and needs both officers' prior written approval.
%=PMS/PHD/311
@2|1|T|What about my watch?
F Dealing room = Mobiles left at the door ; On a dealer's wrist = A smartwatch that takes calls ; Orders = Placed only on recorded lines
Q Does the watch have to stay outside?
+ Yes. It is a communication device too
- No. The bar is only on phones :: Other communication devices are named as well.
- No, if it is on silent :: The device itself can't come in.
- Yes. Even recorded lines are barred inside :: Recorded telephone lines are what is allowed.
W Mobile phones and any other communication devices stay out. Only recorded lines are allowed.
%=PMS/PHD/314
@3|1|T|One agency or several?
F Portfolio = Corporate bonds ; Price used = From one valuation agency on APMI's panel ; Other agencies on the panel = Not asked
Q Is the pricing acceptable?
+ Yes. One agency on the panel is enough
- No. At least two have to be asked :: The circular says one or more.
- Yes. Any professional valuer will do :: It has to be an agency on the panel.
- No. All the panel's prices are averaged :: No average is asked for.
W Debt prices come from one or more of the agencies on APMI's panel.
%=PMS/PHD/317
@3|1|T|Only one side is a portfolio manager
F Trade = Corporate bonds, agreed one to one ; Buyer = A portfolio manager ; Seller = An insurance company
Q Does the rule for trades between portfolio managers force this one onto the platform?
+ No. It needs one on both sides
- Yes. One on either side is enough :: The rule speaks of both sides.
- Yes. Every bond trade has to go there :: Other trades count towards a monthly 10 per cent target.
- No. One-to-one trades never go there :: The platform has a one-to-one mode.
W The rule covers trades with a portfolio manager on both sides. For the rest, at least 10 per cent by value a month goes through the platform.
%=PMS/PHD/318
@2|1|T|A small margin, a large exposure
F Client's funds with the manager = ₹60 lakh ; Derivatives exposure planned = ₹75 lakh ; Margin needed = ₹12 lakh
Q Is the position too large?
+ Yes. Exposure stops at ₹60 lakh
- No. The margin is well within the funds :: The limit is on exposure, not on margin.
- No, if the client agrees in writing :: The client's consent doesn't lift the limit.
- Yes. Exposure stops at ₹30 lakh :: The limit is the whole of the client's funds, not half.
W Total derivative exposure can't be more than the client's funds with the manager.
%=PMS/PHD/319
@2|1|T|The custodian came first
F New plan = Exchange traded commodity derivatives for clients ; Custodian = SEBI registered, appointed last week ; First trade = Tomorrow
Q Does the custodian rule hold up the trade?
+ No. The custodian is already in place
- Yes. It has to be in place for a year :: No such period is given.
- No. Goods won't be held on day one :: That isn't the reason. The appointment is needed anyway.
- Yes. SEBI has to approve the choice :: It has to be SEBI registered. No approval of the choice is asked for.
W A SEBI-registered custodian has to be appointed before the first commodity derivative trade. It was.
%=PMS/PHD/324
@3|1|T|A bond that can turn into shares
F Rule = Portfolio manager's limits on associates ; Holding = Convertible debentures of an associate ; Converted so far = None
Q How is it classed for these limits?
+ As a hybrid security
- As debt, until it converts :: Convertible debt is named among the hybrids.
- As equity, as it can convert :: For these limits it is a hybrid.
- Half as debt and half as equity :: It isn't split.
W Hybrids include REIT units, InvIT units and convertible debt securities.
%=PMS/PHD/325
@3|2|T|Asked once, or every time?
F First purchase of a group company's shares = In May, after the client's written yes ; Second purchase planned = In August ; Limits agreed = Both fit inside them
Q Does August need a fresh consent?
+ No. It is taken once, before the first
- Yes. Each purchase needs its own :: The consent is a one-time one.
- Yes. It runs out every quarter :: No expiry is given.
- No. Consent was never needed :: It was, before the first purchase.
W The client's positive consent for investing in associates is a one-time one, taken beforehand.
%=PMS/PHD/328
@2|1|T|The lowest rung that still counts
F Service = Discretionary ; Bond = Listed, rated BBB minus by a rating agency ; Issuer = Not related to the manager
Q Does the bar on junk bonds stop this purchase?
+ No. BBB minus is investment grade
- Yes. Only A and above can be bought :: The line is investment grade, which starts at BBB minus.
- Yes. Only AAA can be bought :: No such level is asked for.
- No. The bar is only on unlisted bonds :: It covers listed ones as well.
W Discretionary services can't buy anything below investment grade. BBB minus is the lowest investment grade rating.
%=PMS/PHD/331
@3|0|T|The same bonds, but the manager decides
F Service = Discretionary ; Holding planned = Bonds of the manager's sister company ; Size = 20 per cent of the client's assets ; Client's consent = Given
Q Does the 15 per cent limit for one associate apply here?
+ Yes. Only services such as advice are let off
- No. The client has consented :: Consent is needed as well. It doesn't lift the limit.
- No. One associate can have 30 per cent :: 30 per cent is for all associates together.
- Yes. It applies to advice as well :: Advisory services are outside the limits.
W Advisory and co-investment services are outside the associate limits. A discretionary service isn't.
%=PMS/PHD/335
@3|1|T|The same note, on a screen
F Client = New, signing up through an app ; Fee annexure = Signed separately ; Line saying "I have understood the fees" = Typed by the client
Q Is the annexure in order?
+ Yes. In digital sign-up it can be typed
- No. It always has to be handwritten :: Handwriting is for clients signing on paper.
- Yes. The signature alone is enough :: The client's own note is needed too.
- No. The line has to be read out on video :: The circular doesn't ask for that.
W On paper the note is handwritten. In digital sign-up the client types it or writes it on the screen.
%=PMS/PHD/336
@2|0|T|The month that ended on a Friday
F Month ended = Friday 31 July 2026 ; Holidays = Only weekends
Q What is the last day to upload the report to SEBI?
+ Tuesday 11 August
- Friday 7 August :: That is seven calendar days. Weekends don't count.
- Monday 10 August :: That is the sixth working day.
- Friday 14 August :: That is the tenth working day.
W Seven working days from Monday 3 August: 3, 4, 5, 6, 7, 10 and 11 August.
%=PMS/PHD/337
@2|1|T|Right month, wrong date inside
F Certificate sent = 20 September 2026 ; Net worth shown as on = 30 June 2026 ; Signed by = A chartered accountant
Q What is wrong?
+ It has to show 31 March's net worth
- It was due by 30 June :: It is due within six months, by 30 September.
- The principal officer has to sign it :: That is the compliance certificate. This one is the accountant's.
- Nothing. A later figure is more useful :: The date is fixed.
W The certificate shows net worth as on 31 March, and is sent within six months of the year's end.
%=PMS/PHD/338
@3|2|T|The right signature, ten days on
F Year ended = 31 March 2026 ; Document = Certificate of compliance with the regulations ; Sent = 10 June 2026 ; Signed by = The principal officer
Q Was it in time?
+ No. It was due by 30 May
- Yes. It is due by 30 June :: The period is 60 calendar days, not three months.
- Yes. It is due by 30 September :: That is the date for the net worth certificate.
- No. It was due by 30 April :: The period is 60 calendar days, not 30.
W The compliance certificate goes in within 60 calendar days of the year's end.
%=PMS/PHD/339
@3|1|T|The clients who only take advice
F Audit = Firm-level performance ; Left out by the manager = 40 clients who only take advice ; Managed clients = All included
Q Does this leave a gap in the audit?
+ No. It covers managed portfolios
- Yes. Every client has to be in :: Advisory clients don't have a portfolio managed by the firm.
- No. The manager can leave out any group :: It can't leave out discretionary or non-discretionary clients.
- Yes, if they are over 10 per cent of clients :: Their share doesn't matter.
W The firm-level audit covers all discretionary and non-discretionary portfolios.
%=PMS/PHD/342
@3|1|T|Two arms, one limit each
F Year's brokerage, all clients = ₹10 crore ; Paid to associate 1 = ₹1.8 crore ; Paid to associate 2 = ₹1.7 crore
Q Is this over the limit?
+ No. Each one stays under ₹2 crore
- Yes. Together they are above ₹2 crore :: The limit is for each associate, not for all of them.
- Yes. Each one has to stay under ₹1 crore :: The limit is 20 per cent, not 10.
- No. Each one can take ₹5 crore :: The limit is 20 per cent, not 50.
W Each associate can take up to 20 per cent by value of a service: ₹2 crore here.
%=PMS/PHD/346
@3|0|T|The client who has the last word
F Service = Non-discretionary, the client approves each trade ; Fee = Based on gains, with no high water mark ; Client = Agreed in writing
Q Does the high water mark rule bite here?
+ Yes. Only advice is left out of it
- No. The client approves each trade :: Non-discretionary services are named in the rule.
- No. The client agreed to go without it :: The agreement can't drop it.
- Yes. It covers advice as well :: Advisory services are left out.
W The high water mark applies to discretionary and non-discretionary services.
%=PMS/PHD/351
@2|1|T|The ninth of July
F Complaint figures for = June 2026 ; Put on the website = Thursday 9 July ; Officer = "That's the seventh working day"
Q Were they late?
+ Yes. They were due by 7 July
- No. It has seven working days :: That is for the monthly report to SEBI. This is a calendar date.
- No. They were due by 15 July :: The date is the 7th.
- Yes. They were due by 30 June :: They go up in the month that follows.
W Complaint data go on the website by the 7th of the next month, working day or not.
%=PMS/PHD/352
@3|2|T|What the document doesn't say
F Client = Accredited investor ; Brings = ₹20 lakh ; Disclosure Document = Says nothing on smaller amounts from such clients
Q Can the manager accept the money as things stand?
+ No. The document has to cover it first
- Yes. Accredited investors have no minimum :: That comes with a condition: disclosure and agreed terms.
- Yes, if the client signs a waiver :: The let-off rests on disclosure, not on a waiver.
- No. Accredited investors need ₹50 lakh too :: They can bring less, once it is disclosed and agreed.
W The minimum doesn't apply to an accredited investor, subject to disclosure in the document and the terms agreed.
%=PMS/PHD/354
@2|1|T|Billed when the quarter is over
F Fee = 0.25 per cent of assets for the quarter ; Billed = After the quarter ends ; Agreement = Sets out the fee
Q Does the bar on up-front fees stop this bill?
+ No. It is for a period already served
- Yes. Fixed fees are barred :: Fees charged up front are. This one comes after.
- Yes. Only a share of profits is allowed :: A fixed fee is allowed too.
- No. Up-front fees are fine if agreed :: They are barred, whatever the agreement says.
W The bar is on fees taken up front, directly or indirectly.
%=PMS/PHD/355
@3|1|T|A yes for one, silence on the other
F Trades planned today = Two, each with another client of the manager ; Consent for trade 1 = Given this morning, for that trade ; Consent for trade 2 = None
Q Which can go ahead?
+ Only trade 1
- Both, as the client has agreed today :: The consent was for one trade.
- Neither, as clients can't trade together :: They can, with specific consent.
- Both, if they are at the market price :: The price doesn't replace the consent.
W Each such off-market transfer needs the client's specific consent.
%=PMS/PHD/358
@2|1|T|Direct plan, extra line on the bill
F Client's portfolio = Mutual fund units, direct plan ; Extra line on the bill = "Distribution support, 0.40 per cent" ; Charged by = The portfolio manager
Q Does this line break a rule?
+ Yes. Distribution fees are barred
- No. The units are in the direct plan :: The plan is right, but the fee isn't allowed.
- No, if it is below 0.50 per cent :: No size is allowed.
- Yes. A portfolio of funds can't carry any fee :: The bar is on distribution related fees.
W Portfolio managers use direct plans, and can't charge any distribution related fee.
%=PMS/PHD/359
@3|1|T|This time an agency rated it
F Bond = Issued by the manager's associate ; Rating = AA, from a registered rating agency ; Client's consent = Given ; Limits on associates = Met
Q Does the bar on unrated paper stop this purchase?
+ No. An agency has rated it
- Yes. The issuer is an associate :: Only its unrated paper is barred.
- Yes. Associates' paper has to be AAA :: No such level is asked for.
- No. The bar is only on shares :: It covers unrated securities of any kind.
W Client money can't go into unrated securities of an associate. Rated ones can fit, with consent and within limits.
%=PMS/PHD/361
@3|1|T|The fund that brought its own custodian
F Portfolio manager = Also manages an eligible investment fund ; Fund's custodian = Already appointed, under the fund's own regulations ; It invests in = Indian shares
Q Does the manager have to appoint another one?
+ No. The fund already has one
- Yes. The manager always appoints its own :: Not where the fund has already done so.
- No. Such funds never need a custodian :: They do. This one has it already.
- Yes, as the fund buys Indian shares :: That is why one is needed, but it is in place.
W The duty falls away when the fund has already appointed a custodian under the law that applies to it.
%=PMS/PHD/362
@2|1|T|Twenty lakh, two plans
F Client = Not accredited ; Money = ₹20 lakh ; Wants = Either ordinary PMS, or a portfolio of mutual funds only
Q Which one can it have?
+ Neither of them
- Only the mutual-fund-only service :: That starts at ₹25 lakh.
- Only the ordinary PMS :: That starts at ₹50 lakh.
- Either, if ₹5 lakh follows next year :: The minimum is tested on what is brought in.
W The mutual-fund-only route starts at ₹25 lakh, and ordinary PMS at ₹50 lakh.
%=PMS/PHD/363
@3|1|T|All funds, but look at the plans
F Service = PRIM ; Basket = An index fund, direct. A gold ETF. A liquid fund, regular plan ; Client = Happy with all three
Q Which one has to go?
+ The liquid fund, in the regular plan
- The gold ETF :: Exchange traded funds are allowed.
- The index fund :: Index funds are allowed.
- None. All three are mutual funds :: They are, but only direct plans fit.
W PRIM money goes only into direct plans of mutual funds, including index funds and ETFs.
%=PMS/PHD/365
@2|1|T|Fifteen of which days?
F Principal officer changed = 1 September 2026 ; Clients told = 21 September 2026 ; Officer = "That's within 15 working days"
Q Were the clients told too late?
+ Yes. They had to know by 16 September
- No. 15 working days hadn't passed :: The rule counts calendar days.
- No. They had to know by 30 September :: The period is 15 calendar days.
- Yes. They had to know by 8 September :: Seven days is for a different update.
W A material change is disclosed to clients within fifteen calendar days.
%=PMS/PHD/367
@3|1|T|Inside the window
F Current three-year block ends = 30 September 2028 ; Payment planned = 16 August 2028
Q Is that the right time?
+ Yes. The window opened on 1 July
- No. It is too early :: Three months before 30 September is 1 July.
- No. It had to be paid by 1 July :: That is when the window opens, not when it shuts.
- Yes. Any time in the block will do :: Only its last three months will.
W The fee for the next block is paid within the three months before the current one ends.
%=PMS/PHD/368
@2|1|T|Late, but not too late
F Registered = 1 June 2027 ; Business began = 15 March 2030
Q Was that too late?
+ No. It had until June 2030
- Yes. It had until June 2028 :: The period is three years, not one.
- Yes. It had until December 2029 :: The period is three years, not two and a half.
- No. There is no time limit :: There is one: three years.
W Business has to begin within three years of registration.
%=PMS/PHD/394
@3|2|T|Which deposits count?
F Minimum net worth = ₹5 crore ; Actual net worth = ₹9 crore ; Free bank deposits = ₹40 lakh ; Pledged deposits = ₹80 lakh
Q Is the liquid assets test met?
+ No. Only ₹40 lakh counts
- Yes. ₹1.2 crore counts :: Pledged deposits aren't free of charge, so they don't count.
- Yes. ₹40 lakh is above ₹25 lakh :: The test is 10 per cent of the minimum, not 5.
- No. It needs ₹90 lakh :: The test is on the ₹5 crore minimum, not on actual net worth.
W 10 per cent of the minimum net worth, ₹50 lakh, has to be in liquid assets with no charge on them.
%=PMS/PHD/395
@3|1|T|Two directors, a little less
F Company = Unlisted, wants to sell bonds to the manager's clients ; Director 1 holds = 12 per cent ; Director 2 holds = 7 per cent ; Other links = None
Q Do these holdings make it an associate of the manager?
+ No. Together they hold 19 per cent
- Yes. Together they are above 10 per cent :: The line is above 20 per cent.
- No. Directors' holdings are never added :: They are, but 19 is still under the line.
- Yes. Any holding by a director is enough :: It takes more than 20 per cent.
W Directors' holdings are added, and it takes more than 20 per cent.
%=PMS/PHD/396
@3|1|T|The same draft, a larger client
F Client = Accredited investor, investing ₹12 crore ; Draft agreement = Drops several items on the regulations' list ; Both sides = Agree
Q Does the list stop this draft?
+ No. A client this large is let off the list
- Yes. Every agreement has to follow it :: One kind of client is let off.
- No. All accredited clients are let off :: Only a large value one is, from ₹10 crore.
- Yes. The let-off starts at ₹25 crore :: It starts at ₹10 crore in PMS.
W The list of contents doesn't apply to a large value accredited investor, who invests at least ₹10 crore.
%=PMS/PHD/398
@3|1|T|Research read, then judged
F Fund manager = Reads the group's research, buys some ideas and rejects others ; Own analysis = On file for each decision ; Service = Discretionary
Q Does the bar on acting on others' advice catch this?
+ No. The manager decides for itself
- Yes. Outside research can't be used :: It can be read. The decision has to be the manager's own.
- No. Advice from the group is let off :: The group isn't let off.
- Yes, unless the client sees the research :: Showing it to the client isn't the test.
W A portfolio manager can't invest on another entity's advice. Using research as one input to its own decision is different.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "PMS", "PMS/PHD", 301)
