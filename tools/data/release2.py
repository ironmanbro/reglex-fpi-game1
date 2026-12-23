"""Release 2, December 2026: FDI (chapter FDI), FVCI (chapter FVC) and "Which route?" (chapter RTE) cases from the custody desk.
Every q1 is verbatim from the source named beside it, with amendment-footnote markers removed;
tools/check_quotes.py release2 DIR compares them. Merge with tools/add_cases.py.
RBI released draft Foreign Exchange Management (Foreign Investment) Rules on 21 July 2026 to replace the 2019 Rules. They were not
final on 23 December 2026: when they are, recheck every FDI and RTE case, and the RBI-sourced FVC ones."""
MD="RBI Master Direction on Foreign Investment in India (updated to 15 June 2026), "
RP="FEMA 395/2019-RB, Payment and Reporting Regulations (amended to 13 June 2026), "
RC="RBI circular 11 Nov 2024, A.P. (DIR Series) Circular No. 19, "
FV="SEBI (Foreign Venture Capital Investor) Regulations, 2000, "
SHORT={MD:"RBI Foreign Investment MD, ",RP:"RBI FEMA 395, ",RC:"RBI Circular No. 19, 11 Nov 2024, ",FV:"FVCI Regs 2000, "}
SLOT="BDACADCBCBADBCDA"   # where the right answer goes, so the bank stays balanced
CASES=[]
def c(ch,ref,d,title,facts,q,right,wrong,why,src,clause,quote,key=None):
    """right = the correct option; wrong = three (option, why it is wrong) pairs"""
    ans="ABCD".index(SLOT[len(CASES)%len(SLOT)])
    opts=[o for o,_ in wrong]; no=[n for _,n in wrong]; opts.insert(ans,right); no.insert(ans,None)
    x=dict(d=d,ref=ref,title=title,facts=[list(f) for f in facts],q=q,opts=opts,ans=ans,why=why,no=no,cite=SHORT[src]+clause.replace("Regulation","Reg"),
           ch=ch,status="live",q1s=src+clause,q1=quote,q2s="",q2="",as_of="Dec 2026")
    if key is not None:x["key"]=key
    CASES.append(x)

# ======== FDI ========
FDIDEF="‘Foreign Direct Investment’ (FDI) is the investment through equity instruments by a person resident outside India (a) in an unlisted Indian company; or (b) in 10 percent or more of the post issue paid-up equity capital on a fully diluted basis of a listed Indian company."
c("FDI","FDI/DEF/001",1,"Only three per cent",[("Buyer","A company in Singapore"),("Target","An unlisted Indian company"),("Stake","3 per cent of its equity shares")],
  "What kind of investment is this?","FDI, whatever the size",
  [("Portfolio investment, as it is under 10 per cent","The 10 per cent test applies only to listed companies."),("Neither, because the stake is too small","There is no minimum size for an unlisted company."),("FDI only if it reaches 26 per cent","No such line exists in the definition.")],
  "Any equity investment by a foreign investor in an unlisted Indian company is FDI. The 10 per cent line matters only for listed companies.",MD,"para 2.8",FDIDEF,1)
c("FDI","FDI/DEF/002",1,"Twelve per cent of a listed company",[("Buyer","A foreign manufacturer"),("Target","A listed Indian company"),("Stake","12 per cent, fully diluted")],
  "How is it classified?","Foreign direct investment",
  [("Foreign portfolio investment","Portfolio investment in a listed company stays under 10 per cent."),("Portfolio up to 10 per cent, FDI above it","The holding isn't split. All of it is FDI."),("Domestic investment, as the company is Indian","The investor is foreign, so it is foreign investment.")],
  "At 10 per cent or more of a listed company, a foreign holding is FDI.",MD,"para 2.8",FDIDEF,2)
c("FDI","FDI/DEF/003",2,"The stake that shrank",[("Investor","Foreign company with 14 per cent of a listed company"),("Held as","FDI"),("Now","New shares to others cut it to 8 per cent")],
  "How is the 8 per cent treated now?","Still as FDI",
  [("As portfolio investment from today","Falling below 10 per cent doesn't change the label."),("It must be sold within five trading days","That rule is for FPIs that go over the limit."),("As FDI for one more year only","No time limit applies.")],
  "Once an investment is FDI, it stays FDI even if the holding later drops below 10 per cent.",MD,"para 2.8.1","falls to a level below 10 percent of the post issue paid-up equity capital on a fully diluted basis, the investment will continue to be treated as FDI.",2)
c("FDI","FDI/INS/004",2,"Convertible, if we feel like it",[("Issuer","Unlisted Indian company"),("Instrument","Debentures the holder may convert into shares, or not"),("Buyer","Foreign company")],
  "Is this FDI?","No. It is debt",
  [("Yes. Any convertible debenture counts","Only fully and compulsorily convertible ones count as equity."),("Yes, once the holder promises to convert","A promise isn't compulsory conversion in the terms."),("No. Debentures can never be FDI","Fully, compulsorily convertible ones can be.")],
  "Only debentures that must convert into shares count as equity instruments. If conversion is optional, it is debt and follows other rules.",MD,"para 4.6.2","Convertible debentures which are not fully, compulsorily and mandatorily convertible are debt instruments",1)
c("FDI","FDI/RTE/005",1,"What \"automatic\" means",[("Sector","100 per cent foreign investment on the automatic route"),("Investor","A company in Germany"),("New colleague","\"So who approves it?\"")],
  "Does this need the Government's prior approval?","No. The automatic route needs none",
  [("Yes. All foreign investment does","Only the Government route needs prior approval."),("Yes, but approval is automatic after 30 days","There is no application, so nothing to approve."),("No, but SEBI must approve each deal","The automatic route has no such step.")],
  "On the automatic route the investor doesn't ask the Government first. The other conditions, such as pricing and reporting, still apply.",MD,"para 5.1.1","Automatic Route is the entry route in which investment by a person resident outside India does not require the prior approval from the Central Government",1)
c("FDI","FDI/PRO/006",1,"A ticket business",[("Target","An online lottery company in India"),("Buyer","Foreign gaming group"),("Offer","20 per cent, fully priced")],
  "Can the foreign group invest?","No. The sector is closed",
  [("Yes, with Government approval","A prohibited sector is closed. Approval doesn't open it."),("Yes, up to 26 per cent","There is no permitted slice in a prohibited sector."),("Yes, if the business is only online","Online lotteries are named in the ban.")],
  "Lottery business, online lotteries included, is on the list of sectors closed to foreign investment.",MD,"para 3.1","Lottery Business including Government/ private lottery, online lotteries.",0)
c("FDI","FDI/LBC/007",2,"The neighbour next door",[("Investor","A company from a country that shares a land border with India"),("Sector","Open to 100 per cent on the automatic route"),("Stake","5 per cent of an unlisted company")],
  "Which entry route applies?","The Government route",
  [("The automatic route, as the sector allows it","Where the investor comes from overrides the sector here."),("The automatic route, as 5 per cent is small","No small-stake exception covers a direct investor like this."),("No route. Such investment is banned","It is allowed, with Government approval first.")],
  "An FDI investor from a country sharing a land border with India may invest only with Government approval, even in an open sector.",MD,"para 3.2","shares land border with India or where the beneficial owner of an investment into India is a citizen of any such country, or where the beneficial ownership of an investment is vested in any such country shall invest only under the Government route.",0)
c("FDI","FDI/LBC/008",3,"The parent changes hands abroad",[("Indian company","Owned by a Dutch company since 2019"),("Now","The Dutch company is being sold to a citizen of a land-border country"),("In India","No shares move")],
  "Is Government approval needed?","Yes. The beneficial owner changes",
  [("No. The Indian shares haven't moved","An indirect change of ownership counts as well."),("No. The investment was approved in 2019","The later change needs its own approval."),("Yes, but only if the company is listed","The rule doesn't depend on listing.")],
  "If existing FDI changes hands, directly or indirectly, and the new beneficial owner falls under the land-border rule, that change needs Government approval too.",MD,"para 3.4","such subsequent change in beneficial ownership shall also require government approval.",0)
c("FDI","FDI/CAP/009",2,"Whose job is the cap?",[("Sector","Foreign investment capped at 74 per cent"),("Investors","Three foreign shareholders"),("Total now","75 per cent")],
  "Who is responsible for staying within the cap?","The Indian company",
  [("The last foreign investor to buy","The rule puts the duty on the company, not a buyer."),("The bank that received the money","The bank handles the payment. The cap is the company's duty."),("RBI, which tracks every holding","RBI receives reports. The company must comply.")],
  "The company receiving the foreign investment must make sure the sector limit and its conditions are met.",MD,"para 5.2.8","The onus of compliance with the sectoral/ statutory caps on foreign investment and attendant conditions if any, will be on the company receiving foreign investment.",0)
c("FDI","FDI/PAY/010",1,"How the money arrives",[("Investor","A company in Japan"),("Buying","New shares of an Indian company"),("Offer","Pay in cash at a meeting in Mumbai")],
  "Is that acceptable?","No. It must come through banking channels",
  [("Yes, if the company gives a receipt","A receipt doesn't replace a bank transfer."),("Yes, if the cash is in foreign currency","The currency isn't the problem. The channel is."),("No. It can only be paid in shares","Money is fine, if it comes through a bank.")],
  "FDI money comes from abroad through banking channels, or from a permitted account the investor holds.",MD,"Annex 1 para 2.1","The amount of consideration should be paid as inward remittance from abroad through banking channels or out of funds held in",2)
c("FDI","FDI/PAY/011",2,"Money in, shares not out",[("Money received","1 March"),("Today","2 May, day 62"),("Shares issued","None yet")],
  "What must the company do?","Refund it within 15 days of day 60",
  [("Issue the shares now, as only two days are lost","The 60 days for issue have already passed."),("Keep it as an interest-free loan","The money must go back. It doesn't turn into a loan."),("Refund it within one year","The refund window is 15 days.")],
  "Shares must be issued within 60 days of receiving the money. If not, the money goes back within 15 days after the 60 days end.",RP,"Regulation 3.1, Schedule I (3)","Where such equity instruments are not issued within sixty days from the date of receipt of the consideration the same shall be refunded to the person concerned by outward remittance through banking channels",1)
c("FDI","FDI/REP/012",1,"Telling RBI about new shares",[("Company","Unlisted Indian company"),("Issued","New shares to a French investor on 1 June"),("Classified as","FDI")],
  "Which form, and when?","Form FC-GPR within 30 days of issue",
  [("Form FC-TRS within 60 days of issue","FC-TRS is for transfers of existing shares."),("No form, as it is the automatic route","The automatic route skips approval, not reporting."),("Form FC-GPR by 15 July next year","The 15 July date belongs to the yearly FLA return.")],
  "A company that issues shares under FDI reports it in Form FC-GPR within 30 days of the issue.",RP,"Regulation 4(1)","shall report such issue in Form FC-GPR, not later than thirty days from the date of issue of equity instruments.",1)
c("FDI","FDI/REP/013",2,"An Indian founder sells to a foreigner",[("Seller","A founder living in Pune"),("Buyer","A foreign company, money can be taken back out"),("Sold","Existing shares, off the exchange")],
  "Who must report the sale in Form FC-TRS?","The founder",
  [("The foreign buyer","The duty is on the side resident in India."),("The company whose shares moved","The company reports new issues, not this sale."),("Nobody, as no new shares were issued","Transfers between a resident and a foreign holder are reported.")],
  "In a sale between a resident and a foreign holder, the resident side files Form FC-TRS.",RP,"Regulation 4(3)(a)","The onus of reporting shall be on the resident transferor / transferee or the person resident outside India holding equity instruments on a non-repatriable basis, as the case may be.",0)
c("FDI","FDI/REP/014",2,"Which clock runs?",[("Shares transferred","10 April"),("Money received","30 April"),("Form","FC-TRS")],
  "From which date do the 60 days run?","10 April, the earlier date",
  [("30 April, when the money came","The earlier of the two dates starts the clock."),("30 April, the later date","The rule picks the earlier date, not the later."),("The end of the financial year","The year-end has nothing to do with this form.")],
  "Form FC-TRS is due within 60 days of the transfer or of the money moving, whichever comes first.",RP,"Regulation 4(3)","The form FCTRS shall be filed within sixty days of transfer of equity instruments or receipt / remittance of funds whichever is earlier.",0)
c("FDI","FDI/REP/015",3,"Sold on the exchange",[("Seller","Foreign company holding FDI shares"),("Sale","On the stock exchange"),("Buyer","Unknown, as on any exchange trade")],
  "Who files Form FC-TRS?","The foreign seller itself",
  [("The unknown resident buyer","For exchange sales the duty shifts to the foreign seller."),("The stock exchange","Exchanges don't file this form."),("Nobody. Exchange trades are exempt","They are reported, by the foreign seller.")],
  "Usually the resident side reports. For a transfer on a stock exchange, the foreign holder reports it.",RP,"Regulation 4(3)(b)","Transfer of equity instruments on a recognised stock exchange by a person resident outside India shall be reported by such person in Form FC-TRS.",1)
c("FDI","FDI/REP/016",2,"The July return",[("Company","Received FDI three years ago"),("This year","No new foreign money"),("Finance head","\"Nothing to file, then\"")],
  "Is the finance head right?","No. The yearly return is due by 15 July",
  [("Yes. It is due only in a year with new money","Money received in earlier years counts too."),("Yes, if the investor sold nothing","Trades don't decide this. Having received FDI does."),("No. It is due within 30 days of year-end","The date is 15 July.")],
  "A company that has received FDI, in this year or an earlier one, files the FLA return with RBI by 15 July each year.",RP,"Regulation 4(2)","shall submit form FLA to the Reserve Bank on or before the 15th day of July of each year.",0)
c("FDI","FDI/REP/017",2,"Receipts issued abroad",[("Indian company","Issues depository receipts under the 2014 scheme"),("Shares","Held by your bank as domestic custodian"),("Issue closed","5 August")],
  "Who files Form DRR?","The domestic custodian, within 30 days",
  [("The company, within 30 days","The regulation gives this form to the domestic custodian."),("The foreign depository, within 60 days","The filing is made in India, by the custodian."),("Nobody, as the receipts trade abroad","The issue is still reported to RBI.")],
  "The domestic custodian reports the issue or transfer of depository receipts in Form DRR within 30 days of the issue closing.",RP,"Regulation 4(5)","The Domestic Custodian shall report in Form DRR, the issue / transfer of depository receipts issued in accordance with the Depository Receipt Scheme, 2014 within 30 days of close of the issue.",1)
c("FDI","FDI/PRI/018",2,"A friendly discount",[("Company","Unlisted, fair value ₹500 a share"),("Issue","New shares to a foreign investor, repatriable"),("Price","₹420, \"as a goodwill gesture\"")],
  "Is the price allowed?","No. It can't be below fair value",
  [("Yes, if the board agrees","Board approval doesn't change the price floor."),("Yes, as the shares are unlisted","Unlisted shares have a floor too, set by a valuation."),("No. It can't be above fair value","The limit on a new issue to a foreigner is a minimum, not a maximum.")],
  "New shares can't go to a foreign investor below fair value. For an unlisted company, a qualified professional certifies that value.",MD,"para 8.1.1","The price of equity instruments of an Indian company issued by it to a person resident outside India should not be less than:",2)
c("FDI","FDI/PRI/019",3,"Selling back to an Indian",[("Seller","Foreign investor, repatriable shares"),("Buyer","Resident Indian"),("Fair value","₹500 a share, unlisted"),("Agreed price","₹650")],
  "Is the price allowed?","No. Fair value is the most they can agree",
  [("Yes. A higher price is always fine","It is fine when a foreigner buys, not when a foreigner sells."),("Yes, if the buyer pays through a bank","The channel is right, but the price is over the ceiling."),("No. They can agree only ₹650 or more","The limit works the other way. It is a maximum.")],
  "When a foreign holder sells to a resident, fair value is a ceiling. This stops extra money leaving India through the price.",MD,"para 8.3.1","The price of equity instruments of an Indian company transferred by a person resident outside India to a person resident in India should not exceed:",0)
c("FDI","FDI/PRI/020",2,"A guaranteed way out",[("Investor","Foreign fund buying unlisted shares"),("Clause","Founders buy back in three years at a fixed 15 per cent gain"),("Lawyer asks","\"Any problem?\"")],
  "Is the clause allowed?","No. An assured exit price can't be promised",
  [("Yes, as it is after one year","The one-year lock-in is met, but the fixed price is the problem."),("Yes, if the gain is under 20 per cent","No level of guaranteed return is allowed."),("No. Foreign investors can't have exit clauses","They can, but at the price prevailing at exit.")],
  "A foreign investor can have a right to exit, but not at a price fixed in advance.",MD,"para 8.3.2","the person resident outside India is not guaranteed any assured exit price at the time of making such investment/ agreement and shall exit at the price prevailing at the time of exit.",1)
c("FDI","FDI/PRI/021",2,"Last quarter's valuation",[("Investment date","1 October"),("Valuation certificate","Dated 1 June"),("Company","Unlisted")],
  "Can the certificate be used?","No. It is more than 90 days old",
  [("Yes. It is from the same financial year","The test is 90 days, not the financial year."),("Yes, if business hasn't changed","The age limit applies either way."),("No. It must be dated the same day","It may be up to 90 days old.")],
  "The valuation certificate must be no more than 90 days old on the day of the investment.",MD,"para 8.11","must not be more than ninety days old as on the date of the investment;",1)
c("FDI","FDI/DEF/022",3,"Pay part of it later",[("Deal","Foreign buyer, resident seller"),("Price","₹100 crore"),("Proposal","₹40 crore paid two years after the agreement")],
  "Does the deferred part fit the rules?","No. It is too large and too late",
  [("Yes. The parties can agree any schedule","The rule sets both a share and a time limit."),("No, but ₹40 crore within 18 months would do","The amount is still over 25 per cent."),("No, but ₹25 crore after two years would do","The time is still over 18 months.")],
  "Up to 25 per cent of the price may be paid later, and within 18 months of the transfer agreement. This plan fails both tests.",MD,"para 7.9.1","can be paid by the buyer on a deferred basis within a period not exceeding eighteen months from the date of the transfer agreement;",2)
c("FDI","FDI/DWN/023",3,"One step removed",[("Company A","Indian, 80 per cent owned by a US company"),("Company A buys","30 per cent of Company B, also Indian"),("Company B says","\"Our investor is Indian\"")],
  "How is A's stake in B treated?","As indirect foreign investment",
  [("As domestic investment, since A is Indian","A is owned from abroad, so its investment counts as foreign."),("As FDI made directly by the US company","It is counted, but as indirect investment through A."),("As foreign only if A holds over 50 per cent of B","The test is who owns A, not how much of B it holds.")],
  "If an Indian company is owned or controlled from abroad, its investment in another Indian company counts as indirect foreign investment. The sector rules apply to it.",MD,"para 9.1.15","another Indian entity (IE) which has received foreign investment and which is not owned and not controlled by resident Indian citizens or is owned or controlled by persons resident outside India;",1)
c("FDI","FDI/DWN/024",3,"A local loan for the next purchase",[("Company A","Indian, owned from abroad"),("Plan","Buy into another Indian company"),("Funding","A rupee loan from an Indian bank")],
  "Can the loan fund it?","No. Money borrowed in India can't be used",
  [("Yes, if the loan is repaid within a year","The source of the money is the problem, not the term."),("Yes, as A is an Indian company","A's foreign ownership brings in this rule."),("No. Only new money from abroad may be used","A's own after-tax profits may be used too.")],
  "Such a company brings funds from abroad or uses its own profits. It can't use money borrowed in India for this purpose.",MD,"para 9.3.6","is required to bring in the requisite funds from abroad and not use funds borrowed in the domestic markets.",2)
c("FDI","FDI/NOT/025",2,"A small cheque for a startup",[("Issuer","An Indian startup"),("Instrument","Convertible note"),("Foreign investor","Offers ₹15 lakh")],
  "Can the startup accept?","No. The minimum is ₹25 lakh in one go",
  [("Yes. Startups have no minimum","Convertible notes sold abroad do."),("Yes, if ₹10 lakh follows next month","The ₹25 lakh must come in a single tranche."),("No. Startups can't issue notes to foreigners","They can, from ₹25 lakh.")],
  "A foreign investor can buy a startup's convertible note for ₹25 lakh or more, in a single tranche.",MD,"para 6.14.1","is permitted to invest in convertible notes issued by an Indian startup company for an amount of twenty five lakh rupees or more in a single tranche.",2)
c("FDI","FDI/RCL/026",2,"The FPI that wants to stay",[("FPI","Close to 10 per cent of a listed company"),("Sends its custodian","Clear intent to switch to FDI, plus approvals and the company's consent"),("Status","Switch not complete")],
  "What does the custodian do first?","Freeze further purchases in that company",
  [("Move the shares to its FDI demat account","That comes last, after the reporting is complete."),("Freeze purchases in all companies","Only the company concerned is frozen."),("Sell the shares above the limit","The FPI has chosen to switch, not to sell.")],
  "Once the custodian has the intent, approvals and consent, it freezes that FPI's purchases in that company until the switch is complete.",RC,"Annex para 3","pursuant to which the Custodian shall freeze the purchase transactions by such FPI in equity instruments of such Indian company, till completion of the reclassification:",1)
c("FDI","FDI/RCL/027",3,"Papers after the fact",[("FPI","Crossed 10 per cent on Monday"),("Government approval","Needed for this sector, not obtained before"),("Request","Keep the excess while it applies")],
  "Can it keep the excess?","No. The excess must be sold",
  [("Yes. The application protects it","Approval had to come before crossing the limit."),("Yes, if the company consents now","Consent also had to come first, and it doesn't replace approval."),("No. It must sell the whole holding","Only the part above the limit must go.")],
  "Approvals and the company's consent are needed before crossing the limit. Without them, the excess must be sold within five trading days of settlement.",RC,"Annex para 3, proviso","where the necessary prior approvals/concurrence have not been obtained by the FPI, the investment beyond the prescribed limit shall be compulsorily divested within the prescribed time.",1)
c("FDI","FDI/RCL/028",3,"Who reports the switch?",[("FPI","Switching to FDI"),("Crossed 10 per cent by","Buying shares on the exchange"),("Question","Which form does the switch need?")],
  "Who files what?","The FPI files Form FC-TRS",
  [("The company files Form FC-GPR","That applies when new shares from the company caused the breach."),("The custodian files Form DRR","That form is for depository receipts."),("Nobody. The bank's daily report is enough","The bank reports too, but the FPI must still file.")],
  "If market purchases caused the breach, the FPI reports the whole holding in Form FC-TRS. If a fresh issue caused it, the company files Form FC-GPR.",RC,"Annex para 4","By the FPI in form FC-TRS, where the investment beyond the prescribed limit is due to acquisition of equity instruments by such FPI in the secondary market.",1)
c("FDI","FDI/RCL/029",2,"Move my shares, please",[("FPI","Has chosen FDI for one company"),("Request","Move the shares from the FPI demat account to the FDI one"),("Reporting","Form not yet filed")],
  "What should the custodian do?","Wait until the reporting is complete",
  [("Move them now and collect the form later","The transfer comes after the reporting, not before."),("Refuse. One demat account must hold both","The framework uses a separate account for FDI."),("Move only the shares above 10 per cent","The entire holding in the company becomes FDI.")],
  "The custodian first checks that the reporting is complete in all respects. Then it unfreezes the shares and moves the whole holding.",RC,"Annex para 5","After ensuring that the reporting for reclassification is complete in all aspects, the custodian shall unfreeze the equity instruments and process the request.",2)
c("FDI","FDI/RGT/030",3,"Bonus on an FDI holding",[("Investor","Foreign company, shares held as FDI"),("Event","Bonus issue"),("Received","New shares worth 0.4 per cent of the company")],
  "How are the bonus shares classified?","As FDI, like the original shares",
  [("As portfolio investment, being under 10 per cent","They take the label of the shares they came from."),("As domestic, since no money came in","A free issue doesn't change who holds the shares."),("As the investor chooses","There is no choice. The label carries over.")],
  "Shares received through a rights or bonus issue keep the nature of the original holding, whether FDI or FPI.",MD,"para 6.12.1","the nature of investment (FDI or FPI) shall remain the same as that of original investment against which rights were issued;",1)

# ======== FVCI ========
c("FVC","FVC/REG/001",1,"Who signs the certificate?",[("Applicant","A venture fund in Mauritius"),("Wants","FVCI registration"),("Sent the form to","SEBI, by post")],
  "Where should the application go?","To a designated depository participant",
  [("To RBI","RBI has no part in granting this certificate."),("To SEBI directly","Since 2025 the DDP handles it on SEBI's behalf."),("To the stock exchange where it will trade","Exchanges don't register foreign investors.")],
  "A foreign venture capital investor applies to a designated depository participant, which grants the certificate on SEBI's behalf.",FV,"Regulation 3(1)","No person shall buy, sell or otherwise deal in securities as a foreign venture capital investor unless it has obtained a certificate granted by a designated depository participant on behalf of the Board.",2)
c("FVC","FVC/CUS/002",1,"No custodian yet",[("FVCI","Registered last week"),("First deal","Ready to sign"),("Custodian","Not appointed. \"The shares are unlisted anyway\"")],
  "Can it invest first and appoint later?","No. The agreement comes before any investment",
  [("Yes, for unlisted shares","The rule makes no exception for unlisted shares."),("Yes, within 30 days of the first deal","There is no grace period."),("No, unless its bank keeps the share certificates","A bank relationship doesn't replace a custodian.")],
  "An FVCI signs an agreement with a DDP and a custodian before making any investment.",FV,"Regulation 14(1)","shall enter into an agreement with a designated depository participant and a custodian, before making any investment under these regulations.",2)
c("FVC","FVC/ELG/003",1,"A fund from Mumbai",[("Applicant","A fund set up in Mumbai"),("Investors","Mostly foreign"),("Wants","FVCI registration")],
  "Is it eligible?","No. It is set up in the wrong place",
  [("Yes. Its investors are mostly foreign","The test is where the applicant is set up."),("Yes, if its manager is foreign","The manager's location isn't the test."),("No. Only governments can register","Private funds can register too.")],
  "An FVCI is set up outside India or in an International Financial Services Centre such as GIFT City. An ordinary Mumbai fund could look at the AIF rules.",FV,"Regulation 4(a)","the applicant is an entity incorporated or established outside India or in International Financial Services Centre;",0)
c("FVC","FVC/VCU/004",1,"Is it a venture company?",[("Target","Domestic software company"),("Shares","Listed on a recognised exchange for two years"),("Client note","\"Count it as a venture capital undertaking\"")],
  "Is the note right?","No. The company is listed",
  [("Yes. Software is a venture sector","The sector is fine, but the company is listed."),("Yes, if it is under ten years old","Age isn't part of this test."),("No. Software companies are excluded","Software isn't on the excluded list.")],
  "A venture capital undertaking is a domestic company that isn't listed at the time of the investment.",FV,"Regulation 2(1)(m)(i)","Which is not listed on a recognised stock exchange in India at the time of making investment;",1)
c("FVC","FVC/BNK/005",1,"Where the rupees sit",[("FVCI","Newly registered"),("Needs","An account for its Indian investments"),("Idea","Use the custodian's own account")],
  "What does the FVCI need?","Its own account with a designated bank",
  [("Nothing. The custodian's account will do","The FVCI arranges its own account with a designated bank."),("An ordinary resident savings account","It uses a special non-resident rupee or foreign currency account."),("An account with SEBI","SEBI doesn't run accounts for investors.")],
  "An FVCI arranges a special non-resident rupee account or a foreign currency account with a designated bank.",FV,"Regulation 8(1)(c)","it shall enter into arrangement with a designated bank for the purpose of operating a special non-resident rupee or foreign currency account;",1)
c("FVC","FVC/LIM/006",2,"The two-thirds rule",[("FVCI","Not a SWAGAT-FI"),("Investible funds","₹300 crore"),("Life cycle","About to end"),("In unlisted venture shares","₹150 crore")],
  "Is the split right?","No. At least ₹200 crore was needed",
  [("Yes. Half is enough","The minimum is 66.67 per cent, not 50."),("Yes. There is no minimum for an FVCI","There is, unless the investor is a SWAGAT-FI."),("No. All ₹300 crore was needed","Up to 33.33 per cent may go into other permitted investments.")],
  "At least 66.67 per cent of investible funds goes into unlisted equity or equity-linked instruments. On ₹300 crore that is about ₹200 crore.",FV,"Regulation 11(c)(i)","of the investible funds shall be invested in unlisted equity shares or equity linked instruments",3)
c("FVC","FVC/LIM/007",3,"Year two and out of balance",[("FVCI","Second year of a ten-year life"),("Unlisted venture shares","40 per cent of investible funds"),("Junior's note","\"Breach. Report today\"")],
  "Is this a breach today?","No. The life cycle hasn't ended",
  [("Yes. It must be met every day","The regulation tests it at the end of the life cycle."),("Yes. It must be met by the end of year one","No first-year deadline exists."),("No. The minimum is only 33.33 per cent","The minimum is 66.67. The reason here is timing.")],
  "The minimum is 66.67 per cent, but the split has to be reached by the end of the fund's life cycle, not from the first day.",FV,"Regulation 11, Explanation","The investment conditions and restrictions stipulated in clause (c) of regulation 11 shall be achieved by the Foreign Venture Capital Investor by the end of its life cycle.",2)
c("FVC","FVC/LIM/008",3,"A trusted investor's portfolio",[("FVCI","Also a SWAGAT-FI"),("Unlisted venture shares","20 per cent at the end of its life cycle"),("Desk note","\"Below 66.67 per cent\"")],
  "What applies?","The 66.67 per cent minimum doesn't apply to it",
  [("It is in breach, as every FVCI is covered","SWAGAT-FIs are carved out of this split."),("It gets two extra years to comply","It isn't given more time. The limits don't apply."),("Its minimum is halved to 33.33 per cent","The limits are switched off, not halved.")],
  "The investment split of 66.67 and 33.33 per cent doesn't apply to SWAGAT-FIs.",FV,"Regulation 11, proviso","specified under sub-clause (ii) of clause (c) shall not be applicable to SWAGAT-FIs.",0)
c("FVC","FVC/LIM/009",3,"A loan to a stranger",[("FVCI","Wants to buy debentures of a venture company"),("Its shares in that company","None, now or before"),("Room in the 33.33 per cent part","Plenty")],
  "Can the debentures go in the 33.33 per cent part?","No. It holds no equity there",
  [("Yes. Debt is always allowed there","Only debt of a company where it already holds equity."),("Yes, if the debentures are listed","Listing doesn't fix the missing equity investment."),("No. FVCIs can never hold debt","They can, after an equity investment in the same company.")],
  "The smaller part may include debt of a venture company, but only one where the FVCI has already invested by way of equity.",FV,"Regulation 11(c)(ii)(b)","has already made an investment by way of equity;",1)
c("FVC","FVC/LIM/010",2,"Listed shares by special allotment",[("FVCI","Gets a preferential allotment"),("Company","Listed"),("Wants to sell","After four months")],
  "Can it sell at four months?","No. The shares are locked in for one year",
  [("Yes. Listed shares are free to trade","Shares from this allotment carry a lock-in."),("Yes, but only to another FVCI","The buyer's type doesn't lift the lock-in."),("No. They are locked in for three years","The lock-in here is one year.")],
  "An FVCI may take a preferential allotment of a listed company within its 33.33 per cent part, with a one-year lock-in.",FV,"Regulation 11(c)(ii)(c)","preferential allotment of equity shares of a listed company subject to lock in period of one year.",2)
c("FVC","FVC/VCU/011",2,"Gold on credit",[("Target","Unlisted Indian company"),("Business","Loans against gold"),("FVCI plan","Count it as a venture capital undertaking")],
  "Does it count?","No. Gold financing is excluded",
  [("Yes. It is unlisted, and that is enough","The line of business matters too."),("Yes, if the loans are small","The exclusion has no size test."),("No. All service companies are excluded","Services are allowed. Gold financing is named as excluded.")],
  "Gold financing is one of the activities left out of the definition of a venture capital undertaking.",FV,"Regulation 2(1)(m)(ii)(2)","gold financing;",1)
c("FVC","FVC/REG/012",2,"How long should it take?",[("Complete application","Reached the DDP on 1 September"),("More information","None asked for"),("Client asks","\"When will we hear?\"")],
  "What is the outer limit for the DDP?","30 days from receiving the application",
  [("90 days from receiving the application","That is three times too long."),("7 working days from receiving it","Seven working days is for reporting some changes."),("There is no time limit","The regulation sets one.")],
  "The DDP decides as soon as it can, within 30 days of the application or of the extra information it asked for, whichever is later.",FV,"Regulation 7(2)","not later than thirty days after receipt of application by the designated depository participant, or after the information called for under regulation 5 has been furnished; whichever is later.",0)
c("FVC","FVC/REG/013",3,"Rejected, and unhappy",[("DDP","Rejected the application on eligibility"),("Applicant","Thinks the DDP is wrong"),("Letter received","12 days ago")],
  "What can the applicant do?","Ask SEBI to reconsider",
  [("Nothing. The DDP's decision is final","SEBI can be asked to look again."),("Ask RBI to reconsider","The request goes to SEBI."),("Wait one year, then apply again","No such wait is set. SEBI can reconsider now.")],
  "An applicant can ask SEBI to reconsider within 30 days of receiving the rejection. This doesn't work if the reason was technical, such as missing papers or an unpaid fee.",FV,"Regulation 6(3)","apply to the Board for reconsideration of the decision of the designated depository participant:",2)
c("FVC","FVC/OBL/014",2,"No longer eligible",[("FVCI","Finds it no longer meets the eligibility rules"),("Found on","Monday"),("Plan","Mention it in the next yearly letter")],
  "When must it tell SEBI and the DDP?","Within seven working days",
  [("In the next yearly letter","That could be months too late."),("Within thirty days","The limit is seven working days."),("Only if the DDP asks","The FVCI must speak up by itself.")],
  "An FVCI that stops meeting the eligibility rules tells SEBI and its DDP in writing within seven working days.",FV,"Regulation 8(3)","shall inform the Board and designated depository participant in writing as soon as possible but not later than seven working days.",1)
c("FVC","FVC/FEE/015",2,"The fee that wasn't paid",[("FVCI","Registered many years ago, holds Indian shares"),("Renewal fee","Overdue"),("Order","Sell some shares to raise the fee")],
  "What should the custodian do?","Block the sale until the fee is paid",
  [("Allow the sale, as the money will pay the fee","Sales are blocked as well as purchases."),("Allow sales, block purchases","For this FVCI both are blocked."),("Sell the whole portfolio at once","Nothing requires a full sale.")],
  "Until the renewal fee is paid, the custodian makes sure the FVCI makes no new investment and sells nothing.",FV,"Regulation 14(2)(d)","ensuring that a foreign venture capital investor does not make any new investment or sell its existing investment until renewal fee is paid in terms of sub-regulation (4) of Regulation 9;",2)
c("FVC","FVC/FEE/016",2,"Does the certificate expire?",[("FVCI","Registered on 1 July 2025, not a SWAGAT-FI"),("Client asks","\"When does our certificate end?\"")],
  "What is the right answer?","Never, if it pays every five years",
  [("After five years, then it applies afresh","No fresh application. A fee keeps it in force."),("Never, and there is nothing more to pay","A renewal fee is due for each five-year block."),("After three years, like an FPI","FPI blocks are three years. FVCI blocks are five.")],
  "FVCI registration is permanent unless suspended, cancelled or surrendered. A renewal fee is paid for every five-year block from the sixth year.",FV,"Regulation 9(2)","renewal fee as specified in the Second Schedule for every block of five years from the beginning of the sixth year from the date of grant of certificate of registration",1)
c("FVC","FVC/FEE/017",2,"Registering in 2027",[("Applicant","Wants FVCI registration"),("Certificate date","February 2027"),("Old fee note","US$2,500")],
  "What is the registration fee?","₹2,30,000, paid in foreign exchange",
  [("US$2,500, as before","The rupee amount replaces it from 6 January 2027."),("₹9,000, paid in foreign exchange","That is the renewal fee."),("No fee, as the DDP grants it","The DDP collects the fee and passes it to SEBI.")],
  "From 6 January 2027 the FVCI registration fee is stated in rupees: ₹2,30,000, paid in the foreign exchange equivalent.",FV,"Second Schedule para (1), as amended w.e.f. 6 January 2027","Rs. 2,30,000 in eligible foreign exchange equivalent",1)
c("FVC","FVC/END/018",2,"Time to leave",[("FVCI","Has sold everything in India"),("Wants","To give up its registration"),("DDP","Has checked the papers")],
  "Can the DDP accept the surrender now?","Only after SEBI approves",
  [("Yes. The DDP decides alone","SEBI's approval comes first."),("Yes, once RBI approves","The approval needed is SEBI's."),("No. Registration can't be given up","It can be surrendered.")],
  "The FVCI asks its DDP, and the DDP accepts the surrender after getting SEBI's approval.",FV,"Regulation 9(6)","who shall accept the surrender of the certificate of registration after obtaining approval from the Board.",2)
c("FVC","FVC/OBL/019",2,"Clearing the cupboards",[("FVCI","Wants to destroy records from six years ago"),("Records","Books of account and deal papers")],
  "Can it destroy them?","No. They are kept for eight years",
  [("Yes. Five years is enough","The regulation asks for eight."),("Yes, if the deals are closed","Closing a deal doesn't shorten the period."),("No. They are kept for ever","The period for the FVCI is eight years.")],
  "An FVCI keeps its books, records and documents for eight years.",FV,"Regulation 12(1)","Every Foreign Venture Capital Investor shall maintain for a period of eight years, books of accounts, records and documents",0)
c("FVC","FVC/LIM/020",3,"All in one fund",[("FVCI","Wants to put all its committed money into one Indian fund"),("Fund","A SEBI-registered venture capital fund"),("Risk team","\"Surely there is a limit\"")],
  "Can it put everything in one fund?","Yes. The regulation allows it",
  [("No. The limit is 25 per cent in one fund","That limit was for one company, and it was removed in 2004."),("No. The limit is 33.33 per cent","That share is for other kinds of investment."),("Yes, but only with SEBI's approval","No approval is asked for.")],
  "SEBI's rules let an FVCI invest all its committed funds in one venture capital fund or alternative investment fund. RBI's rules name venture capital funds and Category I AIFs.",FV,"Regulation 11(b)","it can invest its total funds committed in one venture capital fund",1)
c("FVC","FVC/OBL/021",3,"Trouble at home",[("FVCI","Fined by its home regulator"),("Link to India","None"),("Compliance head","\"No need to tell anyone here\"")],
  "Is the compliance head right?","No. It has seven working days to report",
  [("Yes, as it has no link to India","Any penalty by an overseas regulator against it is covered."),("Yes, unless the fine is over US$1 million","There is no minimum amount."),("No, but the yearly report is soon enough","The limit is seven working days.")],
  "An FVCI reports penalties, pending proceedings and inspection findings by an overseas regulator within seven working days.",FV,"Regulation 15A(e)","as soon as possible but not later than seven working days, inform the Board and the designated depository participant, in case of any penalty, pending litigation or proceedings,",0)
c("FVC","FVC/ACC/022",3,"A second account at the same depository",[("FVCI","Has a demat account at a depository, opened by another DDP"),("Asks you","To open one more there, also as an FVCI")],
  "Can you open it?","No. One FVCI account per depository",
  [("Yes, if the first DDP agrees","Its consent doesn't change the limit."),("Yes, if the accounts hold different shares","Splitting the holdings makes no difference."),("No. One FVCI account in all of India","The check is per depository, so one at each is possible.")],
  "Before opening an account, the DDP checks that the applicant has no other FVCI account at that depository.",FV,"Regulation 15B(1)(b)","carry out necessary due diligence to ensure that no other depository account per depository is held by any of the concerned applicant as a foreign venture capital investor;",1)
c("FVC","FVC/SEC/023",2,"A startup that teaches music",[("FVCI","Wants shares in an Indian startup"),("Business","App with music lessons for children"),("Desk note","\"Music lessons aren't on the FVCI sector list\"")],
  "Can the FVCI invest?","Yes. For a startup the sector list doesn't matter",
  [("No. Only listed sectors are open","That holds for companies that aren't startups."),("No. FVCIs can buy only biotech","Biotechnology is one of several sectors."),("Yes, and foreign investment caps don't apply","For equity, the sector caps and entry routes still apply.")],
  "RBI's sector list limits FVCI investment in other companies. A startup can be in any sector, though the caps, entry routes and other conditions still apply to equity. An online shop selling its own stock, for example, stays closed to foreign investment.",MD,"Annex 6 para 1.3","An FVCI can invest in equity or equity linked instrument or debt instrument issued by an Indian startup company irrespective of the sector in which the startup company is engaged.",2)

# ======== WHICH ROUTE? ========
c("RTE","RTE/FPI/001",1,"The pension fund",[("Investor","Overseas pension fund, registered with a DDP"),("Wants","1 per cent of a listed company"),("How","Buying on the stock exchange")],
  "Which route is this?","FPI",
  [("FDI","In a listed company, FDI starts at 10 per cent."),("FVCI","That route is built around young, unlisted companies."),("AIF","An AIF is an Indian fund, not a way for this investor to hold shares.")],
  "A small stake in a listed company, bought on the exchange by a registered investor, is portfolio investment.",MD,"para 6.2","Purchase/ sale of equity instruments of a listed Indian company on a recognised stock exchange in India by Foreign Portfolio Investors is permitted",1)
c("RTE","RTE/FDI/002",1,"The new factory",[("Investor","Foreign car maker"),("Wants","To set up its own company in India"),("Stake","100 per cent, unlisted")],
  "Which route is this?","FDI",
  [("FPI","An unlisted company you own outright isn't portfolio investment."),("FVCI","This is a business building its own subsidiary, not a venture investor."),("IPO","Nothing is being sold to the public.")],
  "Equity in an unlisted Indian company held by a foreign investor is FDI, and full ownership certainly is.",MD,"para 2.8",FDIDEF,1)
c("RTE","RTE/FVC/003",1,"The biotech start",[("Investor","Overseas fund registered with SEBI for venture investing"),("Wants","Shares in an unlisted Indian biotechnology company")],
  "Which route is its licence for?","FVCI",
  [("FPI","Its licence is for venture investing, and the company is unlisted."),("Mutual fund","A mutual fund is an Indian pooled scheme."),("PMS","That is a service from an Indian portfolio manager.")],
  "A registered FVCI may buy unlisted securities of an Indian company in named sectors. Biotechnology is one of them.",MD,"Annex 6 para 1.2","An FVCI is permitted to invest in securities (not listed on a recognised stock exchange at the time of issue), of an Indian company engaged in the following sectors:",0)
c("RTE","RTE/IND/004",1,"An Indian living in Dubai",[("Investor","An Indian citizen living in Dubai"),("Wants","Listed shares, with the right to take the money back out"),("How","On the exchange, through a designated bank branch")],
  "Which route fits?","The route for individuals living abroad",
  [("FPI registration as a pension fund","The investor is one person, not a pension fund."),("FVCI","Venture registration has nothing to do with this."),("None. NRIs can't buy listed shares","They can, and may take the money back out.")],
  "People living abroad, including NRIs and OCIs, can buy listed shares on the exchange on a repatriation basis.",MD,"para 6.3","by an individual person resident outside India including a Non-Resident Indian (NRI) or Overseas Citizen of India (OCI) on repatriation basis is permitted",0)
c("RTE","RTE/AIF/005",1,"Units, not shares",[("Investor","Foreign company"),("Wants","To back an Indian private fund"),("Buys","Units of a SEBI-registered AIF")],
  "What is it investing in?","An investment vehicle",
  [("A listed company","It is buying units of a fund, not listed shares."),("A limited liability partnership","An AIF counts as an investment vehicle under these rules."),("Nothing. Foreigners can't buy AIF units","They can, subject to the rules.")],
  "AIFs, REITs and InvITs are \"investment vehicles\". Foreign investors can buy their units under a separate set of conditions.",MD,"Annex 7 para 1.1","is permitted, with effect from November 13, 2016, to invest in units of Investment Vehicles.",2)
c("RTE","RTE/IND/006",2,"No Indian roots",[("Investor","A teacher in Canada, never an Indian citizen"),("Wants","Listed Indian shares in their own name, repatriable"),("Desk note","\"Only NRIs and OCIs can do this\""),("Date","December 2026")],
  "Is the note right?","No. Any individual abroad can",
  [("Yes. They must register as an FPI","The individual route no longer needs Indian origin."),("Yes. They must use FDI","A small listed holding isn't FDI."),("No, but they can buy only mutual funds","Listed shares are allowed.")],
  "The rules now speak of an individual living outside India, including NRIs and OCIs. The change came with the June 2026 amendments. Each person stays under 10 per cent of a company.",MD,"Annex 3 para 1.1","An individual person resident outside India is allowed to purchase or sell equity instruments of a listed Indian company on repatriation basis, on a recognised stock exchange in India, subject to the following conditions:",2)
c("RTE","RTE/FDI/007",2,"Exactly ten",[("Investor","Foreign company"),("Target","Listed Indian company"),("Stake","Exactly 10 per cent, fully diluted")],
  "Which side of the line is it?","FDI",
  [("FPI, as it isn't above 10 per cent","Portfolio investment must be less than 10 per cent."),("Either, as the investor prefers","The size decides, not the investor."),("FVCI","The licence and the listed target don't match that route.")],
  "Portfolio investment is under 10 per cent. FDI is 10 per cent or more. Exactly 10 is FDI.",MD,"para 2.9","less than 10 percent of the post issue paid-up equity capital on a fully diluted basis of a listed Indian company",2)
c("RTE","RTE/IND/008",3,"Money that stays in India",[("Investor","An OCI living in London"),("Buys","Shares of an unlisted Indian company"),("Basis","Non-repatriation. The money stays in India")],
  "How is it counted?","As domestic investment",
  [("As FDI, since the company is unlisted","That is true for repatriable money. This isn't."),("As FPI, up to 10 per cent","The investor isn't using the portfolio route."),("As indirect foreign investment","That is for foreign-owned Indian companies investing onward.")],
  "Money an NRI or OCI invests on a non-repatriation basis is treated like a resident's investment.",MD,"Annex 4 para 1.2","will be deemed to be domestic investment at par with the investment made by residents.",2)
c("RTE","RTE/LLP/009",3,"The partnership offer",[("Investor","A registered FPI"),("Offer","A share in the capital of an Indian LLP"),("LLP's sector","100 per cent automatic, no conditions")],
  "Can it invest as an FPI?","No. FPIs can't put capital into an LLP",
  [("Yes, up to 10 per cent of the capital","The 10 per cent limit is for listed companies."),("Yes, as the sector is fully open","The sector is fine. The type of investor isn't."),("No. LLPs can't take any foreign money","Other foreign investors can, in open sectors.")],
  "Foreign investors can put capital into an LLP in a fully open sector, but the rule leaves out FPIs and FVCIs.",MD,"Annex 5 para 1.2","not being a Foreign Portfolio Investor (FPI) or a Foreign Venture Capital Investor (FVCI), is permitted to contribute to the capital of an LLP",0)
c("RTE","RTE/FDI/010",3,"The owner wants more",[("Investor","Foreign parent that controls a listed Indian company, under the takeover rules"),("Wants","2 per cent more, bought on the exchange"),("FPI registration","None")],
  "Can it buy on the exchange?","Yes, under FDI, as it already has control",
  [("No. Only FPIs can buy on the exchange","An investor already in control may buy there too."),("Yes, but the 2 per cent counts as FPI","It adds to an FDI holding, so it is FDI."),("No. It must buy from the company","Buying new shares is one way, not the only one.")],
  "A foreign investor that already controls a listed company under SEBI's takeover rules, and keeps that control, may buy more on the exchange under FDI.",MD,"Annex 1 para 1.2","The person resident outside India making the investment has already acquired control of such company in accordance with SEBI (Substantial Acquisition of Shares and Takeover) Regulations, 2011 and continues to hold such control;",1)
c("RTE","RTE/FPI/011",2,"No registration, no control",[("Investor","Foreign company, not registered as anything"),("Holds today","Nothing in the listed company"),("Wants","3 per cent, bought on the exchange")],
  "What does it need to do first?","Register as an FPI",
  [("Nothing. Anyone may buy on the exchange","A foreign company can't simply place the order."),("Use FDI, as it is a company","Under FDI, exchange purchases are for those already in control."),("Register as an FVCI","That licence is for venture investing.")],
  "Under FDI, only an investor that already controls the company can buy on the exchange. A newcomer wanting 3 per cent registers as an FPI.",MD,"Annex 1 para 1.2","The person resident outside India making the investment has already acquired control of such company in accordance with SEBI (Substantial Acquisition of Shares and Takeover) Regulations, 2011 and continues to hold such control;",1)
c("RTE","RTE/DBT/012",3,"It is called a debenture",[("Investor","Foreign parent"),("Gives its Indian company","Money against non-convertible debentures"),("Finance team","\"Record it as FDI\"")],
  "Is the finance team right?","No. It is borrowing",
  [("Yes. The money came from the owner","The instrument decides, not who holds it."),("Yes, as the company is unlisted","FDI needs equity instruments. These aren't."),("No. It is portfolio investment","Portfolio equity rules don't cover this either.")],
  "Debentures that never convert are debt, so they follow the external commercial borrowing rules and not the FDI route.",MD,"para 4.6.4","shall be treated as debt and shall conform to External Commercial Borrowing (ECB) guidelines",1)
c("RTE","RTE/FVC/013",2,"Haggling over the price",[("Investor","Registered FVCI"),("Buying","Permitted shares from an Indian holder"),("Agreed price","Below a valuer's fair value"),("Desk note","\"FDI has a price floor\"")],
  "Does the floor stop this deal?","No. FVCIs can agree any price",
  [("Yes. The floor covers all foreign buyers","The FVCI route has its own price rule."),("Yes, unless SEBI approves the price","No approval is asked for."),("No, because the shares are unlisted","Unlisted shares have a floor under FDI. The FVCI licence is the reason.")],
  "An FVCI buys and sells its permitted securities at any price both sides accept. This is one of the main differences from FDI.",MD,"Annex 6 para 1.8","An FVCI may acquire/ transfer securities/ instruments permitted for it at a price that is mutually acceptable to the buyer and the seller/ issuer.",0)
c("RTE","RTE/FVC/014",3,"The clothing chain",[("Investor","Registered FVCI"),("Target","Unlisted clothing retailer, not a startup"),("Wants","To buy newly issued shares")],
  "Does the FVCI route cover it?","No. Its sector isn't on the list",
  [("Yes. Any unlisted company qualifies","RBI limits the route to named sectors, or startups."),("Yes, if it stays under 10 per cent","The size doesn't cure the sector."),("No. FVCIs can't buy newly issued shares","They can buy from the company or from a holder.")],
  "Outside startups, the FVCI route covers a set list, such as biotechnology and infrastructure. Clothing retail isn't on it, so the investor would look at FDI, which has its own conditions for retail.",MD,"Annex 6 para 1.2","An FVCI is permitted to invest in securities (not listed on a recognised stock exchange at the time of issue), of an Indian company engaged in the following sectors:",1)
