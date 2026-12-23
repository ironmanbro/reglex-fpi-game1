"""Release 3, December 2026: portfolio management (chapter PMS) cases on the SEBI (Portfolio Managers) Regulations, 2026,
which replace the 2020 Regulations on 1 April 2027. Until then the page labels these files "Rules from 1 April 2027".
Every q1 is verbatim from the gazetted English text; tools/check_quotes.py release3 DIR compares them. Merge with tools/add_cases.py.
On 1 April 2027 also move DOM/PMS/871 (Regulation 26 of 2020) to Regulation 19 of 2026. SEBI has still to specify many limits by circular:
no case here relies on one."""
PM="SEBI (Portfolio Managers) Regulations, 2026 (in force from 1 April 2027), "
SHORT={PM:"PMS Regs 2026, "}
SLOT="CABDDBACADCBBCDA"   # where the right answer goes, so the bank stays balanced
CASES=[]
def c(ch,ref,d,title,facts,q,right,wrong,why,src,clause,quote,key=None):
    """right = the correct option; wrong = three (option, why it is wrong) pairs"""
    ans="ABCD".index(SLOT[len(CASES)%len(SLOT)])
    opts=[o for o,_ in wrong]; no=[n for _,n in wrong]; opts.insert(ans,right); no.insert(ans,None)
    x=dict(d=d,ref=ref,title=title,facts=[list(f) for f in facts],q=q,opts=opts,ans=ans,why=why,no=no,cite=SHORT[src]+clause.replace("Regulation","Reg"),
           ch=ch,status="live",q1s=src+clause,q1=quote,q2s="",q2="",as_of="Dec 2026")
    if key is not None:x["key"]=key
    CASES.append(x)


def p(ref,*a): c("PMS","PMS/"+ref,*a[:7],PM,"Regulation "+a[7],*a[8:])

p("MIN/001",1,"Ten lakh short",[("New client","Wants a managed portfolio of shares"),("Brings","₹40 lakh in cash"),("Status","Not an accredited investor")],
  "Can the manager take this client?","No. The minimum for this client is ₹50 lakh",
  [("Yes. There is no minimum amount","The regulations set one for each client."),("Yes, if the rest comes within a year","The full amount is needed at the start."),("No. The minimum is ₹1 crore","That is the usual minimum for an AIF.")],
  "A portfolio manager can't accept less than ₹50 lakh from a client, unless the client is an accredited investor.","16(3)","The portfolio manager shall not accept funds or securities or a combination thereof worth less than fifty lakh rupees per client.",1)
p("SEG/002",1,"One big account",[("Manager","Runs portfolios for 200 clients"),("Idea","Hold everyone's shares in one shared account"),("Reason","Less paperwork")],
  "Is the idea allowed?","No. Each client's holdings stay separate",
  [("Yes, if a spreadsheet shows who owns what","The accounts themselves must be separate, not only the records."),("Yes, if every client signs a consent form","Consent doesn't remove this duty."),("No, unless the clients hold the same shares","Holding the same shares makes no difference.")],
  "This is a main difference from a mutual fund. Each PMS client's securities sit in a separate account.","16(8)","The portfolio manager shall segregate each client’s holding in securities in separate accounts.",1)
p("NAM/003",1,"Whose name is on the shares?",[("Trade","1,000 shares bought for a client"),("Manager's form","Asks to hold them in the manager's own name"),("Client contract","Allows it")],
  "Should the custodian accept the form?","No. The manager can't hold them in its own name",
  [("Yes, because the client contract allows it","The rule applies even if the contract says otherwise."),("Yes, if the shares move to the client within a month","There is no grace period."),("No. They belong in the custodian's own name","The custodian keeps them safe for the client. It doesn't own them.")],
  "A portfolio manager must not hold client securities in its own name, whatever the contract says.","17(2)(a)(v)","hold the securities belonging to the portfolio account, in its own name on behalf of its clients either by virtue of contract with clients or otherwise.",2)
p("CUS/004",1,"Do we need you?",[("Manager","Manages client portfolios every day"),("Clients","Only twelve"),("Question","\"Are we too small to need a custodian?\"")],
  "Must it appoint a custodian?","Yes. It manages client securities",
  [("No. Twelve clients is under the limit","There is no client-count test."),("No, if its bank keeps the records","A bank account doesn't replace a custodian."),("Only if a client asks for one","The duty is on the manager, asked or not.")],
  "Every portfolio manager appoints a custodian for the securities it manages, unless it gives only advice.","19","Every portfolio manager, other than a portfolio manager who provides only advisory services, shall appoint a custodian in respect of securities managed or administered by it.",0)
p("RET/005",1,"A safe twelve per cent",[("Sales note","\"We assure you 12 per cent a year\""),("Product","Managed share portfolio"),("Fee","Agreed with the client")],
  "Is the note acceptable?","No. No return can be assured at all",
  [("Yes, if past returns were higher","Past returns don't make a promise allowed."),("Yes, if the promise is only spoken","Direct and indirect promises are both ruled out."),("No. Only 8 per cent can be promised","No level of return can be promised.")],
  "The manager can charge an agreed fee, but can't guarantee or assure any return, directly or indirectly.","15(3)(a)","without guaranteeing or assuring, either directly or indirectly, any return",0)
p("AGR/006",1,"Money first, papers later",[("Client","Has sent ₹80 lakh"),("Investment agreement","Not signed yet"),("Manager","Wants to start buying today")],
  "Can it start?","No. The written agreement comes first",
  [("Yes. The money shows the client agrees","Sending money isn't a written agreement."),("Yes, if the client confirms on the phone","The agreement must be in writing."),("Yes, if papers are signed within 30 days","It must be signed before the work begins.")],
  "The manager signs a written investment agreement with the client before taking on the portfolio.","15(1)(a)","Prior to taking up an assignment of management of funds and portfolio on behalf of a client, the portfolio manager shall enter into a written investment agreement with such client",1)
p("BOR/007",1,"A little extra buying power",[("Client portfolio","₹60 lakh"),("Manager's plan","Borrow ₹20 lakh for the client and buy more shares"),("Client","Happy with the idea")],
  "Can the manager borrow?","No. It can't borrow for a client",
  [("Yes. The client is happy with it","The ban has no exception for consent."),("Yes, up to half the portfolio","No borrowing limit exists, because borrowing isn't allowed."),("Yes, if it borrows shares and not cash","Borrowing funds and borrowing securities are both ruled out.")],
  "A portfolio manager can't borrow funds or securities on a client's behalf.","16(12)","The portfolio manager shall not borrow funds or securities on behalf of the client.",1)
p("MIN/008",2,"The accredited client",[("Client","Accredited investor"),("Brings","₹20 lakh"),("Papers","Terms agreed, and disclosed in the Disclosure Document")],
  "Can the manager accept ₹20 lakh?","Yes. The minimum doesn't apply here",
  [("No. Every client needs ₹50 lakh","Accredited investors are carved out."),("No. Accredited investors need ₹10 crore","That amount makes one a \"large value\" accredited investor."),("Yes, but only for buying mutual funds","This exception isn't tied to mutual funds.")],
  "The ₹50 lakh minimum doesn't apply to an accredited investor, if the terms are agreed and properly disclosed.","16(4)","shall not apply to an accredited investor, subject to appropriate disclosures in the Disclosure Documents and the terms agreed between the client and the portfolio manager.",0)
p("MIN/009",2,"Part shares, part cash",[("Client","Not accredited"),("Shares handed over","Worth ₹30 lakh"),("Cash","₹25 lakh"),("Junior's note","\"Neither reaches ₹50 lakh\"")],
  "Does the client meet the minimum?","Yes. The shares and cash are added up",
  [("No. The cash alone must be ₹50 lakh","The rule doesn't ask for cash alone."),("No. The shares alone must be ₹50 lakh","Either one, or a mix, can make up the amount."),("Yes, but only the cash can be managed","Securities can be handed over for management too.")],
  "The ₹50 lakh can be money, securities or both. Here it adds up to ₹55 lakh.","16(3)","The portfolio manager shall not accept funds or securities or a combination thereof worth less than fifty lakh rupees per client.",3)
p("FEE/010",2,"Pay before we begin",[("New client","₹1 crore portfolio"),("Fee letter","2 per cent joining fee, due before any work"),("Yearly fee","Agreed separately")],
  "Is the joining fee allowed?","No. A fee can't be charged up front",
  [("Yes, if it is under 2.5 per cent","No size of up-front fee is allowed."),("Yes, if the Disclosure Document shows it","Disclosing it doesn't make it allowed."),("No. Only return-based fees are allowed","Fixed fees, return-based fees or a mix are all allowed.")],
  "A portfolio manager can charge a fixed fee, a return-based fee or both, but no up-front fee.","15(3)(b)","The portfolio manager shall not charge, directly or indirectly, any up–front fees from the clients.",1)
p("LND/011",2,"Lending the client's shares",[("Manager","Wants to lend a client's shares through the lending scheme"),("Client","Said yes on a call"),("In writing","Nothing")],
  "Can the lending go ahead?","Not yet. Written authority is needed",
  [("Yes. A call is enough","The regulation asks for it in writing."),("Yes. A discretionary manager can decide","Discretion over investments doesn't cover lending."),("No. Client shares can never be lent","They can, with the client's written authority.")],
  "Securities lending is allowed only if the client has authorised it in writing.","17(3)(g)","The portfolio manager may, subject to authorization by the client in writing, participate in securities lending.",2)
p("OFF/012",3,"From one client to another",[("Instruction","Move 5,000 listed shares from Client A to Client B, off market"),("Reason","\"To balance the portfolios\""),("Client consent","General consent in the contract")],
  "Should the custodian process it?","No. General consent isn't enough",
  [("Yes. Both are clients of one manager","Sharing a manager isn't one of the permitted reasons."),("Yes. The contract covers it","Consent must be specific to each transaction."),("No. Off-market transfers are never allowed","A few are, such as settling the client's own trades.")],
  "Off-market transfers are allowed only for listed reasons. One is the client's specific consent for that transaction. A general clause doesn't meet it.","17(3)(d)(iv)","with specific consent of the client for each transaction;",2)
p("AGG/013",2,"One order, many clients",[("Order","One purchase for 40 clients"),("Filled","In three lots at ₹98, ₹100 and ₹103"),("Plan","Give the ₹98 lot to the biggest client")],
  "How must the shares be shared out?","Pro rata, at the day's weighted average price",
  [("Cheapest shares to the biggest client","Every client in the order gets the same average price."),("By drawing lots among the 40 clients","The method is set. It isn't left to chance."),("As the manager decides, if it is written down","A written note doesn't change the method.")],
  "When orders are combined, each client gets a proportionate share at the weighted average price of the day.","17(3)(b)","inter se allocation shall be done on a pro rata basis and at weighted average price of the day's transactions.",2)
p("OPN/014",3,"Shares without an owner",[("Bought today","50,000 shares for several clients"),("Allocated by close","46,000"),("Manager","\"We will place the other 4,000 tomorrow\"")],
  "Is that acceptable?","No. All of it must be allocated today",
  [("Yes. It has until settlement day","The allocation can't be left open after the day."),("Yes, if under 10 per cent is left over","No leftover share is allowed."),("Yes, if the manager holds them for itself","Client purchases can't be parked with the manager.")],
  "A manager can't carry an open position in allocating the day's purchases or sales.","17(3)(c)","The portfolio manager shall not keep any open position in respect of allocation of sales or purchases effected in a day.",2)
p("MFU/015",2,"The plan with a commission",[("Manager","Buying mutual fund units for a client"),("Picks","The regular plan, which pays a distributor"),("Reason","\"It is the same scheme\"")],
  "Is this allowed?","No. The manager must use the direct plan",
  [("Yes. It is the same scheme and portfolio","The regular plan carries distribution costs."),("Yes, if the commission goes to the client","The rule is about the plan, not who gets the money."),("No. A manager can't buy mutual funds","It can, through direct plans.")],
  "A portfolio manager buys mutual funds only through direct plans, and charges no distribution fee.","17(1)(g)","The portfolio manager may invest in mutual funds only through direct plans and shall not charge any kind of distribution related fees to the client.",1)
p("IPO/016",2,"A bid for the new issue",[("Date","May 2027"),("Manager","Wants to bid for clients in a share IPO"),("Desk note","\"PMS money can't go into IPOs\"")],
  "Is the note right?","No. The new rules allow share IPOs",
  [("Yes. Only listed shares can be bought","The 2026 regulations name share IPOs as well."),("Yes, unless SEBI approves each bid","No approval for each bid is asked for."),("No, but only for accredited clients","The rule isn't limited to them.")],
  "From 1 April 2027 the list of permitted investments names initial public offers of shares.","17(1)(b)","initial public offer for equity securities, primary market issuance for debt securities,",0)
p("OTH/017",2,"Outsourcing the thinking",[("Manager","Has no small-company expertise"),("Plan","Put client money with another portfolio manager"),("Other manager","Also registered with SEBI")],
  "Is the plan allowed?","No. It can't use another manager's portfolio",
  [("Yes. The other manager is registered too","Registration of the second manager doesn't help."),("Yes, up to a quarter of each client's money","No share is allowed."),("Yes, if the client pays only one set of fees","The ban isn't about double fees.")],
  "A portfolio manager can't place client money in a portfolio run by another portfolio manager.","17(2)(a)(ii)","invest the clients’ funds in the portfolio managed or administered by another portfolio manager;",1)
p("REL/018",3,"A bond from the family",[("Manager","Wants a bond for its clients"),("Issuer","The manager's own associate company"),("Credit rating","None"),("Client consent","Given")],
  "Can it buy the bond?","No. Unrated paper of an associate is barred",
  [("Yes. The client's consent settles it","Consent is needed for associates, but it doesn't cure a missing rating."),("Yes, if the bond pays more than the market does","The return makes no difference."),("No. Securities of associates are always barred","Associates' securities can be bought, with consent and other conditions.")],
  "Clients' money can't go into unrated securities of the manager's related parties or associates, even with consent.","17(1)(i)","The portfolio manager shall not be allowed to invest clients’ funds in unrated securities of its related parties or associates.",2)
p("REL/019",2,"Shares in a sister company",[("Manager","Wants listed shares for clients"),("Issuer","The manager's associate"),("Client consent","Will be asked after the purchase")],
  "What is wrong?","The client's consent must come before the purchase",
  [("Nothing. Listed shares need no consent","Associates' securities need it, listed or not."),("Nothing, if clients are told in the next report","Telling them later isn't prior consent."),("Shares of an associate can never be bought","They can, with prior consent.")],
  "To invest in its related parties or associates, a manager first gets the client's consent.","15(1)(c)","The portfolio manager may make investments in the securities of its related parties or its associates only after obtaining the prior consent of the client",2)
p("FPI/020",2,"A foreign fund asks",[("Client","A registered FPI"),("Wants","An Indian portfolio manager to run its money"),("Desk note","\"PMS is for residents only\"")],
  "Is the note right?","No. FPIs may use a portfolio manager",
  [("Yes. FPIs must decide every trade themselves","The regulations let them use a manager."),("Yes, unless RBI gives its approval","This regulation asks for no RBI approval."),("No, but only Category I FPIs may do so","The regulation doesn't separate the categories.")],
  "Foreign portfolio investors may use a portfolio manager's services. FPI rules on what they can buy still apply.","18","Foreign portfolio investors may avail the services of a portfolio manager.",0)
p("EFM/021",3,"A second custodian?",[("Portfolio manager","Acts as eligible fund manager for an offshore fund"),("Fund","Registered FPI that already has a custodian"),("Checklist","\"Manager must appoint a custodian\"")],
  "Is another custodian needed?","No. The fund's own custodian is enough",
  [("Yes. The manager must always appoint one","The duty falls away if the fund has already appointed one."),("Yes, one for shares and another for bonds","Nothing asks for two."),("No. Offshore funds never need a custodian","The fund needs one for Indian investments, and it already has one.")],
  "An eligible fund manager appoints a custodian for Indian investments, unless the fund has already done so under its own rules.","11(1)(i)","shall not apply in case an eligible investment fund has already appointed a custodian under the applicable act or regulations;",1)
p("COI/022",3,"Side by side with the fund",[("Manager","Co-investment portfolio manager for an AIF's investors"),("AIF holds","Unlisted shares of Company X"),("Plan","Put 20 per cent of client money into listed shares")],
  "Is the plan allowed?","No. All of it goes into the AIF's unlisted companies",
  [("Yes. Up to a quarter may be in listed shares","No part may go into listed shares."),("Yes, if the AIF's investors all agree to the plan","Agreement doesn't change the 100 per cent rule."),("No. Co-investment managers can't manage money","They can, alongside the AIF.")],
  "A co-investment portfolio manager puts all its assets into unlisted securities of the companies its AIFs invest in.","12(5)","The co–investment portfolio manager shall invest hundred percent of the assets under management in unlisted securities of investee companies",2)
p("COI/023",3,"Leaving before the fund",[("Client","Co-invested in Company X beside an AIF"),("AIF","Still holds its full stake"),("Request","Client wants its money out now")],
  "Can the client exit now?","No. It can't leave before the AIF does",
  [("Yes. A PMS client may always leave early","For co-investment, exits follow the AIF."),("Yes, if it accepts a lower price than the AIF","Price isn't the test."),("Yes, once it has held the shares for one year","The regulation follows the AIF's exit, not a one-year clock.")],
  "A co-investor can withdraw early only to the extent the AIF has also exited that company.","12(3)(c)","shall be allowed to the extent that the Alternative Investment Fund has also made an exit from respective investment in such investee companies.",1)
p("PRM/024",2,"The mutual-fund-only route",[("Client","Brings ₹30 lakh"),("Service","PRIM, the new route that buys only mutual funds"),("Desk note","\"Minimum is ₹50 lakh\"")],
  "Is ₹30 lakh enough?","Yes. PRIM starts at ₹25 lakh",
  [("No. PRIM also needs ₹50 lakh","The ₹50 lakh rule is switched off for PRIM."),("No. PRIM needs ₹1 crore","That is the usual AIF minimum."),("Yes. PRIM has no minimum","It has one, and ₹30 lakh is above it.")],
  "PRIM is a new route for portfolios made only of mutual fund units. Its minimum is ₹25 lakh a client.","33(1)","The portfolio manager shall not accept funds or securities or a combination thereof worth less than twenty–five lakh rupees from a client.",1)
p("PRM/025",2,"Just one share",[("Client","In a PRIM portfolio"),("Manager","Sees a good listed share"),("Plan","Add it to the portfolio")],
  "Can it add the share?","No. PRIM holds only mutual fund units",
  [("Yes, if it stays under 5 per cent","No direct shares are allowed, whatever the size."),("Yes, if a mutual fund also holds the share","The client can hold it only through a fund's direct plan."),("No. PRIM can hold only index funds","Index funds are one option. Other direct plans are allowed.")],
  "PRIM money goes only into direct plans of Indian mutual funds, including index funds, exchange traded funds and specialised investment funds.","32","The portfolio managers shall invest funds of the client only in direct plans of mutual funds in India including index funds, exchange traded funds and specialized investment funds.",0)
p("REP/026",2,"See you next year",[("Contract","One report to the client each year"),("Client","Signed it"),("Portfolio","₹70 lakh")],
  "Is a yearly report enough?","No. The longest gap is three months",
  [("Yes. The client agreed to it","The contract can't go past three months."),("Yes, for portfolios under ₹1 crore","No size exception exists."),("No. Reports must go out every day","The outer limit is three months.")],
  "The contract sets how often reports go out, but the gap can't be more than three months. The client can also ask for one.","24(1)","as agreed in the contract, but not exceeding a period of three months and as and when required by the client",0)
p("WTH/027",3,"Locked in, says the contract",[("Contract","No withdrawal for three years"),("Year one","SEBI suspends the manager's certificate"),("Client","Asks for its money and shares back")],
  "Can the client take them out?","Yes. A suspension overrides the contract",
  [("No. The client agreed to three years","The right applies whatever the agreement says."),("No. The client must wait for the suspension to end","The suspension itself gives the right to leave."),("Yes, but the shares must be sold first","The client can withdraw funds and securities.")],
  "If the certificate is suspended or cancelled, the client can withdraw funds and securities early, whatever the contract says.","17(4)(a)(ii)","suspension or cancellation of the certificate of registration of the portfolio manager by the Board;",1)
p("GRV/028",2,"The complaint in the tray",[("Complaint received","1 June"),("Today","25 June"),("Reply","None yet")],
  "Is the manager late?","Yes. It had 21 calendar days",
  [("No. It has 30 calendar days","The limit is shorter."),("No. It has 21 working days","They are calendar days, not working days."),("No. There is no fixed limit","The regulations set one.")],
  "A portfolio manager settles a client's complaint promptly, and within 21 calendar days at the latest.","16(14)","The Portfolio Manager shall redress investor grievances promptly but not later than twenty–one calendar days from the date of receipt of the grievance",1)
p("DOC/029",2,"A big change, quietly made",[("Manager","Made a material change to its Disclosure Document"),("Changed on","1 July"),("Plan","Tell clients in the September report")],
  "By when must clients be told?","Within 15 calendar days of the change",
  [("In the next three-monthly report","That would be too late."),("Within six months of the year-end","That is for the yearly update."),("Only when a client asks about it","The manager must tell them.")],
  "Clients are told of a material change to the Disclosure Document within 15 calendar days.","15(2)(i)","The portfolio manager shall disclose any material change in the Disclosure Document to the clients within fifteen calendar days of effecting the change.",2)
p("LVA/030",3,"All in unlisted shares",[("Client","Accredited investor"),("Agreement","₹12 crore minimum"),("Wants","Everything in unlisted securities"),("Papers","Terms agreed and disclosed")],
  "Can the manager do it?","Yes. For this client the limit is 100 per cent",
  [("No. A PMS can't buy any unlisted securities","It can, within limits SEBI sets."),("No. Only an AIF may hold 100 per cent unlisted","A large value accredited client may do this in a PMS."),("Yes. Any PMS client can choose this if they sign","Only a large value accredited investor can.")],
  "An accredited investor with an agreement of ₹10 crore or more may have the whole portfolio in unlisted securities.","17(1)(f)","investment up to hundred percent of the assets under management of the large value accredited investors in unlisted securities,",1)
p("COM/031",3,"Two hats",[("Firm","An ordinary portfolio manager"),("Principal officer","Makes the investment decisions"),("Proposal","The same person also becomes compliance officer")],
  "Can one person do both?","No. The roles must be separate",
  [("Yes, if the person holds the right certificates","Qualifications don't remove the conflict."),("Yes, if the firm has under ten clients","Size isn't an exception here."),("No, unless clients agree in writing","Client agreement doesn't change it.")],
  "The compliance officer watches the business, so it can't be the principal officer. Co-investment portfolio managers have an exception.","27(3)","shall not be assigned to the principal officer appointed in terms of regulation 4(b)(i) of these regulations",2)
p("NWT/032",3,"Worth enough, but all tied up",[("Applicant's net worth","₹5 crore"),("Held as","Office building and furniture"),("Cash and similar","₹10 lakh")],
  "Does it meet the net worth rule?","No. It needs ₹50 lakh in liquid assets",
  [("Yes. ₹5 crore is all that is asked for","Part of it must also be liquid and free of any charge."),("No. The full ₹5 crore must be held in cash","Only a tenth of the minimum must be liquid."),("No. The minimum net worth is now ₹10 crore","The minimum is ₹5 crore.")],
  "At least 10 per cent of the ₹5 crore minimum must be in liquid assets with no charge on them. That is ₹50 lakh.","4(a)(iv)(c)","The applicant shall ensure to deploy at least ten percent of minimum net worth requirement in liquid assets",2)
p("REC/033",2,"Spring cleaning",[("Manager","Wants to delete old client records"),("Age","Three years"),("Clients","Left long ago")],
  "Can the records go?","No. They are kept for five years",
  [("Yes. The clients have left","Leaving doesn't shorten the period."),("Yes. Three years is enough","The minimum is five."),("No. They are kept for eight years","Eight years is the rule for an FVCI.")],
  "A portfolio manager keeps its books and records for at least five years.","22","for a minimum period of five years.",1)
p("DAT/034",2,"Which rulebook today?",[("Today","15 March 2027"),("Question","A client's PMS complaint"),("Desk","Opens the 2026 regulations")],
  "Which regulations are in force?","The 2020 regulations",
  [("The 2026 regulations","They were made in 2026 but start on 1 April 2027."),("Both sets together","The old set applies until the new one begins."),("Whichever the client picks","The date decides, not the client.")],
  "The 2026 regulations take effect on 1 April 2027. The 2020 regulations apply until then and are repealed on that day.","1(2)","These regulations shall come into effect from April 1, 2027.",0)
p("SPC/035",2,"Never meant to be delivered",[("Trade","Shares bought in the morning"),("Plan","Settle only the price difference by evening"),("Type","Cash market, not a derivative")],
  "Can the manager do this for a client?","No. The trade must end in delivery",
  [("Yes, if the client gains from it","A gain doesn't change the kind of trade."),("Yes, if the shares are very liquid","Liquidity isn't part of the test."),("No. Derivatives are the only trades banned","Derivatives are the exception, not the ban.")],
  "Trades for clients settle by actual delivery. Settling only the difference counts as speculative, except in derivatives.","17(2)(a)(iv)","ultimately settled otherwise than by actual delivery or transfer of security except the transactions in derivatives;",1)
