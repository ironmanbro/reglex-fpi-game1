"""Release 1, December 2026: mutual fund (chapter MF), AIF and IPO cases from the custody desk, plus five FPI debt cases
rewritten after RBI's change of 4 December 2026. Every q1 is verbatim from the source named beside it, with
amendment-footnote markers removed; tools/check_quotes.py release1 DIR compares them. Merge with tools/add_cases.py."""
MF="SEBI (Mutual Funds) Regulations, 2026, "
AI="SEBI (Alternative Investment Funds) Regulations, 2012, "
IC="SEBI (Issue of Capital and Disclosure Requirements) Regulations, 2018, "
IM="SEBI ICDR Master Circular 9 Feb 2026, HO/49/14/14(2)2026-CFD-POD2/I/4518/2026, "
RC="RBI circular 4 Dec 2026, A.P. (DIR Series) Circular No. 31, RBI/2026-27/325"
RD="RBI (Non-resident Investment in Debt Instruments) Directions, 2026, "
SHORT={MF:"MF Regs 2026, ",AI:"AIF Regs 2012, ",IC:"ICDR Regs 2018, ",IM:"ICDR Master Circular 9 Feb 2026, ",RC:RC,RD:"RBI Debt Directions 2026, "}
SLOT="CADBBDACDBCAACBD"   # where the right answer goes, so the bank stays balanced
CASES=[]
def c(ch,ref,d,title,facts,q,right,wrong,why,src,clause,quote,key=None):
    """right = the correct option; wrong = three (option, why it is wrong) pairs"""
    ans="ABCD".index(SLOT[len(CASES)%len(SLOT)])
    opts=[o for o,_ in wrong]; no=[n for _,n in wrong]; opts.insert(ans,right); no.insert(ans,None)
    x=dict(d=d,ref=ref,title=title,facts=[list(f) for f in facts],q=q,opts=opts,ans=ans,why=why,no=no,cite=SHORT[src]+clause.replace("Regulation","Reg"),
           ch=ch,status="live",q1s=src+clause,q1=quote,q2s="",q2="",as_of="Dec 2026")
    if key is not None:x["key"]=key
    CASES.append(x)

# ======== FPI debt cases rewritten after 4 December 2026 ========
c("IV","INV/DFL/444",2,"Defaulted bonds and the old debt limit",[("FPI","Zephyr Fund is buying corporate bonds in default"),("Desk note","\"Check headroom in the corporate debt limit first\""),("Date","15 December 2026")],
  "Is the desk note still right?","No. The corporate debt limit has gone",
  [("Yes. The 15 per cent limit still applies","RBI withdrew that limit on 4 December 2026."),("Yes, but only the issue-wise limit applies","The issue-wise limit was withdrawn at the same time."),("No. Defaulted bonds count against the equity limit","They are corporate debt, not equity.")],
  "On 4 December 2026 RBI withdrew the overall 15 per cent limit on FPI holdings of corporate bonds, and the issue-wise limit with it. The other conditions for corporate debt still apply.",
  RC,"","The investment limit of 15 per cent of the outstanding stock of corporate bonds stands withdrawn as do the issue-wise limit and the minimum residual maturity requirement.",1)
c("IV","INV/DBT/410",2,"Bond that never lists",[("FPI","Category I fund"),("Bought","A \"to be listed\" corporate bond"),("Now","The time SEBI allows for listing has run out")],
  "What must the FPI do?","Sell it at once",
  [("Nothing. Listing can come later","Once SEBI's period has passed, the FPI can't simply wait."),("Convert it to FDI","A bond doesn't become FDI because it failed to list."),("Hold it but refuse the coupons","The Directions ask for a sale. They say nothing about refusing coupons.")],
  "An FPI may buy corporate debt that is about to be listed. If it isn't listed within the period SEBI prescribes, the FPI must sell it immediately.",
  RD,"para 20(3)","If the corporate debt security is not listed within such period prescribed by Securities and Exchange Board of India (SEBI) for the purpose, the FPI shall immediately sell the corporate debt security to the issuer or to a third party.",2)
c("IV","INV/DBT/433",3,"Who can take the unlisted bond?",[("FPI","Umber Fund must sell a bond that missed its listing date"),("Issuer","Says it is short of cash"),("Offer","Another investor will buy the bond today")],
  "Can Umber sell to the other investor?","Yes. The buyer can be the issuer or a third party",
  [("No. Only the issuer may take it back","The Directions name the issuer or a third party."),("No. It must wait until the issuer has cash","The sale must be immediate. Another buyer is allowed."),("Yes, but only after SEBI approves the buyer","The paragraph asks for no approval of the buyer.")],
  "RBI's December 2026 Directions let the FPI sell to the issuer or to a third party. The offer terms must also oblige the issuer to buy the bond back in this situation.",
  RD,"para 20(3)","the FPI shall immediately sell the corporate debt security to the issuer or to a third party. For this purpose, the terms of offer to an FPI investing in such securities shall contain a clause requiring the issuer to immediately redeem / buyback the corporate debt security in such an eventuality.",2)
c("IV","INV/DBT/411",3,"The very short debt fund",[("FPI","Category II fund"),("Wants to buy","Units of a debt mutual fund scheme"),("Scheme portfolio","Macaulay duration of seven months"),("Date","After 4 December 2026")],
  "Can the FPI buy these units?","No. The duration is under one year",
  [("Yes. Debt fund units have no conditions","The Directions rule out short debt schemes by name."),("Yes, because the corporate debt limit has gone","The limit has gone, but this restriction has not."),("No. FPIs can't buy mutual fund units at all","Only debt schemes with maturity or duration under one year are ruled out here.")],
  "The overall limit was withdrawn, but some instruments stay off the list. A debt scheme whose maturity or Macaulay duration is under one year is one of them.",
  RD,"para 20(1)(ii)","debt mutual fund schemes with maturity or Macaulay duration of the portfolio less than one year",2)
c("IV","INV/DBT/434",2,"A fresh request for the Voluntary Retention Route",[("FPI","Vesper Fund"),("Request","Put new money in under the Voluntary Retention Route"),("Date","20 December 2026")],
  "What should the custodian say?","New VRR investment is closed",
  [("Yes, if Vesper commits for three years","A retention promise no longer opens the route."),("Yes, within the corporate debt limit","That limit has gone, and the route is closed to new money."),("Existing VRR investments must be sold too","Existing commitments continue under the old terms until the retention period ends.")],
  "RBI withdrew the Voluntary Retention Route on 4 December 2026. New corporate debt investment goes through the Single Access Route. Existing commitments run on under the old terms.",
  RC,"","The VRR stands withdrawn and further investments under this Route shall not be permitted. Existing commitments under the VRR shall continue to be governed by the extant provisions till the completion of the applicable retention period.",2)

# ======== MUTUAL FUNDS ========
c("MF","MFU/AST/001",1,"Two schemes, one account",[("Mutual fund","Marigold Mutual Fund"),("Schemes","An equity scheme and a debt scheme"),("Request","One shared securities account to save effort")],
  "Should the custodian set it up?","No. Each scheme needs its own account",
  [("Yes, both schemes belong to one mutual fund","Belonging to the same fund isn't enough. Schemes are kept apart."),("Yes, if the fund manager keeps a split in a spreadsheet","The rule separates the accounts themselves, not just the records."),("No, unless the schemes share a fund manager","A shared manager makes no difference.")],
  "Each scheme's assets and liabilities are kept apart from the others. That covers bank accounts and securities accounts.",
  MF,"Fourth Schedule, Part A, para 7","The trustees and asset management companies shall ensure that the assets and liabilities of each scheme are segregated and ring-fenced from other schemes of the mutual fund; and bank accounts and securities accounts of each scheme are segregated and ring-fenced.",2)
c("MF","MFU/AST/002",1,"Whose name goes on the shares?",[("Buyer","Marigold Equity Scheme"),("Run by","Marigold Asset Management Ltd"),("Trade","10,000 listed shares")],
  "In whose name are the shares held?","The mutual fund, for that scheme",
  [("The asset management company","The company manages the money. It doesn't own the securities."),("The custodian","The custodian keeps the securities safe for the fund."),("The fund manager","A fund manager never holds scheme assets personally.")],
  "Securities a mutual fund buys are placed in the mutual fund's name on account of the scheme concerned.",
  MF,"Sixth Schedule, para 7","Every mutual fund shall get the securities purchased or transferred in the name of the mutual fund on account of the concerned scheme except in respect of such securities as may be specified by the board from time to time.",0)
c("MF","MFU/SET/011",1,"Bought, but never delivered",[("Scheme","Buys shares on the exchange in the morning"),("Dealer's idea","Settle only the price difference, take no shares"),("Trade type","Ordinary cash purchase, no derivative")],
  "Is the dealer's idea allowed?","No. The scheme must take delivery",
  [("Yes, if the difference is a profit","The rule doesn't depend on profit."),("Yes, for large schemes only","Scheme size makes no difference."),("No, unless the custodian agrees","A custodian can't waive the rule.")],
  "Mutual funds buy and sell on the basis of deliveries. When a scheme buys, it takes the securities. When it sells, it delivers them.",
  MF,"Sixth Schedule, para 6","Every mutual fund shall buy and sell securities on the basis of deliveries and shall in all cases of purchases, take delivery of relevant securities and in all cases of sale, deliver the securities:",1)
c("MF","MFU/SET/012",1,"Paper certificates at the counter",[("Scheme","Agreed to buy listed shares"),("Seller","Offers paper share certificates"),("Exception","SEBI has specified none for these shares")],
  "Can the trade settle this way?","No. It must settle in demat form",
  [("Yes, if the certificates are genuine","Genuine or not, paper isn't the form the rule asks for."),("Yes, if the custodian has a vault","A vault doesn't change how the fund must settle."),("No. Paper needs the trustees' consent","Trustee consent isn't an exception. Only SEBI can specify one.")],
  "Mutual funds settle only in dematerialised securities, apart from instruments SEBI specifies.",
  MF,"Regulation 41(3)","The mutual fund shall settle their transactions only in dematerialised securities except for such instruments as may be specified by the Board from time to time.",1)
c("MF","MFU/SET/013",2,"A quiet short sale",[("Scheme","Wants to short sell a listed share"),("Buyer","A private counterparty, off the exchange"),("Reason","Better price than on screen")],
  "Can the short sale go ahead off the exchange?","No. It must be on a recognised stock exchange",
  [("Yes. A better price justifies it","Price isn't an exception to the rule."),("Yes, if the scheme borrows the shares first","Borrowing may be part of a short sale, but the trade still belongs on the exchange."),("No. Mutual funds can never short sell","They can, on an exchange and within SEBI's framework.")],
  "A scheme's short sale is executed on a recognised stock exchange and follows SEBI's framework for short selling and securities lending.",
  MF,"Regulation 41(7)","Any short selling transaction for the mutual fund schemes shall be executed on a recognized stock exchange and shall be subject to the framework for short selling and securities lending and borrowing specified by the Board from time to time.",1)
c("MF","MFU/SET/014",2,"Moving bonds between sister schemes",[("From","Marigold Short Debt Scheme"),("To","Marigold Bond Scheme, same mutual fund"),("Instruction","Transfer ₹40 crore of bonds")],
  "Is a transfer between two schemes allowed?","Yes, subject to SEBI's conditions",
  [("Yes, freely, because the owner is the same fund","Schemes are kept apart, so moves between them carry conditions."),("No. Schemes can never deal with each other","The regulation permits these transfers, with conditions."),("Only if the custodian sets the price","The regulation gives the custodian no such role.")],
  "Transfers between schemes of one mutual fund are allowed, but only under the conditions SEBI specifies. The instruction isn't just an internal book entry.",
  MF,"Regulation 41(8)","Any transfers of investments between schemes within the same mutual fund shall be permitted subject to such conditions as specified by the Board from time to time.",1)
c("MF","MFU/BOR/021",1,"How much can the scheme borrow?",[("Scheme net assets","₹1,000 crore"),("Need","₹250 crore to pay redemptions"),("Plan","Borrow all of it from a bank for one month")],
  "Is the plan within the limit?","No. The most is ₹200 crore",
  [("Yes. There is no cap for redemptions","The purpose is allowed, but the cap still applies."),("No. The most is ₹100 crore","That would be 10 per cent. The cap is 20 per cent."),("Yes, because it is for under six months","The time limit is a second test. The amount must pass too.")],
  "A scheme may borrow up to 20 per cent of its net assets for needs like redemptions. 20 per cent of ₹1,000 crore is ₹200 crore.",
  MF,"Regulation 42(1)(a)","such borrowing not exceeding twenty per cent of the net assets of the scheme; and",1)
c("MF","MFU/BOR/022",2,"The loan that keeps rolling",[("Scheme","Borrowed 10 per cent of net assets to pay redemptions"),("Taken","1 January"),("Bank offers","To extend the loan to 31 August")],
  "Can the scheme accept the extension?","No. Six months is the longest it can borrow",
  [("Yes. The amount is under 20 per cent","The amount is fine, but the time limit is separate."),("Yes, if the trustees approve","The regulation has no trustee exception to the six months."),("No. Three months is the maximum","The limit is six months, not three.")],
  "Borrowing for redemptions has two limits: 20 per cent of net assets, and six months. January to the end of August is eight months.",
  MF,"Regulation 42(1)(b)","duration of such borrowing not exceeding a period of six months.",2)
c("MF","MFU/BOR/023",2,"Borrowing to buy the dip",[("Market","Down 8 per cent this week"),("Fund manager","Wants to borrow 5 per cent of net assets"),("Use","Buy more shares while they are cheap")],
  "Can the scheme borrow for this?","No. Buying more shares isn't a permitted purpose",
  [("Yes. It is well under 20 per cent","The cap matters only once the purpose is allowed."),("Yes, if it is repaid within six months","The time limit doesn't fix a purpose that isn't allowed."),("No. Mutual funds can never borrow","They can, for temporary needs such as redemptions.")],
  "Ordinary borrowing is allowed for temporary cash needs such as redemptions, interest or payouts to unitholders. Investing more isn't on the list.",
  MF,"Regulation 42(1)","The mutual fund shall not borrow except to meet temporary liquidity needs for the purpose of repurchase or redemption of units or payment of interest or Income Distribution cum Capital Withdrawal payout to the unitholders",2)
c("MF","MFU/BOR/024",3,"Out by noon, in by four",[("Morning","Scheme must pay out ₹300 crore"),("Afternoon","₹300 crore arrives from bond maturities, same day"),("Net assets","₹1,000 crore"),("Plan","Borrow ₹300 crore for a few hours")],
  "Does the 20 per cent cap block this?","No. The usual limits don't restrict intraday borrowing for a timing gap",
  [("Yes. ₹300 crore is 30 per cent of net assets","The cap is in sub-regulation (1), which doesn't restrict intraday borrowing of this kind."),("Yes. Mutual funds can't borrow within the day","The regulation expressly allows for it."),("No, because redemptions are always exempt","Redemption borrowing is normally capped. The same-day gap is what matters.")],
  "Borrowing within the day to cover a gap between money going out and coming in isn't restricted by the ordinary limits. SEBI's conditions for it still apply.",
  MF,"Regulation 42(2)","Nothing in sub-regulation (1) shall restrict the mutual funds from intraday borrowing for addressing timing mismatch between outflows and inflows of a scheme, subject to such conditions as specified by the Board.",1)
c("MF","MFU/BOR/025",1,"A loan to a friendly company",[("Scheme","Has ₹50 crore of idle cash"),("Company","Asks for a three-month loan at 11 per cent"),("Security","It offers to pledge shares")],
  "Can the scheme lend the money?","No. A mutual fund can't give loans",
  [("Yes. The pledge protects the scheme","Security doesn't turn a banned loan into an allowed one."),("Yes, for up to six months","Six months is the limit on the scheme's own borrowing."),("No, unless the rate is above 12 per cent","No interest rate makes it acceptable.")],
  "Unless the regulations expressly say otherwise, a mutual fund doesn't advance loans for any purpose.",
  MF,"Regulation 42(3)","Save as otherwise expressly provided under these regulations, the mutual fund shall not advance any loans for any purpose.",1)
c("MF","MFU/BOR/026",2,"Lending shares, not money",[("Scheme","Holds 5 lakh listed shares it won't sell soon"),("Idea","Lend them for a fee through securities lending"),("Objection","\"Mutual funds can't lend anything\"")],
  "Is the objection right?","No. It can lend securities under SEBI's framework",
  [("Yes. All lending is banned","The ban is on loans of money. Securities lending has its own rule."),("Yes, unless the shares are unlisted","Being unlisted wouldn't help. The framework is what allows it."),("No. It may lend shares on any terms","The lending must follow SEBI's framework.")],
  "A mutual fund can't advance loans, but it may lend and borrow securities under SEBI's short selling and securities lending framework.",
  MF,"Regulation 42(4)","The mutual fund may lend and borrow securities in accordance with the framework relating to short selling and securities lending and borrowing specified by the Board.",2)
c("MF","MFU/GLD/031",1,"The gold fund that fancied a bank",[("Scheme","A gold exchange traded fund"),("Order","Buy ₹5 crore of a bank's shares"),("Reason","\"Gold looks expensive today\"")],
  "Does the order fit the scheme?","No. Its money goes into gold and related instruments",
  [("Yes. Any listed share is allowed","That is the rule for other schemes, not a gold ETF."),("Yes, up to 20 per cent","No 20 per cent allowance for shares appears in this rule."),("No, unless the shares are of a mining company","A mining company's share isn't mentioned as an exception.")],
  "A gold ETF invests only in gold or gold related instruments, apart from what it needs to keep ready for redemptions.",
  MF,"Regulation 41(4)(a)","the funds of any such scheme shall be invested only in gold or gold related instruments or silver or silver related instruments, as the case may be, in accordance with its investment objective, except to the extent necessary to meet the liquidity requirements for honouring redemptions requests",0)
c("MF","MFU/GLD/032",2,"Cash waiting to become gold",[("Scheme","Silver exchange traded fund"),("Cash","₹12 crore received today"),("Silver purchase","Planned for next week")],
  "Where can the cash wait?","In a short-term deposit with a scheduled commercial bank",
  [("In shares of a silver producer","This rule offers bank deposits for waiting money, not shares."),("With the asset management company","Scheme money doesn't sit with the manager."),("In a loan to the silver supplier","A mutual fund can't advance loans.")],
  "Until the money is invested in the metal, the scheme may place it in short-term deposits of scheduled commercial banks.",
  MF,"Regulation 41(4)(b)","pending deployment of funds in accordance with clause (a), the mutual fund may invest such funds in short-term deposits of scheduled commercial banks.",2)
c("MF","MFU/NAV/041",1,"Once a week is easier",[("Fund house","Calculates scheme NAV every Friday"),("Reason","Prices rarely move much"),("Schemes","Twelve")],
  "Is a weekly NAV enough?","No. NAV is worked out daily",
  [("Yes, for schemes with steady prices","The rule covers each scheme, steady or not."),("Yes, if unitholders are told","Telling them doesn't replace the calculation."),("No. NAV is worked out twice a week","The rule says daily.")],
  "The asset management company works out each scheme's net asset value every day.",
  MF,"Regulation 43","Every asset management company shall compute the Net Asset Value of each scheme, on a daily basis, by dividing the net assets of the scheme, computed in terms of valuation norms specified by the Board, by the number of units outstanding on the date of valuation.",0)
c("MF","MFU/NAV/042",2,"Who keeps the exit load?",[("Investor","Leaves an open-ended scheme early"),("Exit load","₹18,000"),("AMC accounts team","Wants to book it as fee income")],
  "Where does the ₹18,000 go?","Back into the scheme",
  [("To the asset management company as a fee","The load belongs to the scheme, not the manager."),("To the distributor","Nothing in this rule sends the load to a distributor."),("To the custodian for handling the exit","Custody fees are a separate expense.")],
  "An exit load charged to an investor is credited to the scheme, so the investors who stay get the benefit.",
  MF,"Regulation 44(3)","Any exit load charged to the investors shall be credited to the respective scheme.",1)
c("MF","MFU/NAV/043",2,"A steep price for leaving",[("Scheme","Open-ended equity scheme"),("Proposed exit load","4 per cent of NAV in the first year"),("Purpose","Discourage early exits")],
  "Is the proposed load allowed?","No. The maximum is 3 per cent",
  [("Yes. The scheme can choose any load","The regulation sets a ceiling."),("Yes, if it falls to zero after a year","The first-year load would still be over the ceiling."),("No. The maximum is 1 per cent","The ceiling is 3 per cent of NAV.")],
  "An open-ended scheme's exit load can't be more than 3 per cent of its net asset value.",
  MF,"Regulation 44(4)","The exit load of an open-ended mutual fund scheme shall not exceed three per cent of the Net Asset Value of the scheme.",1)
c("MF","MFU/UNT/051",1,"No demat account, no units?",[("Investor","First-time buyer of a mutual fund"),("Has","A bank account and PAN, but no demat account"),("Told by a friend","\"You must open a demat account first\"")],
  "Is the friend right?","No. A statement of account is also an option",
  [("Yes. Units exist only in demat form","The investor can choose either form."),("Yes, for equity schemes","The choice isn't limited by scheme type here."),("No, but the units then can't be redeemed","Units held by statement can be redeemed.")],
  "An investor can choose to receive units in a statement of account or in demat form.",
  MF,"Regulation 33(1)","An applicant under a scheme whose application has been accepted shall have the option to receive units either in the statement of accounts mode or in the dematerialized mode.",2)
c("MF","MFU/UNT/052",2,"Selling units on the exchange",[("Investor","Holds listed fund units by statement of account"),("Wants to","Sell them on the stock exchange"),("Demat account","None")],
  "What does the investor need first?","The units in demat form",
  [("Only a sell order through a broker","An order alone isn't enough while the units are held by statement."),("A letter from the custodian","The scheme's custodian doesn't clear an investor's own sale."),("SEBI's permission","No permission is needed. The form of holding is the issue.")],
  "To trade listed units on an exchange, the unitholder must hold them in dematerialised form.",
  MF,"Regulation 35(2)","A unitholder who desires to trade in units listed on a recognized stock exchange shall hold such units in dematerialised form.",0)
c("MF","MFU/UNT/053",3,"The late redemption cheque",[("Redemption due","₹10 lakh"),("Paid","73 days after the period SEBI allows"),("Assume","Simple interest, 365-day year")],
  "How much interest does the asset management company owe?","₹30,000",
  [("Nothing, because the full amount was paid","Paying late triggers interest even if the amount is right."),("₹20,000","That is 10 per cent a year. The rate is 15 per cent."),("₹1,50,000","That is a full year's interest. The delay was 73 days.")],
  "The rate is 15 per cent a year for the delay. 73 days is one fifth of a year, so 15 ÷ 5 = 3 per cent of ₹10 lakh, which is ₹30,000.",
  MF,"Regulation 46(2)","within the specified period, the asset management company shall be liable to pay interest to the unitholder, as the case may be, at the rate of fifteen per cent per annum for the period of such delay.",1)
c("MF","MFU/INV/061",1,"Shares that may never list",[("Scheme","An equity mutual fund scheme"),("Offer","Shares of a private company"),("Listing plan","None")],
  "Can the scheme buy them?","No. Shares must be listed or about to be",
  [("Yes, up to 10 per cent of the scheme","This rule has no 10 per cent allowance for unlisted shares."),("Yes, if the custodian can hold them","Being able to hold them doesn't make the purchase allowed."),("No, unless the price is at a discount","Price makes no difference.")],
  "A scheme's equity investments are limited to listed or to be listed securities. The listed exceptions are for certain debt, not unlisted shares.",
  MF,"Sixth Schedule, para 1","Mutual fund scheme’s investment in equity shares, equity related instruments and debt instruments shall only be made in listed or to be listed securities",2)
c("MF","MFU/INV/062",3,"A fund of a fund of funds",[("Buyer","Marigold Fund of Funds"),("Target","Units of another fund of funds scheme"),("Size","2 per cent of the buyer's assets")],
  "Is the investment allowed?","No. A fund of funds can't buy another one",
  [("Yes. It is under 5 per cent","The ban doesn't depend on size."),("Yes. Investing in schemes is its whole purpose","It may invest in schemes, but not in other funds of funds."),("No. It can buy only its own fund house's schemes","It may invest in schemes of mutual funds generally.")],
  "A fund of funds invests in mutual fund schemes, but not in another fund of funds.",
  MF,"Sixth Schedule, para 5(a)","a fund of funds scheme shall not invest in any other fund of funds scheme; and",1)
c("MF","MFU/WND/071",2,"Can investors close the scheme?",[("Scheme","Open-ended, poor returns"),("Vote","78 per cent of unitholders pass a winding up resolution"),("Trustees","Would rather keep it open")],
  "Must the scheme be wound up?","Yes. 75 per cent of unitholders is enough",
  [("No. Only the trustees can decide","Trustees can start it too, but unitholders have their own route."),("No. All the unitholders must agree","The regulation asks for 75 per cent."),("Yes. A simple majority is enough","The outcome is right, but this route needs 75 per cent.")],
  "A scheme is wound up if 75 per cent of its unitholders pass a resolution for it, even if the trustees would prefer otherwise.",
  MF,"Regulation 36(2)(b)","if seventy-five per cent of the unit holders of a scheme pass a resolution for its winding up; or",1)
c("MF","MFU/WND/072",3,"One last redemption",[("Scheme","Winding up notice published yesterday"),("Request","A large investor asks to redeem today"),("Instruction","The AMC asks the custodian to sell and pay")],
  "Can the redemption go ahead?","No. Redemptions stop once the notice is published",
  [("Yes. Requests are honoured until the assets are sold","Redemption stops at the notice, not at the final sale."),("Yes, if the investor accepts today's NAV","The price isn't the problem. The scheme has stopped redeeming."),("No, unless the investor is a retail investor","The rule makes no exception for any type of investor.")],
  "From the date the winding up notice is published, the scheme stops issuing and redeeming units. All investors are then paid from the wind-up proceeds.",
  MF,"Regulation 37(c)","cease to issue or redeem units of the scheme; and",0)
c("MF","MFU/CUS/081",1,"Appointed and forgotten",[("Trustees","Appointed the custodian three years ago"),("Since then","Haven't looked at its work"),("Their view","\"That is the asset manager's job\"")],
  "Are the trustees right?","No. They must keep oversight of the custodian",
  [("Yes. Their duty ended at the appointment","Appointing is only the first step."),("Yes, if the custodian is registered with SEBI","Registration doesn't remove the trustees' duty."),("No. They must run the custody accounts themselves","They oversee the custodian. They don't do its job.")],
  "The trustees appoint the custodian and must then maintain oversight of its work for the mutual fund.",
  MF,"Regulation 13(2)","The trustees shall maintain oversight of the activities of the custodian in relation to the mutual fund.",1)

# ======== IPO ========
c("IPO","IPO/BID/001",2,"The family office at the door",[("Bidder","A registered FPI set up as a family office"),("Bid","₹30 crore in an IPO"),("Form ticked","Qualified institutional buyer (QIB)")],
  "Is it a QIB?","No. Family offices are left out",
  [("Yes. Every registered FPI is a QIB","The definition leaves out three types of FPI."),("Yes. The bid is above ₹10 crore","The size of a bid doesn't make a bidder a QIB."),("No. FPIs can never be QIBs","Other FPIs are QIBs.")],
  "FPIs count as QIBs unless they are individuals, corporate bodies or family offices. This one has to bid in another category.",
  IC,"Regulation 2(1)(ss)(ii)","foreign portfolio investor other than individuals, corporate bodies and family offices",0)
c("IPO","IPO/BID/002",1,"Which queue does it join?",[("Client","A foreign venture capital investor (FVCI) registered with SEBI"),("Wants to","Bid in an IPO"),("Bid size","₹25 crore")],
  "Which IPO category fits this client?","Qualified institutional buyer",
  [("Retail individual investor","That is for individuals bidding up to ₹2 lakh."),("Employee","An FVCI isn't an employee of the company."),("Anchor investor, automatically","An anchor is a QIB that applies as one. It isn't automatic.")],
  "Mutual funds, venture capital funds, AIFs and FVCIs registered with SEBI are all qualified institutional buyers.",
  IC,"Regulation 2(1)(ss)(i)","a mutual fund, venture capital fund, alternative investment fund and foreign venture capital investor registered with the Board;",0)
c("IPO","IPO/BID/003",1,"Is this a retail bid?",[("Bidder","An individual"),("Bid","₹3 lakh in an IPO"),("Category ticked","Retail")],
  "Is the category right?","No. Retail stops at ₹2 lakh",
  [("Yes. All individuals are retail","Individuals are retail only up to a value limit."),("Yes. Retail goes up to ₹5 lakh","₹5 lakh isn't the retail limit. It is ₹2 lakh."),("No. Retail stops at ₹1 lakh","The limit is ₹2 lakh.")],
  "A retail individual investor is an individual who bids for ₹2 lakh or less.",
  IC,"Regulation 2(1)(vv)","“retail individual investor” means an individual investor who applies or bids for specified securities for a value of not more than two lakhs rupees;",1)
c("IPO","IPO/BID/004",1,"Second thoughts on day two",[("Bidder","A mutual fund, bidding as a QIB"),("Bid","₹40 crore, placed on day one"),("Day two","Wants to cut the bid to ₹20 crore")],
  "Can it cut the bid?","No. A QIB can't lower its bid",
  [("Yes, until the issue closes","That freedom is for retail investors."),("Yes, once only","There is no one-time allowance."),("No, but it can withdraw completely","QIBs can't withdraw either.")],
  "Once placed, a QIB's bid can't be withdrawn or made smaller at any stage of the issue. The desk should check the size before it goes in.",
  IC,"Schedule XIII, Part A, para 12(i)","The qualified institutional buyers and the non-institutional investors shall not be permitted to withdraw or lower the size of their bids at any stage of the issue.",0)
c("IPO","IPO/BID/005",2,"The small investor changes course",[("Bidder","Retail individual investor"),("Bid","₹1.5 lakh"),("Last day","Wants to withdraw before the issue closes")],
  "Can the bid be withdrawn?","Yes, until the issue closes",
  [("No. Bids are final once placed","That is the rule for QIBs and non-institutional investors."),("No. Only an increase is allowed","Retail investors may withdraw or revise."),("Yes, even after shares are allotted","The right ends when the issue closes.")],
  "Retail individual investors may withdraw or revise their bids until the issue closes. Larger investors don't have that choice.",
  IC,"Schedule XIII, Part A, para 12(h)","The retail individual investors may either withdraw or revise their bids until the closure of the issue.",0)
c("IPO","IPO/BID/006",2,"Who may carry the QIB's bid?",[("Bidder","A pension fund that is a QIB"),("Plan","Hand its bid form to a depository participant"),("Issue","Book-built IPO")],
  "Is that the right channel?","No. A QIB bids only through a stock broker",
  [("Yes. Any bidder can use a depository participant","Others may. QIBs have a narrower rule."),("Yes, if the participant is also the custodian","Being the custodian doesn't change the channel."),("No. It must bid directly with the registrar","The rule names stock brokers.")],
  "QIBs place bids only through stock brokers, who have the right to vet them.",
  IC,"Schedule XIII, Part A, para 12(f)","The qualified institutional buyers shall place their bids only through the stock broker(s) who shall have the right to vet the bids;",0)
c("IPO","IPO/BID/007",1,"Pay a little now?",[("Bidder","An insurance company, bidding as a QIB"),("Bid","₹60 crore"),("Offer to pay","10 per cent now, the rest on allotment")],
  "Is 10 per cent enough?","No. The full amount is due with the bid",
  [("Yes. Institutions pay 10 per cent first","All applicants pay the full amount as margin."),("No. Institutions pay 25 per cent first","The margin is the entire application money."),("Yes, if its custodian guarantees the rest","A guarantee doesn't replace the margin.")],
  "Every applicant must put up the entire application money as margin. The desk needs to fund the whole bid, not part of it.",
  IC,"Schedule XIII, Part A, para 11(a)","The entire application money shall be payable as margin money by all the applicants.",2)
c("IPO","IPO/BID/008",1,"A cheque for the IPO",[("Bidder","A mutual fund, not an anchor investor"),("Payment","Wants to send a cheque"),("Issue","Book-built IPO")],
  "How should the money be handled?","Blocked in its bank account",
  [("By cheque to the lead manager","Bids are accepted only through the blocked-amount facility."),("By transfer to the company in advance","The money stays in the bidder's own account until allotment."),("Paid to the custodian after listing","The amount is blocked when the bid is made, not after listing.")],
  "Bids go in through ASBA, which means Application Supported by Blocked Amount. The bank blocks the money, and it leaves the account only for shares allotted.",
  IC,"Regulation 35","The issuer shall accept bids using only the ASBA facility in the manner specified by the Board.",1)
c("IPO","IPO/ANC/021",1,"Small for an anchor",[("Investor","A QIB that wants to be an anchor"),("Application","₹6 crore"),("Issue","Main board, book-built")],
  "Is the application big enough?","No. An anchor needs at least ₹10 crore",
  [("Yes. The minimum is ₹5 crore","₹5 crore is the smallest allotment, not the smallest application."),("Yes. The minimum is ₹2 crore","₹2 crore is for issues on the SME exchange."),("No. An anchor needs at least ₹100 crore","The figure is ₹10 crore.")],
  "On the main board an anchor investor applies for at least ₹10 crore. On the SME exchange the figure is ₹2 crore.",
  IC,"Schedule XIII, Part A, para 10(a)","An anchor investor shall make an application of a value of at least ten crore rupees in a public issue on the main board made through the book building process",1)
c("IPO","IPO/ANC/022",1,"How long is the anchor tied in?",[("Client","Anchor investor in an IPO"),("Allotted","4 lakh shares"),("Sell order","For all of them on listing day")],
  "What should the custody desk do?","Reject it. The shares are locked in",
  [("Settle it. Lock-in is only for promoters","Anchor shares have their own lock-in."),("Settle half of it","Neither half is free on listing day."),("Settle it if the price is above the issue price","Price has no effect on a lock-in.")],
  "Half of an anchor's shares are locked in for 90 days from allotment and the other half for 30 days. On listing day none can be sold.",
  IC,"Schedule XIII, Part A, para 10(j)","There shall be a lock-in of 90 days on fifty per cent of the shares allotted to the anchor investors from the date of allotment, and a lock-in of 30 days on the remaining fifty per cent of the shares allotted to the anchor investors from the date of allotment.",2)
c("IPO","IPO/ANC/023",2,"Day 45",[("Client","Anchor investor"),("Allotted","2,00,000 shares"),("Today","45 days after allotment"),("Sell order","1,50,000 shares")],
  "How many shares are free to deliver?","1,00,000",
  [("None","The 30-day half is already free."),("1,50,000","Only half the allotment has come out of lock-in."),("2,00,000","The second half stays locked until 90 days have passed.")],
  "After 30 days half the allotment is free, which is 1,00,000 shares. The other 1,00,000 stays locked until day 90, so this order is too big.",
  IC,"Schedule XIII, Part A, para 10(j)","There shall be a lock-in of 90 days on fifty per cent of the shares allotted to the anchor investors from the date of allotment, and a lock-in of 30 days on the remaining fifty per cent",2)
c("IPO","IPO/ANC/024",2,"The price went up",[("Anchor paid","₹200 a share"),("Final issue price","₹210 a share"),("Anchor's view","\"Our price was agreed already\"")],
  "What happens?","The anchor pays ₹10 more a share",
  [("The anchor keeps the ₹200 price","If the final price is higher, the anchor pays the gap."),("The anchor's shares are cancelled","The shares stand. More money is due."),("The lead manager pays the gap","The extra amount falls on the anchor.")],
  "If book building gives a price above what the anchor was allocated at, the anchor pays the additional amount.",
  IC,"Schedule XIII, Part A, para 10(h)","If the price fixed as a result of book building is higher than the price at which the allocation is made to the anchor investors, the anchor investors shall pay the additional amount.",1)
c("IPO","IPO/ANC/025",3,"The price came down",[("Anchor paid","₹200 a share"),("Final issue price","₹190 a share"),("Anchor asks for","₹10 a share back")],
  "Does the anchor get a refund?","No. It keeps the shares at ₹200",
  [("Yes. Everyone pays the final price","Other bidders do. The anchor stays at its allocation price."),("Yes, half of the difference","No part of the difference is returned."),("No, but it gets extra shares instead","Nothing in the rule gives extra shares.")],
  "The rule works one way. If the final price is higher the anchor pays more, but if it is lower there is no refund.",
  IC,"Schedule XIII, Part A, para 10(h)","if the price fixed as a result of book building is lower than the price at which the allocation is made to the anchor investors, the excess amount shall not be refunded to the anchor investors",1)
c("IPO","IPO/ANC/026",2,"Two bids, one mutual fund",[("Mutual fund","Applied as an anchor investor"),("Next day","Also bids in the ordinary QIB portion"),("Registrar's query","\"Is this a duplicate?\"")],
  "Are these multiple applications?","No. The two aren't treated as multiple",
  [("Yes. The second must be rejected","The rule expressly allows both."),("Yes. Both must be rejected","Neither fails on this ground."),("No, if the second bid is smaller","The size of the second bid makes no difference.")],
  "A QIB may apply as an anchor and also bid in the non-anchor category. The two aren't counted as multiple applications.",
  IC,"Schedule XIII, Part A, para 10(l)","Applications made by a qualified institutional buyer under the anchor investor category and under the non anchor Investor category shall not be considered as multiple applications.",1)
c("IPO","IPO/ANC/027",3,"The insurers' slice",[("Anchor portion","₹300 crore"),("Reserved","For life insurers and pension funds"),("Question from the desk","How big is their reserve?")],
  "How much is reserved for them?","About ₹20 crore",
  [("About ₹100 crore","That is the 33.33 per cent kept for domestic mutual funds."),("About ₹120 crore","That is the full 40 per cent reserve, for both groups together."),("Nothing. Only mutual funds have a reserve","That was the old rule. Insurers and pension funds now have their own share.")],
  "40 per cent of the anchor portion is reserved: 33.33 per cent for domestic mutual funds and 6.67 per cent for life insurers and pension funds. 6.67 per cent of ₹300 crore is about ₹20 crore.",
  IC,"Schedule XIII, Part A, para 10(d)","(i) 33.33 per cent for domestic mutual funds; and (ii) 6.67 per cent for life insurance companies and pension funds:",1)
c("IPO","IPO/ANC/028",2,"When do anchors bid?",[("Issue opens","Wednesday"),("Client","Approved to apply as an anchor investor"),("Desk plan","Fund the bid on Wednesday morning")],
  "Is the plan on time?","No. Anchor bidding opens a day earlier",
  [("Yes. Anchors bid with everyone else","Anchors go first."),("Yes, but only before noon","The anchor date is the day before, not the same morning."),("No. Anchor bidding opens a week earlier","It opens one day before the issue.")],
  "Anchor bidding opens one day before the issue opens, and allocation is completed that same day. The money must be ready on Tuesday.",
  IC,"Schedule XIII, Part A, para 10(e)","The bidding for anchor investors shall open one day before the issue opening date.",0)
c("IPO","IPO/ANC/029",3,"How big can the anchor book be?",[("QIB portion of the IPO","₹500 crore"),("Company wants","₹350 crore from anchors"),("Issue","Main board, book-built")],
  "Can anchors take ₹350 crore?","No. The most is ₹300 crore",
  [("Yes. Anchors can take the whole QIB portion","The anchor share of the QIB portion is capped."),("No. The most is ₹250 crore","That would be half. The cap is 60 per cent."),("Yes, if there are at least five anchors","The number of anchors is a separate test.")],
  "Anchors can be given up to 60 per cent of the portion for QIBs. 60 per cent of ₹500 crore is ₹300 crore.",
  IC,"Schedule XIII, Part A, para 10(b)","Up to sixty per cent. of the portion available for allocation to qualified institutional buyers shall be available for allocation/allotment (“anchor investor portion”) to the anchor investor(s).",0)
c("IPO","IPO/LCK/041",1,"An early investor wants out",[("Client","A company that bought shares years before the IPO"),("Status","Not a promoter, not a fund or an employee"),("Sell order","One month after allotment in the IPO")],
  "Can the shares be delivered?","No. They are locked in for six months",
  [("Yes. Lock-in covers promoters only","Pre-IPO shares of other holders are locked in too."),("Yes. It held them for years before the IPO","This holder's lock-in runs from the IPO allotment."),("No. They are locked in for three years","For these holders the period is six months.")],
  "Shares held before the IPO by people other than promoters are locked in for six months from allotment. Some holders, such as certain funds and employees, have their own rules.",
  IC,"Regulation 17(1)","The entire pre-issue capital held by persons other than the promoters shall be locked-in for a period of six months from the date of allotment in the initial public offer:",2)
c("IPO","IPO/LCK/042",3,"The FVCI that came in early",[("Client","Foreign venture capital investor (FVCI)"),("Bought","Equity shares, fully paid, ten months before the IPO allotment"),("Sell order","Two weeks after allotment"),("Desk note","\"Six months from allotment, reject\"")],
  "Is the desk note right?","No. Its six months ran from the purchase date",
  [("Yes. All pre-IPO shares wait six months from allotment","FVCIs and Category I or II AIFs are an exception to that rule."),("No. FVCIs have no lock-in at all","They do. It is counted from the purchase."),("Yes. FVCIs wait one year from allotment","The period is six months, and it starts at purchase.")],
  "For an FVCI, or a Category I or II AIF, the lock-in is six months from the date it bought the shares. Ten months have passed, so this lock-in is over.",
  IC,"Regulation 17(1)(c), proviso","Provided that such equity shares shall be locked in for a period of at least six months from the date of purchase by the venture capital fund or alternative investment fund of Category I or Category II or foreign venture capital investor.",1)
c("IPO","IPO/LCK/043",2,"Where does the lock-in show up?",[("Shares","Held in demat form, locked in after an IPO"),("Custodian","Wants to be sure the lock shows in the system"),("Company","Asks what it has to do")],
  "What must the company ensure?","The depository records the lock-in",
  [("The custodian keeps a paper note","The lock-in must be recorded by the depository."),("The shares go back to paper form","Demat shares stay in demat form, with the lock recorded."),("The broker blocks all sell orders","The regulation points to the depository's record.")],
  "For demat shares, the company must make sure the depository records the lock-in. Paper certificates carry the words non-transferable instead.",
  IC,"Regulation 20","in case such specified securities are dematerialised, the issuer shall ensure that the lock-in is recorded by the depository.",0)
c("IPO","IPO/LCK/044",3,"The bank takes the pledged shares",[("Lender","A bank holding a promoter's locked-in shares as security"),("Event","The company defaults and the bank invokes the pledge"),("Lock-in left","Four months"),("Bank's plan","Sell the shares this week")],
  "Can the bank sell this week?","No. The lock-in carries on after the pledge is invoked",
  [("Yes. The lock-in binds only the promoter","The person who receives the shares is bound too."),("Yes. Invoking a pledge ends a lock-in","The proviso says the lock-in continues."),("No. Locked-in shares can't be pledged at all","They can be pledged to certain lenders, on conditions.")],
  "The lender steps into the lock-in. It can't transfer the shares until the lock-in period has run out.",
  IC,"Regulation 21, proviso","Provided that such lock-in shall continue pursuant to the invocation of the pledge and such transferee shall not be eligible to transfer the specified securities till the lock-in period stipulated in these regulations has expired.",2)
c("IPO","IPO/ALT/051",1,"When will the shares list?",[("Issue closes","Monday"),("Client asks","\"When can I sell on the exchange?\""),("Holidays","None this week")],
  "By when should the shares list?","Thursday, three working days later",
  [("Tuesday, one working day later","T+1 is ordinary trade settlement, not IPO listing."),("The Tuesday after next","Six working days was the old timeline."),("A month later","IPO shares list within days, not weeks.")],
  "Listing happens within three working days of the issue closing, known as T+3. Monday plus three working days is Thursday.",
  IM,"Chapter 11, para 1","it was decided to reduce the time taken for listing of specified securities after the closure of public issue to 3 working days (T+3 days) as against the present requirement of 6 working days (T+6 days); ‘T’ being issue closing date.",0)
c("IPO","IPO/ALT/052",2,"Not enough takers",[("Offer","₹200 crore of new shares, no offer for sale"),("Bids received","₹170 crore"),("Company","Wants to go ahead with ₹170 crore")],
  "Can it go ahead?","No. It needs at least ₹180 crore",
  [("Yes. Any amount above half is enough","The minimum is 90 per cent of the offer."),("Yes, if the lead manager agrees","The lead manager can't waive the minimum."),("No. It needs the full ₹200 crore","90 per cent is enough.")],
  "The minimum subscription is 90 per cent of the offer. 90 per cent of ₹200 crore is ₹180 crore, so the application money goes back.",
  IC,"Regulation 45(1)","The minimum subscription to be received in the issue shall be at least ninety per cent. of the offer through the offer document, except in case of an offer for sale of specified securities:",1)
c("IPO","IPO/ALT/054",2,"First come, first served?",[("QIB portion","Bid four times over, after the anchors"),("Client","A QIB that bid in the first hour"),("Client expects","Its full amount, for being early")],
  "How are the QIB shares shared out?","In proportion to the bids",
  [("To the earliest bidders first","The time of the bid gives no priority."),("Equally among all QIBs","The split follows bid size, not a head count."),("As the lead manager chooses","That discretion exists for anchors, not the rest of the QIB portion.")],
  "Outside the anchor portion, QIBs are allotted shares in proportion. At four times demand, each gets roughly a quarter of its bid.",
  IC,"Schedule XIII, Part A, para 15(b)","The allotment/allocation to qualified institutional buyers, other than the anchor investors, shall be made on a proportionate basis as illustrated in this Schedule.",0)
c("IPO","IPO/ALT/055",2,"Money still blocked",[("Client","Got no shares in the IPO"),("Application money","Still blocked after the time SEBI allows"),("Company","Says sorry for the delay")],
  "Is an apology enough?","No. Interest is due at 15 per cent a year",
  [("Yes. No shares means no loss","Late release of money carries interest."),("No. Interest is due at 6 per cent a year","The rate is 15 per cent."),("Yes, if the money is released within a month","Interest runs once the allowed period has passed.")],
  "If money isn't refunded or unblocked in time, the issuer undertakes to pay investors interest at 15 per cent a year.",
  IC,"Regulation 50(3)","Where the specified securities are not allotted and/or application monies are not refunded or unblocked within the period stipulated in sub-regulation (1) above, the issuer shall undertake to pay interest at the rate of fifteen per cent. per annum to the investors",1)
c("IPO","IPO/ALT/056",1,"A one-day IPO",[("Company","Wants its IPO open for one day only"),("Reason","Demand looks strong"),("Issue","Main board")],
  "Is one day allowed?","No. It must stay open at least three working days",
  [("Yes, if it is fully subscribed that day","Demand doesn't shorten the minimum period."),("Yes, if anchors have already bid","The anchor day doesn't replace the public period."),("No. It must stay open at least ten working days","Ten is the maximum, not the minimum.")],
  "An IPO stays open for at least three working days and not more than ten.",
  IC,"Regulation 46(1)","an initial public offer shall be kept open for at least three working days and not more than ten working days.",0)
c("IPO","IPO/ALT/058",3,"The mutual funds' extra chance",[("QIB portion","₹400 crore, after the anchors"),("Set aside for mutual funds","5 per cent, ₹20 crore"),("Client","A mutual fund bidding ₹60 crore")],
  "Is the client limited to a share of the ₹20 crore?","No. Mutual funds share in the rest of the QIB portion too",
  [("Yes. The 5 per cent is their maximum","It is a floor for them, not a ceiling."),("Yes, unless other QIBs don't bid","Mutual funds compete for the balance in any case."),("No. Mutual funds are served before all other QIBs","Only the 5 per cent is kept for them. The rest is shared.")],
  "Mutual funds have 5 per cent of the QIB portion kept for them and are also eligible for the balance with everyone else.",
  IC,"Regulation 32(1), second proviso","Provided further that in addition to five per cent. allocation available in terms of clause (c), mutual funds shall be eligible for allocation under the balance available for qualified institutional buyers.",1)
c("IPO","IPO/GSO/061",3,"Buying to steady the price",[("IPO","Has a green shoe option"),("Stabilising agent","Buys shares when the price dips"),("Day 40 after trading began","The agent wants to keep buying")],
  "Can stabilisation carry on?","No. It ends within 30 days",
  [("Yes, for as long as the price is weak","The period is fixed, whatever the price."),("Yes, for up to 90 days","90 days belongs to an anchor lock-in, not to this."),("No. It ends when trading begins","It starts then. It doesn't end then.")],
  "A green shoe option lets an agent steady the price after listing, for no more than 30 days from the date trading permission is given.",
  IC,"Regulation 57(3)","The stabilisation process shall be available for a period not exceeding thirty days from the date on which trading permission is given by the stock exchanges in respect of the specified securities allotted in the public issue.",2)

# ======== AIF ========
c("AIF","AIF/INV/001",1,"The smallest cheque",[("Fund","Category II AIF"),("Investor","An individual, not an accredited investor"),("Offer to invest","₹60 lakh")],
  "Can the fund accept it?","No. The minimum is ₹1 crore",
  [("Yes. The minimum is ₹50 lakh","₹50 lakh isn't the AIF minimum. It is ₹1 crore."),("Yes. The minimum is ₹25 lakh","₹25 lakh is for the fund's or manager's own employees and directors."),("No. Individuals can't invest in an AIF","They can, with the minimum amount.")],
  "An AIF can't accept less than ₹1 crore from an investor. There are exceptions for employees, directors and accredited investors.",
  AI,"Regulation 10(c)","the Alternative Investment Fund shall not accept from an investor, an investment of value less than one crore rupees:",2)
c("AIF","AIF/INV/002",2,"The manager's analyst joins in",[("Fund","Category II AIF"),("Investor","An employee of the fund's manager"),("Offer to invest","₹30 lakh")],
  "Is ₹30 lakh enough?","Yes. Employees of the manager need ₹25 lakh",
  [("No. Everyone needs ₹1 crore","Employees and directors have a lower minimum."),("No. Employees can't invest in the fund","The regulation expressly provides for them."),("Yes. Employees have no minimum","They do. It is ₹25 lakh.")],
  "Employees and directors of the AIF or its manager can invest from ₹25 lakh instead of ₹1 crore.",
  AI,"Regulation 10(c), first proviso","Provided that in case of investors who are employees or directors of the Alternative Investment Fund or employees or directors of the Manager, the minimum value of investment shall be twenty five lakh rupees",1)
c("AIF","AIF/INV/003",3,"The accredited exception",[("Fund","Category III AIF"),("Investor","An accredited investor"),("Offer to invest","₹40 lakh"),("Desk note","\"Below ₹1 crore, reject\"")],
  "Is the desk note right?","No. The minimum doesn't apply to accredited investors",
  [("Yes. ₹1 crore applies to everyone","A proviso lifts it for accredited investors."),("Yes. Accredited investors need ₹2 crore","There is no higher figure for them here."),("No. Category III funds have no minimum for anyone","The minimum covers all categories. The investor's status is what matters.")],
  "The ₹1 crore minimum doesn't apply to an accredited investor. The desk should ask for proof of that status, not reject on size.",
  AI,"Regulation 10(c), second proviso","Provided further that this clause shall not apply to an accredited investor",1)
c("AIF","AIF/INV/004",1,"A very small scheme",[("Fund","Category I AIF, not a social impact fund"),("New scheme corpus","₹12 crore"),("Investors","Eight, each above the minimum")],
  "Is the scheme big enough?","No. It needs at least ₹20 crore",
  [("Yes. The minimum is ₹5 crore","₹5 crore is for social impact funds."),("Yes. ₹1 crore an investor is all that matters","The scheme has its own minimum size."),("No. It needs at least ₹100 crore","The figure is ₹20 crore.")],
  "Each scheme of an AIF needs a corpus of at least ₹20 crore. For a social impact fund it is ₹5 crore.",
  AI,"Regulation 10(b)","each scheme of the Alternative Investment Fund shall have corpus of at least twenty crore rupees",1)
c("AIF","AIF/INV/005",3,"Counting to a thousand",[("Scheme","Category II AIF"),("Investors","1,060 in total"),("Of these","80 are accredited investors")],
  "Is the scheme over the limit?","No. It counts as 980",
  [("Yes. 1,060 is more than 1,000","Accredited investors are left out of the count."),("Yes. The limit is 200 investors","The limit for an AIF scheme is 1,000."),("No. AIF schemes have no investor limit","There is a limit of 1,000.")],
  "A scheme can have up to 1,000 investors, not counting accredited ones. 1,060 less 80 is 980.",
  AI,"Regulation 10(f), first proviso","Provided that accredited investors shall be excluded while computing the number of investor in a scheme of an Alternative Investment Fund:",2)
c("AIF","AIF/INV/006",1,"A paper certificate, please",[("Investor","Joining an AIF"),("Asks for","Printed unit certificates"),("Reason","No demat account")],
  "How are the units issued?","In demat form",
  [("On paper, if the investor asks","The investor doesn't choose the form here."),("As an email from the manager","An email isn't a unit in demat form."),("However the custodian prefers","The regulation sets the form.")],
  "AIF units are issued in dematerialised form, under conditions SEBI specifies.",
  AI,"Regulation 10(aa)","The Alternative Investment Fund shall issue units in dematerialised form subject to the conditions specified by the Board from time to time.",1)
c("AIF","AIF/INV/007",1,"Money from abroad",[("Fund","Category II AIF"),("Investor","A foreign pension fund"),("Colleague says","\"AIFs are for Indian money only\"")],
  "Is the colleague right?","No. Foreign investors can buy units",
  [("Yes. Only residents can invest","The regulation names foreign investors and non-resident Indians."),("Yes, except for non-resident Indians","Other foreign investors are allowed as well."),("No, but only in Category III funds","The rule covers all categories.")],
  "An AIF may raise money from Indian, foreign or non-resident Indian investors by issuing units. Exchange control rules apply to the foreign money.",
  AI,"Regulation 10(a)","the Alternative Investment Fund may raise funds from any investor whether Indian, foreign or non-resident Indians by way of issue of units",1)
c("AIF","AIF/TEN/011",1,"Can this fund stay open?",[("Fund","Category II AIF"),("Plan","Open-ended, investors come and go"),("Term","No end date")],
  "Does the plan work?","No. Category II funds are close-ended",
  [("Yes. Any AIF can be open-ended","That choice exists only for Category III."),("Yes, with a minimum of ₹1 crore each","The minimum investment doesn't change the structure."),("No. Only Category I funds can be open-ended","Category I funds are close-ended too.")],
  "Category I and II funds are close-ended, with a set term. Category III schemes may be open-ended or close-ended.",
  AI,"Regulation 13(1)","Category I Alternative Investment Fund and Category II Alternative Investment Fund shall be close ended and the tenure of fund or scheme shall be determined at the time of application",1)
c("AIF","AIF/TEN/012",1,"A two-year fund",[("Fund","Category I AIF"),("Proposed term","Two years"),("Investors","All agree")],
  "Is two years long enough?","No. The minimum is three years",
  [("Yes, because all the investors agree","Their agreement doesn't change the minimum."),("Yes. There is no minimum term","There is one for Category I and II."),("No. The minimum is five years","The figure is three years.")],
  "Category I and II funds and their schemes run for at least three years.",
  AI,"Regulation 13(2)","Category I and II Alternative Investment Fund or schemes launched by such funds shall have a minimum tenure of three years.",1)
c("AIF","AIF/TEN/013",2,"A little more time",[("Scheme","Close-ended Category II, term ending"),("Wants","A two-year extension"),("Votes in favour","60 per cent of holders by value")],
  "Is the vote enough?","No. It needs two-thirds by value",
  [("Yes. A simple majority is enough","An extension needs two-thirds."),("Yes. An extension needs no vote","The approval of unitholders is required."),("No. It needs every investor","Two-thirds by value is enough.")],
  "A close-ended AIF can be extended by up to two years if two-thirds of unitholders, by value, approve. 60 per cent falls short.",
  AI,"Regulation 13(5)","Extension of the tenure of the close ended Alternative Investment Fund may be permitted up to two years subject to approval of two-thirds of the unit holders by value of their investment in the Alternative Investment Fund",2)
c("AIF","AIF/TEN/014",2,"Listing the units early",[("Scheme","Close-ended AIF"),("Stage","First close done, still raising money"),("Request","List the units on an exchange now")],
  "Can the units be listed now?","No. Listing waits for the final close",
  [("Yes. The first close is enough","The regulation says final close."),("Yes, with a lot size of ₹1 crore","The lot size is right, but the timing isn't."),("No. AIF units can never be listed","Close-ended units may be listed, after the final close.")],
  "Units of a close-ended AIF may be listed only after the final close, with a minimum trading lot of ₹1 crore.",
  AI,"Regulation 14(2)","Listing of Alternative Investment Fund units shall be permitted only after final close of the fund or scheme.",1)
c("AIF","AIF/LIM/021",2,"Too much in one company",[("Fund","Category II AIF, not a large value or accredited-only fund"),("Investable funds","₹400 crore"),("Plan","Put ₹120 crore in one company")],
  "Is the investment within the limit?","No. The most is ₹100 crore",
  [("Yes. The limit is 50 per cent","50 per cent is for large value funds for accredited investors."),("No. The most is ₹40 crore","10 per cent is the general Category III limit."),("Yes. A Category II fund has no limit","It does: 25 per cent in one investee company.")],
  "Category I and II funds can invest up to 25 per cent of investable funds in one company. 25 per cent of ₹400 crore is ₹100 crore.",
  AI,"Regulation 15(1)(c)","Category I and II of Alternative Investment Funds shall invest not more than twenty five per cent of the investable funds in an Investee Company directly or through investment in the units of other Alternative Investment Funds",0)
c("AIF","AIF/LIM/022",3,"The same bet, a different category",[("Fund","Category III AIF, not a large value fund"),("Investable funds","₹400 crore"),("Plan","Put ₹60 crore in one unlisted company")],
  "Is the investment within the limit?","No. The most is ₹40 crore",
  [("Yes. The most is ₹100 crore","25 per cent is the limit for Category I and II."),("Yes. The most is ₹80 crore","20 per cent is for Category III large value funds."),("No. Category III can't buy unlisted shares","It may invest in listed or unlisted companies.")],
  "A Category III fund can put up to 10 per cent of investable funds in one company. 10 per cent of ₹400 crore is ₹40 crore.",
  AI,"Regulation 15(1)(d)","Category III Alternative Investment Funds shall invest not more than ten per cent of the investable funds in an Investee Company, directly or through investment in units of other Alternative Investment Funds",0)
c("AIF","AIF/LIM/023",1,"Share certificates in a drawer",[("Fund","Category II AIF"),("Buying","Shares that can be held in demat form"),("Manager's plan","Keep paper certificates in the office")],
  "Is the plan acceptable?","No. They must be held in demat form",
  [("Yes, if the office has a safe","A safe doesn't replace demat holding."),("Yes, for unlisted companies","The general rule doesn't exempt unlisted shares that can be demat."),("No. They must be held in the manager's name","The fund's holdings aren't the manager's.")],
  "AIFs hold their investments in demat form. Exceptions include instruments that can't be dematerialised.",
  AI,"Regulation 15(1)(i)","Alternative Investment Funds shall hold their investments in dematerialised form, subject to such conditions as may be specified by the Board from time to time:",1)
c("AIF","AIF/LIM/024",2,"Cash between deals",[("Fund","Category II AIF"),("Cash","₹35 crore, waiting for the next deal"),("Manager","Wants to earn something on it")],
  "Where can the cash go for now?","Liquid mutual funds or bank deposits",
  [("Listed shares, for a quick gain","The rule points to liquid assets of higher quality."),("A loan to the manager","The fund's idle money isn't for the manager."),("Nowhere. It must sit in a current account","The regulation allows several liquid options.")],
  "Money waiting to be invested may be placed in liquid mutual funds, bank deposits and other high quality liquid assets.",
  AI,"Regulation 15(1)(f)","Un-invested portion of the investable funds and divestment proceeds pending distribution to investors may be invested in liquid mutual funds or bank deposits or other liquid assets of higher quality",1)
c("AIF","AIF/LIM/025",1,"Borrowing to do the deal",[("Fund","Category II AIF"),("Deal","₹50 crore stake in a company"),("Plan","Borrow half from a bank")],
  "Can the fund borrow for this?","No. It can't borrow to invest",
  [("Yes, up to half of the deal","No share of a deal can be funded by borrowing."),("Yes, if the investors agree","Investor consent opens leverage only for Category III."),("No, unless the loan is for under a year","The time limit is 30 days, and only for temporary needs.")],
  "Category I and II funds can't borrow to make investments. They may borrow small amounts for a short time to cover temporary needs.",
  AI,"Regulation 17(c)","Category II Alternative Investment Funds shall not borrow funds directly or indirectly or engage in any leverage for the purpose of making investments or otherwise, except for borrowing funds to meet temporary funding requirements",2)
c("AIF","AIF/LIM/026",3,"Buying from the family",[("Fund","Category II AIF scheme"),("Seller","An associate of the fund's manager"),("Investor approval","70 per cent by value"),("Price","Fair, says an independent valuer")],
  "Can the scheme buy?","No. It needs 75 per cent approval",
  [("Yes. The price is independently checked","A fair price doesn't replace the vote."),("Yes. A two-thirds vote is enough","Two-thirds is the test for extending the term."),("No. Deals with associates are banned","They are allowed with approval and SEBI's conditions.")],
  "A scheme can't buy from or sell to associates without approval from 75 per cent of its investors by value. 70 per cent isn't enough.",
  AI,"Regulation 15(1)(ea)","Except with the approval of seventy five percent of the investors by value of their investment in the scheme of Alternative Investment Fund and subject to the conditions specified by the Board, a scheme of an Alternative Investment Fund shall not buy or sell investments, from or to - (a) associates; or",2)
c("AIF","AIF/CAT/031",1,"Name the category",[("Fund","Trades listed shares and derivatives"),("Style","Complex strategies, uses leverage"),("Investors","Can leave every quarter")],
  "Which AIF category is this?","Category III",
  [("Category I","That is for areas such as start-ups, small companies and infrastructure."),("Category II","That is for funds such as private equity and debt funds, without this leverage."),("None. AIFs can't use leverage","Category III funds may.")],
  "Category III is for funds with diverse or complex trading strategies, which may use leverage. Hedge funds sit here.",
  AI,"Regulation 3(4)(c)","“Category III Alternative Investment Fund” which employs diverse or complex trading strategies and may employ leverage including through investment in listed or unlisted derivatives.",1)
c("AIF","AIF/CAT/032",1,"Open for business, papers to follow",[("Manager","Has investors ready for a new AIF"),("Registration","Applied for, not yet granted"),("Request","Open custody accounts and start investing")],
  "Can the fund start now?","No. It needs SEBI registration first",
  [("Yes. An application is enough to start","The certificate must be granted first."),("Yes, if a custodian is appointed","A custodian doesn't replace registration."),("No. It needs RBI registration first","AIFs register with SEBI.")],
  "Nobody can act as an AIF without a certificate of registration from SEBI. The desk should ask for it before opening accounts.",
  AI,"Regulation 3(1)","no entity or person shall act as an Alternative Investment Fund unless it has obtained a certificate of registration from the Board:",1)
c("AIF","AIF/CUS/041",2,"One account for all the schemes",[("AIF","Runs three schemes"),("Manager","Asks for one bank and one securities account"),("Reason","\"It is one fund\"")],
  "Should the custodian agree?","No. Each scheme's accounts are kept apart",
  [("Yes. One fund can have one set of accounts","The separation is between schemes, not just funds."),("Yes, if the investors are the same","Common investors don't remove the rule."),("No, but only the bank accounts must be separate","Securities accounts must be separate as well.")],
  "Each AIF scheme's assets and liabilities are kept apart from the others, including its bank and securities accounts.",
  AI,"Regulation 20(16)","shall ensure that the assets and liabilities of each scheme of an Alternative Investment Fund are segregated and ring-fenced from other schemes of the Alternative Investment Fund; and bank accounts and securities accounts of each scheme are segregated and ring-fenced.",1)
c("AIF","AIF/CUS/042",3,"The manager's own custodian",[("Proposed custodian","An associate of the fund's manager"),("Sponsor and manager net worth","₹8,000 crore at most"),("Directors","None in common, mostly independent")],
  "Can it act for this fund?","No. The net worth falls short of ₹20,000 crore",
  [("Yes. Independent directors are enough","That is one of five conditions. All must be met."),("No. An associate can never be the custodian","It can, if every condition is met."),("Yes, if the two sign an independence undertaking","The undertaking is another condition, not a substitute.")],
  "An associate can be the custodian only if all five conditions are met. One is that the sponsor or manager has a net worth of at least ₹20,000 crore at all times.",
  AI,"Regulation 20(11A)(a)","the Sponsor or Manager has a net worth of at least twenty thousand crore rupees at all points of time;",1)
c("AIF","AIF/CUS/043",2,"Delivery of a truckload of metal",[("Fund","Category III AIF"),("Trade","Commodity derivative, settled by physical delivery"),("Received","Metal in a warehouse")],
  "Who keeps custody of the goods?","The fund's custodian",
  [("The commodity exchange","The regulation gives this job to the custodian."),("The fund manager","Safekeeping sits with the custodian, not the manager."),("Nobody. Goods aren't securities","The rule covers goods as well as securities.")],
  "A Category III fund's custodian keeps its securities and also goods received when a commodity derivative settles physically.",
  AI,"Regulation 20(11), first proviso","shall keep the custody of the securities and goods received in delivery against the physical settlement of commodity derivative:",1)
c("AIF","AIF/VAL/051",2,"The value from two years ago",[("Fund","Category II AIF"),("Last valuation","Two years ago"),("Investor vote on valuation","None held")],
  "How often should it be valued?","At least once every six months",
  [("Every day, like a mutual fund","Daily NAV is a mutual fund rule."),("Every three years","That is far longer than the regulation allows."),("Only when it sells","Valuation is periodic, not just at exit.")],
  "Category I and II funds are valued by an independent valuer at least every six months. Investors holding 75 per cent by value can agree to make it yearly.",
  AI,"Regulation 23(2)","Category I and Category II Alternative Investment Funds shall undertake valuation of their investments, atleast once in every six months, by an independent valuer appointed by the Alternative Investment Fund:",1)
c("AIF","AIF/END/061",2,"The fund's time is up",[("Scheme","Term ended on 31 March 2026, no extension"),("Still holds","Shares in three companies"),("Manager asks","\"How long to sell?\"")],
  "How long is the liquidation period?","One year from the end of the term",
  [("Thirty days from the end of the term","The regulations allow one year."),("Three years from the end of the term","Three years is the minimum life of a Category I or II fund."),("As long as the manager needs","The period is fixed in the definition.")],
  "The liquidation period is one year after the term, or the extended term, expires. The assets are to be sold and the proceeds paid out within it.",
  AI,"Regulation 2(1)(pb)","“liquidation period” means a period of one year following the expiry of tenure or extended tenure of the scheme",0)
c("AIF","AIF/END/062",3,"Shares nobody will buy",[("Scheme","In its liquidation period"),("Left over","Unlisted shares with no buyer"),("Plan","Hand the shares to the investors instead of cash"),("Investor approval","80 per cent by value")],
  "Can the shares be handed over?","Yes. Approval of 75 per cent by value is met",
  [("No. Investors must always get cash","Unsold investments may be distributed as they are, with approval."),("No. Every investor must agree","75 per cent by value is enough."),("Yes. The manager can decide alone","The outcome is right, but it needs the investors' approval.")],
  "Investments that can't be sold may be distributed in specie, meaning as they are, if at least 75 per cent of investors by value approve. SEBI's conditions apply.",
  AI,"Regulation 29(9)","after obtaining approval of at least seventy five percent of the investors by value of their investment in the scheme of the Alternative Investment Fund, in the manner and subject to conditions specified by the Board from time to time:",3)
c("AIF","AIF/COI/071",3,"One vehicle, two companies",[("Scheme","A co-investment scheme of a Category II AIF"),("Already holds","Shares in Company A"),("Plan","Add Company B to the same scheme")],
  "Can the scheme add Company B?","No. Each co-investment scheme invests in one company",
  [("Yes, up to 25 per cent in each","The 25 per cent limit doesn't govern these schemes."),("Yes, if the investors are accredited","They must be accredited, but the one-company rule still applies."),("No. Co-investment is banned for AIFs","It is allowed through a separate scheme for each company.")],
  "A co-investment scheme holds a single investee company. A second company needs a second scheme.",
  AI,"Regulation 17A(5)","Each co-investment scheme shall invest in only one investee company.",2)
