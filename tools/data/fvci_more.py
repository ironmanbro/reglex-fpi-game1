"""More FVCI cases (chapter FVC), December 2026, from the SEBI (Foreign Venture Capital Investor) Regulations 2000 (amended to 10 July 2026)
and Annex 6 of the RBI Master Direction on Foreign Investment. Card format: see cards.py. Quotes are verbatim;
tools/check_quotes.py fvci_more DIR compares them."""
import os, runpy
T = """
@FVC/DEF/101 | 2 | 0 | Which funds count?
F Term = "Venture Capital Fund" in the FVCI rules ; Fund offered = A Category II AIF ; Desk = Ticks "venture capital fund"
Q Is the desk right?
+ No. That sits under Category I
- Yes. Every AIF is a venture fund :: Only the venture capital sub-category is.
- Yes, if it buys unlisted shares :: The registration category decides it.
- No. No AIF can be one :: A Category I venture capital fund is one.
W In these rules a venture capital fund is one under the 1996 rules, or the venture capital sub-category of Category I AIFs.
S Regulation 2(1)(l) :: in the sub-category of “Venture Capital Fund’ under Category I Alternative Investment Fund.
@FVC/DEF/102 | 2 | 0 | Convertible, maybe
F Instrument = Debentures ; Terms = Holder may choose to convert into shares ; Desk = "Not equity linked. Conversion isn't certain"
Q Under the FVCI rules, is it equity linked?
+ Yes. Optional conversion counts
- No. It must convert for certain :: That is RBI's test for FDI. These rules accept both.
- No. Debentures never count :: Convertible ones do.
- Yes, but only after it converts :: It counts from the start.
W The FVCI rules treat instruments that must or may convert into shares as equity linked.
S Regulation 2(1)(f) :: optionally] convertible into equity
@FVC/DEF/103 | 3 | 0 | A lender that finances roads
F Target = A finance company registered with RBI ; Kind = Infrastructure finance company ; Desk = "NBFCs are excluded"
Q Is it excluded as a venture capital undertaking?
+ No. This kind is let through
- Yes. All NBFCs are excluded :: A few kinds are exceptions.
- Yes, unless it is listed :: A listed company wouldn't qualify at all.
- No. All NBFCs are let through :: Most are excluded.
W NBFCs are excluded, but infrastructure finance companies, asset finance companies and some core investment companies aren't.
S Regulation 2(1)(m)(ii) :: Asset Finance Companies (AFCs), and Infrastructure … Finance Companies (IFCs) registered with Reserve Bank of
@FVC/DEF/104 | 2 | 0 | Listed after we bought
F FVCI bought shares = 2024, company unlisted ; Company listed = 2026 ; Desk = "It was never a venture capital undertaking"
Q Is the desk right?
+ No. The purchase date is the test
- Yes. It is listed today :: What matters is the time of investment.
- Yes, unless the FVCI sells now :: No sale is needed.
- No. Listing never matters :: It matters on the day of investment.
W A venture capital undertaking must be unlisted when the investment is made. Listing later doesn't undo that.
S Regulation 2(1)(m)(i) :: Which is not listed on a recognised stock exchange in India at the time of making investment
@FVC/DEF/105 | 3 | 0 | The money that counts
F Fund committed for India = USD 50 million ; Running costs = USD 2 million ; Question = What are the "investible funds"?
Q How much is it?
+ USD 48 million
- USD 50 million :: Running costs are taken off.
- USD 52 million :: Costs are taken off, not added.
- USD 2 million :: That is the cost, not the fund.
W Investible funds are what is committed for India, less the cost of running the fund.
S Regulation 2(1)(i) :: means the fund committed for investments in India net of expenditure for administration and management of the fund
@FVC/ELG/107 | 2 | 1 | Which regulator back home?
F Applicant's country = Its securities regulator has signed no agreement with SEBI or IOSCO ; Applicant = A private fund ; Papers = Complete
Q Can it be registered?
+ No. The country link is missing
- Yes. Its papers are complete :: The home country test isn't met.
- Yes, if a global custodian vouches :: That doesn't replace the test.
- Yes, with a higher fee :: No fee replaces the test.
W The applicant's home securities regulator must have signed IOSCO's multilateral agreement or one with SEBI.
S Regulation 4(b) :: is a signatory to the International Organization of Securities Commission’s Multilateral Memorandum of Understanding
@FVC/ELG/108 | 3 | 0 | A government investor
F Applicant = Owned by a foreign government ; Its regulator = No IOSCO agreement ; Country = Approved by the Government of India
Q Can it still qualify?
+ Yes. Its country is approved
- No. The IOSCO test has no exceptions :: Government investors have one.
- No. Governments can't be FVCIs :: They can.
- Yes, and approval of the country isn't needed :: It is the approval that opens the door.
W Government-related investors qualify if they are from a country the Government of India has approved.
S Regulation 4(b), proviso :: if such applicant is a resident in the country as may be approved by the Government of India
@FVC/ELG/109 | 3 | 0 | A bank applies
F Applicant = A foreign bank ; Home central bank = Not a BIS member ; Home banking regulator = Regulates the bank
Q Does the BIS test stop it?
+ No. Being regulated is enough
- Yes. BIS membership is a must :: Not for a bank regulated at home.
- Yes, unless SEBI waives it :: The rule itself gives the exception.
- No. Banks face no tests at all :: The other tests still apply.
W A bank's home central bank should be a BIS member. The test falls away if the bank is regulated by its home banking regulator.
S Regulation 4(c), proviso :: shall not apply in case the applicant is regulated by the banking sector regulator in its home jurisdiction
@FVC/ELG/110 | 1 | 0 | A name on the list
F Applicant = A foreign fund ; Beneficial owner = On the UN Security Council's sanctions list ; Stake = 30 per cent
Q Can the fund be registered?
+ No
- Yes, if the owner stays passive :: Being passive doesn't help.
- Yes, if the stake drops to 25 per cent :: A sanctioned beneficial owner is the problem.
- Yes, with extra reporting :: Reporting doesn't cure it.
W Neither the applicant nor its beneficial owners can be on the UN sanctions list.
S Regulation 4(d) :: shall not be the person(s) mentioned in the Sanctions List notified from time to time by the United Nations Security Council
@FVC/ELG/111 | 2 | 0 | From Gujarat, with a foreign label
F Applicant = Set up in India's International Financial Services Centre ; Investors = From many countries ; Desk = "Only entities outside India can apply"
Q Is the desk right?
+ No. IFSC entities can apply too
- Yes. The IFSC is in India :: The rule names the IFSC as well.
- Yes, unless it moves abroad :: No move is needed.
- No. Any Indian company can apply :: Only IFSC entities among them.
W The applicant can be set up outside India or in an International Financial Services Centre.
S Regulation 4(a) :: is an entity incorporated or established outside India or in International Financial Services Centre
@FVC/REG/112 | 2 | 1 | Missing pages
F Application = Two forms unsigned ; DDP = Wants to reject it today ; Applicant = Hasn't been told
Q What should the DDP do first?
+ Give a chance to fix it
- Reject it and keep the fee :: The applicant must get a chance first.
- Send it to SEBI to decide :: The DDP deals with it.
- Approve it and ask later :: An incomplete form can't be approved.
W Before rejecting, the DDP must hear the applicant and give time to fix the gaps.
S Regulation 6(1), proviso :: shall be given a reasonable opportunity of being heard and to remove the deficiency
@FVC/REG/113 | 3 | 1 | Refused for an unpaid fee
F Application = Rejected ; Reason = The fee was never paid ; Applicant = Asks SEBI to reconsider
Q Will SEBI reconsider?
+ No. The reason is technical
- Yes. Any refusal can go to SEBI :: Technical refusals are left out.
- Yes, if asked within thirty days :: The time limit isn't the issue here.
- No. SEBI never reconsiders :: It does, for other reasons.
W SEBI won't reconsider a refusal over missing papers or an unpaid fee.
S Regulation 6(3), proviso :: shall not be considered by the Board where the rejection was on account of technical reasons
@FVC/REG/114 | 2 | 1 | A verbal no
F DDP = Rejects an application ; Tells the applicant = On the phone ; Reasons = "It wasn't suitable"
Q What is wrong?
+ It must be in writing, with reasons
- Only SEBI can say no :: The DDP can reject.
- Nothing. A call is quick and clear :: The rule asks for writing.
- The applicant must be told in person :: Writing is what is needed.
W A rejection must be sent in writing and say why.
S Regulation 6(2) :: to the applicant in writing indicating the grounds for rejection of the application.
@FVC/REG/115 | 2 | 1 | Stuck on a question
F DDP = Unsure how a rule applies to an applicant ; Client = Pressing for an answer ; Desk = "Let's guess and move on"
Q What can the DDP do?
+ Ask SEBI for instructions
- Decide and note it down :: A guess isn't a safe answer.
- Ask another DDP to decide :: Another DDP can't settle it.
- Let the applicant choose :: The applicant can't choose the meaning.
W If the DDP has a question on what a rule means, it can approach SEBI.
S Regulation 7(4) :: it may approach the Board for appropriate instructions.
@FVC/FEE/117 | 2 | 1 | The slow payer
F Renewal fee = 20 days late ; FVCI = Holds Indian shares ; Wants = To sell some today
Q Can it sell?
+ No. The fee must be paid first
- Yes. Only new purchases are blocked :: Sales are blocked too.
- Yes, up to half :: No sale is allowed.
- Yes, if the custodian agrees :: The custodian must stop it.
W Until the renewal fee is paid, the FVCI can't buy or sell. An FVCI registered before the 2024 change is stopped only from buying.
S Regulation 9(4), proviso :: until the renewal fee is paid, the foreign venture capital investor shall not make any new investment or sell its existing investments
@FVC/FEE/118 | 3 | 1 | An older registration
F FVCI = Registered in 2015 ; Renewal fee = Unpaid, due last week ; Wants = To sell old shares
Q Does the late fee stop the sale?
+ No. Only new purchases are stopped
- Yes. Nothing can be bought or sold :: That is for those registered after the 2024 change.
- Yes, until SEBI approves it :: No approval is asked for.
- No, and it can buy as well :: It can't buy.
W For FVCIs registered before the 2024 change, an unpaid renewal fee stops new investment only.
S Regulation 9(4), second proviso :: who have been granted a certificate of registration before the notification of the … Regulations, 2024 shall not make any new investment
@FVC/FEE/119 | 2 | 0 | The cost of delay
F Renewal fee = ₹9,000 ; Paid = 60 days late ; Late fee = ₹500 a day
Q What late fee is due?
+ ₹15,000
- ₹30,000 :: The late fee is capped.
- ₹9,000 :: That is the renewal fee.
- ₹500 :: That is for one day.
W The late fee is ₹500 a day, up to a maximum of ₹15,000.
S Second Schedule, para 5 :: Rs. 15,000 in eligible foreign exchange equivalent
@FVC/FEE/120 | 3 | 1 | Gone quiet
F FVCI = Hasn't paid the renewal fee ; Investments in India = None ; DDP = Has had no reply
Q How is this treated?
+ As a request to surrender
- As a reason for a police report :: No such step is asked for.
- As a renewal without a fee :: A fee is needed to renew.
- As a five-year pause :: There is no pause.
W An FVCI with no investments that doesn't pay is treated as having asked to surrender. The DDP then processes it with SEBI's approval.
S Regulation 9(3) :: shall be deemed to have applied for surrender of its registration
@FVC/FEE/121 | 2 | 1 | Passing on the fees
F DDP = Granted a certificate on Monday, 5 October ; Registration fee = Collected ; Plan = Send it to SEBI at month end
Q Is the plan right?
+ No. It has five working days
- Yes. Month end is normal :: The limit is five working days.
- No. It has twenty-four hours :: The limit is five working days.
- Yes. It has three months :: The limit is five working days.
W The DDP sends the fee to SEBI within five working days of granting the certificate.
S Second Schedule, para 6(a) :: within five working days from the date of grant of certificate of registration
@FVC/FEE/122 | 3 | 0 | A development bank applies
F Applicant = The World Bank ; Tax status = Exempted by the Central Government ; Desk = Raises a fee bill
Q Should it pay the registration fee?
+ No. It is exempt
- Yes. Every FVCI pays :: Such agencies are exempt.
- Yes, but at half rate :: There is no half rate.
- No, but it pays renewal fees :: It is exempt from both.
W International aid agencies with tax immunity from the Central Government pay no registration or renewal fee.
S Second Schedule, para 4 :: shall be exempted from the payment of registration or renewal fees.
@FVC/FEE/123 | 3 | 1 | Ten years at a time
F FVCI = Registered as a trusted foreign investor (SWAGAT-FI) ; Desk = Asks for renewal after five years ; Client = Objects
Q Who is right?
+ The client. It pays every ten years
- The desk. All pay every five years :: This class has a longer cycle.
- The client. It never pays :: It pays, but less often.
- The desk. It pays every year :: Nobody pays yearly.
W Trusted foreign investors pay renewal fees for blocks of ten years, starting from the eleventh year.
S Regulation 9(2), proviso :: the renewal fees shall be paid for every block of ten years, from the beginning of the eleventh year
@FVC/INV/127 | 2 | 1 | Tell SEBI the plan
F FVCI = Newly registered ; Investment strategy = Kept private ; Reason = "It's commercially sensitive"
Q Can it keep the strategy from SEBI?
+ No. SEBI must be told
- Yes. It is the investor's business :: The rule asks for disclosure.
- Yes, until it has invested :: No such delay is given.
- No. It must be published :: It goes to SEBI, not the public.
W An FVCI must disclose its investment strategy to SEBI.
S Regulation 11(a) :: it shall disclose to the Board its investment strategy.
@FVC/INV/128 | 2 | 1 | How long will the fund live?
F FVCI = A fund with a planned end ; SEBI's form = Asks for its life ; Desk = Leaves it blank
Q Is that acceptable?
+ No. The fund's life must be given
- Yes. Funds can last for ever :: This one has a planned life, and it must be disclosed.
- Yes, if it is over ten years :: The length doesn't matter.
- No. Every fund must end in five years :: No length is fixed.
W An FVCI must disclose how long the fund's life cycle is.
S Regulation 11(d) :: it shall disclose the duration of life cycle of the fund
@FVC/CUS/132 | 2 | 1 | Reports to SEBI
F Custodian = Serves an FVCI ; SEBI = Expects regular reports ; Custodian = "The FVCI should send them"
Q Who sends the periodic reports?
+ The custodian
- Only the FVCI :: The rule gives this duty to the custodian.
- The designated bank :: The bank has no such duty here.
- Nobody. They aren't needed :: They are.
W The custodian monitors the FVCI's investments and sends SEBI periodic reports.
S Regulation 14(2)(b) :: furnishing of periodic reports to the Board
@FVC/DDP/133 | 2 | 1 | Account first, checks later
F Applicant = Wants a demat account today ; Money laundering checks = Not finished ; DDP = Under pressure
Q Can the DDP open the account?
+ No. The checks come first
- Yes, and finish them in a week :: They must be done before.
- Yes, if a global custodian asks :: The order of steps doesn't change.
- Yes, but block trading :: The account itself has to wait.
W The DDP opens the demat account only after the anti-money-laundering requirements are met.
S Regulation 15B(1)(a) :: open a dematerialised account for the applicant only after ensuring compliance with all the requirements under Prevention of Money Laundering Act, 2002
@FVC/DDP/134 | 3 | 1 | New owners behind the fund
F FVCI = Tells its DDP that its control has changed ; DDP = Files the letter ; Next step = None planned
Q What must the DDP do?
+ Check its eligibility again
- Nothing more :: A change in control needs a fresh look.
- Cancel the certificate :: Only SEBI can cancel.
- Ask for a new registration fee :: The rule asks for a re-check.
W When structure, ownership or control changes, the DDP must re-assess whether the FVCI is still eligible.
S Regulation 15B(1)(d) :: re-assess the eligibility of such foreign venture capital investor.
@FVC/DDP/135 | 2 | 1 | One team, two jobs
F DDP = Registers FVCIs ; Same team = Also sells them broking services ; Bonus = Paid on both
Q What is the concern?
+ A conflict of interest
- Nothing. It saves time :: The activities must be kept apart.
- The team needs an RBI licence :: That isn't the issue.
- FVCIs can't use brokers :: They can.
W The DDP must keep its registration work apart from its other business so that there is no conflict.
S Regulation 15B(3) :: shall maintain segregation of activities such that there is no conflict of interest
@FVC/OBL/137 | 1 | 0 | A tax number
F FVCI = Registered, ready to invest ; PAN = None ; Client = "We pay tax at home"
Q Does it need a PAN?
+ Yes. Every FVCI must get one
- No. It pays tax at home :: The rule asks for a PAN regardless.
- Only if it makes a profit :: The rule doesn't wait for a profit.
- Only if it stays over five years :: There is no such line.
W An FVCI must get a Permanent Account Number from the Income Tax Department.
S Regulation 15A(g) :: obtain a Permanent Account Number from the Income Tax Department
@FVC/OBL/138 | 2 | 1 | Know your own investors
F FVCI = A fund with 40 investors ; KYC on them = None ; It says = "The Indian custodian does KYC"
Q Is that right?
+ No. The FVCI must do its own
- Yes. The custodian does it all :: The FVCI checks its own investors.
- Yes, for under 50 investors :: The number doesn't matter.
- No. SEBI does it :: SEBI doesn't do KYC on them.
W The FVCI must do KYC on its own investors under its home country's rules.
S Regulation 15A(i) :: undertake necessary KYC on its shareholders/investors in accordance with the rules applicable to it
@FVC/OBL/139 | 2 | 1 | We found a mistake
F FVCI = Finds that its application had a wrong ownership figure ; Certificate = Already granted ; Idea = Say nothing
Q What must it do?
+ Tell SEBI and the DDP in writing
- Nothing. The certificate is issued :: Wrong information must still be reported.
- Correct it at the next renewal :: It shouldn't wait for that.
- Tell only its custodian :: SEBI and the DDP must know.
W If earlier information turns out false or misleading in a material way, the FVCI must tell SEBI and its DDP in writing.
S Regulation 15A(c) :: if any information or particulars previously submitted to the Board or designated depository participant are found to be false or misleading
@FVC/REC/140 | 2 | 1 | Where are the books?
F FVCI = Moves its records to a new office ; SEBI = Not told ; Desk = "The books themselves are fine"
Q Is anything missing?
+ Yes. SEBI must know the place
- No. Only the content matters :: The place must be told too.
- Yes. Books can't be moved :: They can, but SEBI must be told.
- No, if it is the same country :: The rule asks for the place in any case.
W An FVCI must tell SEBI in writing where its books and records are kept.
S Regulation 12(2) :: shall intimate to the Board, in writing, the place where the books, records and documents
@FVC/INS/141 | 2 | 1 | Why SEBI can walk in
F Investor complaint = About an FVCI ; SEBI = Wants to inspect its records ; FVCI = "You need a court order"
Q Is the FVCI right?
+ No. SEBI can inspect
- Yes. It is a foreign entity :: SEBI's power covers registered FVCIs.
- Yes, unless the DDP agrees :: The DDP's view isn't needed.
- No, but only once a year :: No such limit is set.
W SEBI can inspect an FVCI on its own, or after a complaint or information.
S Regulation 16 :: suo-moto or upon receipt of information or complaint, cause an inspection or investigation to be made
@FVC/INS/142 | 2 | 1 | Silence during an enquiry
F SEBI = Inspecting an FVCI ; FVCI = Refuses to hand over documents ; Certificate = Active
Q What can follow?
+ Its certificate can be suspended
- Nothing, until the enquiry ends :: Not cooperating is itself a ground.
- The DDP is fined instead :: The FVCI is answerable.
- Its investors lose their money :: The rule acts on the certificate.
W Not cooperating with a SEBI enquiry or inspection is a ground for suspending the certificate.
S Regulation 21(e) :: does not co-operate in any enquiry or inspection conducted by the Board
@FVC/INS/143 | 3 | 1 | What can SEBI order?
F Inspection report = Finds serious failings ; SEBI = Hears the FVCI first ; Question = Can it make the FVCI sell?
Q Can SEBI order that?
+ Yes. It can tell it to sell
- No. It can only issue a warning :: Its powers go further.
- No. Only a court can do that :: SEBI can direct it.
- Yes, and without hearing the FVCI :: It must get a chance to be heard.
W After hearing the FVCI, SEBI can order it to sell, stop investing for a time, or stay out of the market.
S Regulation 19(a) :: requiring the person concerned to dispose of the securities or disinvest
@FVC/INS/144 | 2 | 1 | Whom to appeal to
F SEBI = Passed an order against an FVCI ; FVCI = Thinks it is wrong ; Wants = To challenge it
Q Where can it appeal?
+ The Securities Appellate Tribunal
- Reserve Bank of India's head office :: RBI doesn't hear these appeals.
- Its designated depository participant :: The DDP can't overturn SEBI.
- The stock exchange's arbitration panel :: That is for trading disputes.
W Orders under these regulations can be appealed to the Securities Appellate Tribunal.
S Regulation 29 :: may prefer an appeal to the Securities Appellate Tribunal
@FVC/INS/145 | 2 | 0 | Fraud found
F FVCI = Found guilty of fraud ; Certificate = Active ; Question = The strongest step SEBI can take
Q What can SEBI do to the certificate?
+ Cancel it
- Only suspend it for a month :: Fraud is a ground to cancel.
- Only charge a late fee :: Late fees are for unpaid renewals.
- Nothing, as the investor is foreign :: It holds an Indian certificate.
W Fraud, or a conviction for an offence involving moral turpitude, is a ground for cancelling the certificate.
S Regulation 22(a) :: is guilty of fraud or has been convicted of an offence involving moral turpitude
"""
R = """
@FVC/SEC/146 | 1 | 0 | On the list?
F Company = Unlisted, makes milk products ; Buyer = Registered FVCI ; Question = Is the sector allowed?
Q Can the FVCI buy its shares?
+ Yes. Dairy is on RBI's list
- No. Only technology is allowed :: The list is wider than that.
- No. Food companies are barred :: Dairy is named.
- Yes. Every sector is allowed :: The list is limited, apart from start-ups.
W RBI's list for FVCIs includes biotechnology, software, dairy, poultry, bio-fuels and infrastructure.
S Annex 6, para 1.2 :: Dairy industry Poultry industry Production of bio-fuels
@FVC/SEC/147 | 2 | 0 | A big hall with rooms
F Company = Runs a hotel with a convention centre ; Seats = 2,000 ; Listed = No
Q Does it fit RBI's sector list?
+ No. It needs over 3,000 seats
- Yes. All hotels fit :: Only hotels with large convention centres do.
- Yes. Any convention centre fits :: The size matters.
- No. Hotels are never on the list :: Large ones with convention centres are.
W The list covers hotel-cum-convention centres with more than three thousand seats.
S Annex 6, para 1.2 :: Hotel-cum-convention centres with seating capacity of more than three thousand.
@FVC/SEC/149 | 3 | 2 | A start-up in a capped sector
F Start-up = In a sector with a 49 per cent foreign limit ; Buyer = FVCI, buying shares ; Desk = "Start-ups are free of caps"
Q Is the desk right?
+ No. The cap still applies
- Yes. FVCIs have no caps :: For shares, caps and entry routes apply.
- Yes, if it is under five years old :: Age doesn't lift the cap.
- No. FVCIs can't buy its shares :: They can, within the cap.
W When an FVCI buys shares of a start-up, sector caps, entry routes and conditions apply.
S Annex 6, para 1.3 :: if the investment is in equity instruments, then the sectoral caps, entry routes and attendant conditions shall apply.
@FVC/PRC/151 | 2 | 1 | Second-hand shares
F FVCI = Wants shares of an unlisted biotech company ; Seller = A founder, not the company ; Desk = "FVCIs buy only from the company"
Q Is the desk right?
+ No. It can buy from any holder
- Yes. Only new shares are allowed :: Existing holders can sell to it.
- Yes, unless the founder is abroad :: Where the founder lives doesn't matter.
- No, but only from other FVCIs :: Any holder can sell.
W An FVCI can buy from the company itself or from anyone who holds the securities.
S Annex 6, para 1.6 :: either from the issuer of these securities/ instruments or from any person holding these securities/ instruments.
@FVC/PAY/152 | 2 | 1 | One account, one use
F FVCI = Has a foreign currency account for its investments ; Wants = To pay its Mumbai office rent from it ; Balance = Large
Q Can it use that account?
+ No. It is only for these deals
- Yes. It is the FVCI's money :: The account has a limited use.
- Yes, for small sums :: The amount doesn't matter.
- No. FVCIs can't have accounts :: They can have this one.
W The FVCI's foreign currency account can be used only for its FVCI transactions.
S Annex 6, para 2.2 :: shall be used only and exclusively for transactions under this annex.
@FVC/PAY/153 | 2 | 1 | Where can the sale money go?
F FVCI = Sold its shares ; Tax = Paid ; Wants = To keep the money in its special rupee account
Q Is that allowed?
+ Yes. That or send it abroad
- No. It must leave India at once :: It may stay in the FVCI's accounts.
- No. It goes to an NRO account :: That is for NRIs who can't repatriate.
- Yes, but for thirty days only :: No such time is set.
W After tax, sale money can go abroad or into the FVCI's foreign currency or special non-resident rupee account.
S Annex 6, para 3.1 :: may be remitted outside India or may be credited to the foreign currency account or SNRR account of the FVCI.
@FVC/UNT/154 | 2 | 0 | Through a local fund
F FVCI = Wants units of a Category I AIF ; Desk = "FVCIs can only buy shares" ; Fund = Registered
Q Is the desk right?
+ No. It can buy those units
- Yes. Units aren't allowed :: Units of venture funds and Category I AIFs are.
- Yes, unless the fund is listed :: Listing isn't needed.
- No. It can buy units of any fund :: RBI's list names venture funds and Category I AIFs.
W An FVCI can buy units of a venture capital fund or a Category I AIF, or of their schemes.
S Annex 6, para 1.4 :: can acquire units of a Venture Capital Fund (VCF) or of a Category I Alternative Investment Fund (Cat-I AIF)
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = (P(T, "FVC", "SEBI (Foreign Venture Capital Investor) Regulations, 2000, ", "FVCI Regs 2000, ", "CADBBDACACDBDBCA")
       + P(R, "FVC", "RBI Master Direction on Foreign Investment in India (updated to 15 June 2026), ", "RBI Foreign Investment MD, ", "DBCACDBAB"))
