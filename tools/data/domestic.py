"""Domestic custody track (chapter CUS): 44 cases, December 2026.
Every q1 is verbatim from the source named beside it, with amendment-footnote markers removed.
tools/check_quotes.py compares them with the SEBI PDFs. Merge into questions.json with tools/add_cases.py."""
CR="SEBI (Custodian) Regulations, 1996, "
GC="SEBI circular 4 Mar 2026 (Guidelines for Custodians), HO/19/(1)2025-AFD-FPICELL/I/5928/2026, "
MF="SEBI (Mutual Funds) Regulations, 2026, "
AI="SEBI (Alternative Investment Funds) Regulations, 2012, "
PM="SEBI (Portfolio Managers) Regulations, 2020, "
CASES=[]
def c(ref,d,title,facts,q,opts,ans,why,no,src,clause,quote,key=None):
    no=list(no); no.insert(ans,None)
    short={CR:"Custodian Regs 1996, ",GC:"SEBI circular 4 Mar 2026, ",MF:"MF Regs 2026, ",AI:"AIF Regs 2012, ",PM:"PMS Regs 2020, "}[src]
    x=dict(d=d,ref=ref,title=title,facts=[list(f) for f in facts],q=q,opts=opts,ans=ans,why=why,no=no,cite=short+clause.replace("Regulation","Reg"),
           ch="CUS",status="live",q1s=src+clause,q1=quote,q2s="",q2="",as_of="Dec 2026")
    if key is not None:x["key"]=key
    CASES.append(x)

# ---- registration and capital ----
c("DOM/CAP/801",1,"Not quite enough capital",[("Applicant","Banyan Custody Ltd, a new applicant"),("Net worth","₹60 crore"),("Systems","Vaults, staff and manuals all in place")],
  "Does it meet the capital requirement?",["Yes. The minimum is ₹50 crore for new applicants","No. It needs at least ₹75 crore","Yes, because its systems are in place","No. It needs at least ₹100 crore"],1,
  "The minimum net worth for a custodian is ₹75 crore. It was raised from ₹50 crore with effect from 24 March 2026.",
  ["₹50 crore was the old figure, before the change took effect in March 2026.","Infrastructure is a separate test. It doesn't make up for a capital shortfall.","The regulation asks for ₹75 crore, not ₹100 crore."],
  CR,"Regulation 7(1)","The capital requirement referred to in clause (a) of sub-regulation (1) of regulation 6 shall be a net worth of a minimum of rupees seventy-five crores.",1)
c("DOM/CAP/802",2,"The older licence",[("Custodian","Neem Trust Services, registered long before the 2025 amendment"),("Net worth","₹55 crore"),("Worry","The minimum is now ₹75 crore")],
  "What must Neem do?",["Stop taking clients until it reaches ₹75 crore","Nothing. Older licences keep the ₹50 crore minimum","Raise it to ₹75 crore within one year of the change","Raise it to ₹75 crore within three years"],3,
  "Custodians registered before the 2025 amendment commenced get three years from that commencement to reach ₹75 crore.",
  ["The proviso gives time to catch up. It doesn't freeze the business.","There is no permanent exemption for older licences, only a transition period.","One year appears elsewhere in Regulation 7, for custodians approved under 1990s rules. This proviso gives three."],
  CR,"Regulation 7(1), second proviso","Provided further that a custodian, who was granted a certificate of registration prior to the commencement of the Securities and Exchange Board of India (Custodian) (Amendment) Regulations, 2025, shall, within three years from such commencement, raise its net worth to not less than seventy-five crore rupees",0)
c("DOM/CAP/803",3,"One pot of capital, two licences",[("Applicant","Peepal Financial, applying to be a custodian"),("Net worth","₹120 crore in total"),("Other SEBI activity","Its own rules require ₹60 crore")],
  "Is ₹120 crore enough for both?",["No. Met separately, it needs ₹135 crore","Yes. ₹120 crore is above the higher of the two figures","Yes. Only the custodian figure counts","No. A custodian can't hold a second SEBI registration"],0,
  "The custodian must meet its net worth requirement separately and independently of the capital needed for each other activity. ₹75 crore plus ₹60 crore is ₹135 crore, so ₹120 crore falls short.",
  ["Taking the higher figure would count the same rupees twice. The proviso says separately and independently.","The other activity's own requirement still applies alongside this one.","Regulation 9(f) lets a custodian carry on other financial services. The issue here is capital."],
  CR,"Regulation 7(1), first proviso","Provided that the custodian shall fulfill the net worth requirements under these regulations, separately and independently, of the capital adequacy requirements, if any, for each activity undertaken by it under the relevant regulations.",2)
c("DOM/REG/804",1,"The partnership that wanted a licence",[("Applicant","Gulmohar & Co, a partnership firm"),("Capital","₹90 crore"),("Experience","Twenty years in securities operations")],
  "Will SEBI consider the application?",["Yes, because it has more than ₹75 crore of capital","Yes, if every partner is fit and proper","No. The applicant must be a body corporate","No. Only banks can be custodians"],2,
  "SEBI doesn't consider an application unless the applicant is a body corporate. A partnership firm doesn't qualify, whatever its capital.",
  ["Capital matters only once the applicant is the right kind of entity.","Fit and proper status is a further test. It doesn't change the entity type.","Form A lists foreign banks, domestic banks, financial institutions and others, so it isn't limited to banks."],
  CR,"Regulation 6(2)","Notwithstanding anything contained in sub-regulation (1) the Board shall not consider an application made under regulation 3 unless the applicant is a body corporate.",0)
c("DOM/REG/805",2,"A gap in the form",[("Applicant","Ashoka Custody Ltd"),("Problem","Its Form A is incomplete"),("SEBI's next step","To be decided")],
  "What must happen before SEBI rejects it?",["Nothing. Incomplete forms are rejected as soon as they arrive","SEBI must give it a chance to remove the objection","SEBI must hold a public hearing","The applicant must pay the fee again"],1,
  "An incomplete application is to be rejected, but only after the applicant has had an opportunity to remove the objection within the time SEBI specifies.",
  ["The proviso to Regulation 4 requires an opportunity to fix the problem first.","Regulation 4 asks for a chance to remove the objection, not a public hearing.","Regulation 4 says nothing about a second fee."],
  CR,"Regulation 4, proviso","Provided that, before rejecting any such application, the Board shall give the applicant an opportunity to remove the objection, within such time as may be specified by the Board.",1)
c("DOM/REG/806",2,"The renewal that never comes",[("Custodian","Registered four years ago"),("Conduct","No action against it"),("Desk note","\"Renew the certificate every three years\"")],
  "Is the desk note right?",["Yes. Certificates last three years","Yes, but the renewal period is now five years","No. Renewal is every ten years","No. It stays valid unless suspended or cancelled"],3,
  "A custodian's certificate has no fixed expiry. It is valid unless SEBI suspends or cancels it. The old three-year validity and renewal rules are gone.",
  ["Three years was the old rule. It has been replaced.","There is no five-year period for the certificate. Five years is the record-keeping period.","No renewal cycle applies at all."],
  CR,"Regulation 9A","Every certificate granted under sub-regulation (3) of regulation 8, shall be valid unless it is suspended or cancelled by the Board.",2)
c("DOM/REG/807",2,"A new owner for the custodian",[("Custodian","Unlisted company, registered with SEBI"),("Deal","An investor is buying a controlling stake"),("Plan","Tell SEBI after closing")],
  "Is the plan acceptable?",["No. SEBI's prior approval is needed","Yes, if SEBI is told within 15 days","Yes, because the company is unlisted","No. Control of a custodian can never change"],0,
  "Prior approval of SEBI for a change in control is a condition of the certificate. Telling SEBI afterwards isn't enough.",
  ["The condition is prior approval, so a later notice doesn't meet it.","The definition of change in control covers unlisted companies too, using the Companies Act meaning of control.","Control can change. It needs SEBI's approval first."],
  CR,"Regulation 9(aa)","it shall obtain prior approval of the Board in case of change in control in such manner as specified by the Board;",2)
c("DOM/REG/808",3,"Rejected, and running out of time",[("Applicant","Kadamba Ltd, application rejected"),("Letter received","1 June"),("Today","25 June")],
  "Can Kadamba still ask SEBI to reconsider?",["No. The decision is final","No. It had only 15 days","Yes. It has 30 days from the letter","Yes. It has 90 days from receiving the letter"],2,
  "An aggrieved applicant can apply to SEBI for reconsideration within 30 days of receiving the communication. 25 June is day 24.",
  ["Regulation 10(3) expressly allows an application for reconsideration.","The period is 30 days, not 15.","The outcome is right for today, but the window is 30 days, so waiting would lose it."],
  CR,"Regulation 10(3)","may, within a period of thirty days from the date of receipt of communication under sub-regulation (2), apply to the Board for re-consideration of its decision.",1)
# ---- client assets ----
c("DOM/AGR/811",1,"Start now, sign later",[("Client","A new insurance company client"),("Custodian","Ready to accept its securities today"),("Agreement","Not signed yet")],
  "Can the custodian begin custody first?",["Yes, if the client confirms the terms by email","No. It must have an agreement with the client","Yes, for up to 30 days","No, unless SEBI approves the client"],1,
  "Every custodian must enter into an agreement with each client it acts for. The agreement covers when securities and money are accepted or released, among other things.",
  ["An email isn't the agreement the regulation describes, with its list of required matters.","There is no 30-day grace period in the regulation.","SEBI doesn't approve a custodian's individual clients."],
  CR,"Regulation 17","Every custodian shall enter into an agreement with each client on whose behalf it is acting as custodian and every such agreement shall provide for the following matters",2)
c("DOM/ACC/812",1,"Two clients, one account",[("Client A","A pension fund"),("Client B","An insurance company"),("Proposal","Hold both in one pooled custody account to save effort")],
  "Is the proposal allowed?",["Yes, if internal records tell the two clients apart","Yes, if both clients agree","No, unless the clients are in the same group","No. Each client needs a separate account"],3,
  "The custodian must open a separate custody account in each client's name, and must not mix one client's assets with another's.",
  ["Internal records don't cure mixing. The regulation requires separate accounts.","The rule has no exception for client consent.","The rule has no exception for group companies."],
  CR,"Regulation 16","Every custodian shall open a separate custody account for each client, in the name of the client whose securities are in its custody and the assets of one client shall not be mixed with those of another client.",2)
c("DOM/DEL/814",2,"Gold in someone else's vault",[("Client","A mutual fund with a gold ETF scheme"),("Vault company","Not a SEBI-registered custodian"),("Job","Physical safekeeping of the gold only")],
  "If the gold goes missing, who answers to the mutual fund?",["The vault company only","The custodian","The mutual fund's trustees","SEBI"],1,
  "A custodian may use a non-custodian for physical safekeeping of gold, but it stays responsible to its client in all respects, including the associated risks.",
  ["The vault company may owe the custodian, but the custodian remains responsible to the client.","The trustees are on the client's side. The duty here is the custodian's.","SEBI regulates custodians. It doesn't guarantee their clients' assets."],
  CR,"Regulation 15, proviso (a)","the custodian shall remain responsible in all respects to its client for safekeeping of the goods or gold or silver kept with such other person, including any associated risks;",1)
c("DOM/DEL/815",2,"Handing the whole job over",[("Custodian","Wants to exit securities custody work quietly"),("Delegate","A back-office firm, not a custodian"),("Scope","All custody functions for equity clients")],
  "Can it delegate these functions?",["No. It can delegate only to another custodian","Yes, if it stays responsible to clients","Yes, with 10 days' notice to SEBI","No. Custody functions can't go to anyone else"],0,
  "A custodian can't assign or delegate its functions to anyone who isn't a custodian. The exception for non-custodians covers only physical safekeeping of goods, gold or silver.",
  ["Staying responsible is a condition of the gold, silver and goods exception. It doesn't extend to equity custody.","No notice period makes this delegation valid.","Delegation to another custodian is allowed."],
  CR,"Regulation 15","No custodian shall assign or delegate its functions as a custodian to any other person unless such person is a custodian",1)
c("DOM/DEL/816",3,"Where are the gold registers?",[("Gold","Held by a vault company for a gold ETF client"),("Registers","Kept at the vault company's office"),("SEBI","Asks the custodian for them")],
  "What must the custodian do?",["Send SEBI to the vault company's office","Nothing. The vault company answers for the records it keeps","Make them available at the custodian's own premises","Move the gold back to its own vault first"],2,
  "Records for gold kept with another person must be at the custodian's premises. If they aren't kept there, they must be made available there when SEBI requires.",
  ["The records come to the custodian's premises. SEBI isn't sent elsewhere.","The custodian keeps its duties to the client and the records condition is placed on the custodian.","The condition is about records. The gold can stay where it is."],
  CR,"Regulation 15, proviso (b)","so kept with the other person shall be maintained in the premises of the custodian or if they are not so maintained, they shall be made available therein, if so required by the Board;",1)
c("DOM/SIL/817",3,"The silver ETF mandate",[("Custodian","Registered since 2010, already holds gold for a fund"),("New mandate","Silver for a mutual fund's silver ETF"),("Approval","None sought for silver")],
  "Can it accept the silver?",["Yes. Gold approval covers silver","Yes. Its registration covers all assets a fund can hold","No. Only banks can hold silver","No. It needs SEBI's prior approval for silver"],3,
  "A custodian that was already registered when the 2022 amendment began can provide silver custody to a mutual fund only after SEBI's prior approval.",
  ["Gold and silver have separate prior-approval clauses, in Regulations 8(4) and 8(7).","The regulation adds a specific approval step for silver held by mutual funds.","The regulation doesn't limit silver custody to banks."],
  CR,"Regulation 8(7)","may provide custodial services in respect of silver or silver related instruments held by a mutual fund only after taking prior approval of the Board.",1)
# ---- records, inspection, conduct ----
c("DOM/REC/821",1,"Clearing out old files",[("Records","Client instruction files"),("Age","Three years"),("Plan","Destroy them to free space")],
  "Can the custodian destroy them now?",["No. It must keep them for five years or more","Yes. Three years is enough for client instructions","Yes, if they have been scanned","No. They must be kept for ten years"],0,
  "Custody records, including records of client instructions, must be preserved for at least five years.",
  ["The minimum is five years.","The regulation sets a minimum period. Being three years old, these are still inside it.","Regulation 19(3) says five years, though other laws may require longer."],
  CR,"Regulation 19(3)","Every custodian shall preserve the records and documents maintained under sub-regulation (1) for a minimum period of five years.",1)
c("DOM/REC/822",2,"The records moved house",[("Custodian","Moves client ledgers to a new site"),("Quality","The new site is secure"),("SEBI","Hasn't been told where they are")],
  "What has been missed?",["A client vote on the move","Nothing, because the site is secure","Telling SEBI where the records are","A fresh certificate for the new site"],2,
  "The custodian must intimate to SEBI the place where its required records and documents are maintained.",
  ["The regulation doesn't ask for client votes.","Security is a separate duty. SEBI still has to know the place.","The certificate isn't tied to each records site."],
  CR,"Regulation 19(2)","Every custodian shall intimate to the Board the place where the records and documents under sub-regulation (1) are maintained.",2)
c("DOM/INS/823",2,"The expert's report",[("Annual inspection","Done by an outside expert"),("Date of inspection","10 April"),("Report","Still sitting with the custodian on 20 June")],
  "By when must the report reach SEBI?",["Within one month of the inspection","Within three months of the inspection","By the end of the financial year","Only if SEBI asks for it"],1,
  "The custodian must have its control mechanisms inspected by an expert every year, and send the report to SEBI within three months of the inspection. Here that means by 10 July.",
  ["The period is three months, so it still has time.","The deadline runs from the inspection date, not the financial year.","Forwarding the report is automatic. SEBI doesn't have to ask."],
  CR,"Regulation 14(2)","shall cause to be inspected annually the mechanism referred to in sub-regulation (1) by an expert and forward the inspection report to the Board within three months from the date of inspection.",1)
c("DOM/INS/824",2,"Knock on the door",[("SEBI","Plans a routine inspection of the custodian's books"),("Urgency","None. No special order made"),("Notice given","Five days")],
  "Is five days' notice enough?",["Yes. No notice is ever needed","Yes. Three days is the minimum for a routine visit","No. It must be at least 30 days","No. It must be at least ten days"],3,
  "Before ordering an inspection SEBI gives at least ten days' notice. It can skip notice only through a written order made in the investors' interest, and there is none here.",
  ["Skipping notice needs an order in writing, in the interest of investors.","The minimum is ten days.","Thirty days is the time for a reconsideration request, not for inspection notice."],
  CR,"Regulation 22(1)","Before ordering an inspection under regulation 21 the Board shall give not less than ten days notice",1)
c("DOM/INS/825",3,"No warning at all",[("SEBI","Fears client assets are at risk"),("Order","Written, in the interest of investors, directing no notice"),("Custodian","Refuses entry, citing the ten-day rule")],
  "Who is right?",["SEBI. Its written order is enough","The custodian. Ten days' notice is always required","SEBI, but only the next working day","The custodian, unless a client complained"],0,
  "SEBI can direct an inspection without notice if it is satisfied that the investors' interest requires it, by an order in writing. The custodian must then cooperate.",
  ["The ten-day rule has an express exception for the investors' interest.","The regulation has no next-day rule.","A client complaint isn't a condition for this power."],
  CR,"Regulation 22(2)","where the Board is satisfied that in the interest of the investors no such notice should be given, it may by an order in writing direct that the inspection of the affairs of the custodian be taken up without such notice.",1)
c("DOM/CMP/826",1,"The compliance officer's dilemma",[("Finding","A breach of SEBI's rules on the custody desk"),("CEO","Asks for time to fix it quietly"),("Compliance officer","Unsure whether to report")],
  "What must the compliance officer do?",["Wait for the CEO's approval","Give the CEO a month, then report it to SEBI","Report it to SEBI at once, independently","Tell the affected clients only"],2,
  "The compliance officer must report any non-compliance they observe to SEBI, immediately and independently. The CEO's view doesn't change that.",
  ["Independently means without needing management's approval.","The report has to go at once. Giving management a month isn't immediate.","The duty is to report to SEBI."],
  CR,"Regulation 19A(2)","The compliance officer shall immediately and independently report to the Board any non-compliance observed by him.",1)
c("DOM/COD/827",3,"A stock tip on television",[("Speaker","An employee of a custodian"),("Setting","Recommends a share on a live TV show"),("Disclosed","Only the employee's own holding")],
  "What else had to be disclosed?",["Nothing. The speaker's own holdings are enough","The holdings of family and employer","The names of clients holding the share","The custodian's total assets under custody"],1,
  "When an employee gives such advice in public media, they must disclose their own interest and that of their dependent family members and employer, including long or short positions.",
  ["The code goes beyond the speaker's own position.","Naming clients would breach the duty of confidentiality in the same code.","Assets under custody aren't part of this disclosure."],
  CR,"Third Schedule, clause 11(b)","he shall also disclose the interest of his dependent family members and employer including their long or short position in the said security, while rendering such advice.",2)
c("DOM/COD/828",1,"Dividends in the drawer",[("Collected","Dividends on a client's shares"),("Paid to client","Not yet, three weeks later"),("Reason","Desk is waiting for month-end")],
  "Is waiting for month-end acceptable?",["Yes, month-end is the standard payment cycle","Yes, if interest is added","No, unless the client is a mutual fund","No. Income must be passed on promptly"],3,
  "The code of conduct requires a custodian to be prompt in distributing dividends, interest and similar income collected for clients. Internal convenience isn't a reason to hold it.",
  ["The code asks for promptness, not a month-end cycle.","Adding interest doesn't remove the duty to be prompt.","The duty covers all clients."],
  CR,"Third Schedule, clause 2","shall be prompt in distributing dividends, interest or any such accruals of income received or collected by him on behalf of his clients on the securities held in custody.",1)
# ---- March 2026 guidelines ----
c("DOM/SEG/831",3,"Shared staff, separate rules",[("Custodian","Also runs another financial service"),("Plan","The same operations team serves both"),("Controls","Chinese walls and need-to-know access are in place")],
  "Is sharing the team allowed?",["Yes, with conflict-of-interest controls","No. Custody staff can never do any other work","Yes, with no conditions","No, unless every client consents"],0,
  "The March 2026 guidelines let a custodian share manpower, infrastructure and systems with its other financial services, provided it has controls such as Chinese walls and need-to-know access.",
  ["That was the old position. The strict staff separation in Regulation 13 no longer applies, subject to SEBI's conditions.","The permission comes with conditions on conflicts of interest.","Client consent isn't the condition SEBI has set here."],
  GC,"para 2.2","a Custodian may share manpower resources, infrastructure and systems across other financial services activities undertaken by it, subject to the following conditions:",2)
c("DOM/SEG/832",2,"Regulated here, unregulated there",[("Custodian","Not a bank or a bank group company"),("Services","Some regulated by SEBI, some outside its purview"),("Set-up","One business unit runs everything")],
  "What does SEBI require?",["Drop the services that fall outside SEBI's purview","Separate companies for each service","Separate units with separate accounts","Nothing, if clients are told"],2,
  "A custodian outside a banking group must run SEBI-regulated and other financial services through separate strategic business units, with separate accounts kept at arm's length.",
  ["The services can continue, in separate units.","Separate units are required, not separate companies.","Telling clients is an additional duty for unregulated services. It doesn't replace separation."],
  GC,"para 2.1.2","shall undertake financial services activities falling under the purview of SEBI and those outside the purview of SEBI through separate Strategic Business Units (SBU) respectively.",2)
c("DOM/SEG/833",3,"Counting the business unit's books",[("Custodian","Not a bank or a bank group company"),("Net worth","₹90 crore, including ₹25 crore in its SBU's books"),("Minimum","₹75 crore")],
  "Does it meet the minimum?",["Yes. ₹90 crore is comfortably above ₹75 crore","No. Excluding the SBU leaves ₹65 crore","Yes, if the SBU is profitable","No. An SBU disqualifies it"],1,
  "The custodian's net worth test must be met after excluding the books of the SBU. ₹90 crore less ₹25 crore is ₹65 crore, which is below ₹75 crore.",
  ["That figure includes the SBU's books, which must be left out.","Profitability doesn't matter. The books are excluded either way.","Having an SBU is allowed. The problem is the shortfall."],
  GC,"para 2.1.2(ii)","Net worth criteria for Custodian shall be satisfied after excluding the books of the SBU.",1)
c("DOM/SEG/834",2,"No SEBI safety net",[("Custodian","Not a bank or a bank group company"),("Service","A financial service no regulator covers"),("Told to client","That the service is unregulated")],
  "What else must it get from the client?",["A signed agreement to pay a higher fee","A power of attorney over its account","A fresh set of identity documents","An acknowledgement of no SEBI recourse"],3,
  "Disclosure alone isn't enough. The client must also acknowledge that it has no recourse to SEBI for grievances about the unregulated service.",
  ["Fees aren't part of this safeguard.","No power of attorney is needed for this purpose.","Identity documents are a separate matter."],
  GC,"para 2.1.3","shall obtain an acknowledgement from the client that no recourse is available to them with SEBI for their grievances related to the services obtained by them with respect to such unregulated activities of the Custodian.",1)
c("DOM/SEG/835",3,"The bank's custody arm",[("Custodian","A scheduled commercial bank"),("Services","SEBI-regulated and other financial services"),("Consultant","Says SEBI's March 2026 circular requires separate SBUs")],
  "Does the SBU requirement apply to the bank?",["Yes, to every custodian","Yes, but only from 2029","No. Banks are outside it","No, unless it has over 100 clients"],2,
  "The SBU requirement is for custodians other than a bank or a subsidiary, associate or joint venture of a bank. A bank custodian is outside it.",
  ["The paragraph carves out banks and their group companies.","2029 is the deadline for the disaster recovery site, a different rule.","There is no client-count test."],
  GC,"para 2.1.2","Custodian (except which is a Bank or a subsidiary / associate / joint venture of a Bank) shall undertake financial services activities falling under the purview of SEBI and those outside the purview of SEBI through separate Strategic Business Units (SBU) respectively.",0)
c("DOM/VLT/836",1,"A vault with nothing in it",[("Custodian","Holds only demat securities"),("Physical securities","None"),("Auditor","Asks to see the vault")],
  "Does it need a vault?",["No, because it holds no physical securities","Yes, every custodian needs one","Yes, but a small safe will do","No, provided it can rent one at short notice"],0,
  "Since March 2026, a custodian that holds no physical securities doesn't need a vault.",
  ["That was the position under the earlier vault chapter, which has been replaced.","No vault or safe is needed when there are no physical securities.","Renting isn't the test. Whether it holds physical securities is."],
  GC,"para 4.2.1","If the Custodian is not holding any physical securities, there shall be no requirement of vaults.",1)
c("DOM/OUT/837",2,"Compliance for hire",[("Custodian","Wants to cut costs"),("Vendor","A consulting firm"),("Function to outsource","Compliance")],
  "Can the custodian outsource it?",["Yes, with the approval of its board of directors","No. Compliance can't be outsourced","Yes, if the vendor is SEBI-registered","No, unless clients agree"],1,
  "Registered intermediaries, custodians included, can outsource non-core activities. They can't outsource core business activities or compliance functions.",
  ["Board approval doesn't lift the bar on outsourcing compliance.","The vendor's status doesn't matter. The function itself can't go out.","Client agreement doesn't lift the bar either."],
  GC,"para 3.1","The Intermediaries, however, cannot outsource their core business activities and compliance functions.",2)
c("DOM/RSK/841",2,"How much load is enough?",[("Average load last year","50,000 transactions"),("System capacity","55,000 transactions"),("Status","No outages so far")],
  "Is the capacity enough?",["Yes. It is above last year's average","Yes, because there were no outages","No. It needs at least 1,00,000","No. It needs at least 60,000"],3,
  "Critical custody systems must handle 1.2 times the previous year's average load. 1.2 x 50,000 is 60,000, so 55,000 falls short.",
  ["Being above average isn't enough. The multiple is 1.2.","A clean record doesn't replace the capacity requirement.","That would be twice the average. The rule is 1.2 times."],
  GC,"para 5.3.2","maintain adequate capacity of critical custody system to ensure ability to process 1.2 times the average transaction load encountered during the preceding year",1)
c("DOM/BCP/842",2,"The yearly fire drill",[("Disaster recovery site","Ready"),("Last drill","A two-hour test on a Sunday"),("Operations tested","Only one of the critical systems")],
  "Does that drill meet the guidelines?",["No. It must cover a full working day","Yes. Any test done once a year is enough","Yes. Weekend tests are preferred","No. Drills must be monthly"],0,
  "The drill must run all critical operations from the disaster recovery site for at least one working day in a year. A short Sunday test of one system doesn't do that.",
  ["The guidelines say what the yearly drill must include.","The rule asks for a working day.","The minimum is one working day a year, not monthly."],
  GC,"para 5.5.6","DR drills shall include running all critical operations from DRS for at least 1 working day in a year.",1)
c("DOM/BCP/843",3,"Too close for comfort",[("Primary data centre","Mumbai"),("Recovery site","180 km away, in the same seismic zone"),("Build","Ordinary, same standard as the primary")],
  "What is wrong with the recovery site?",["Nothing. 100 km is enough","It must be in another country","It is under 250 km away and built to the same standard","It must be in the same city so that data syncs faster"],2,
  "The recovery site should preferably be in a different seismic zone. If that isn't possible, it must be at least 250 km away or built to the resilience of a higher seismic zone. This one meets none of these.",
  ["The distance test is 250 km.","The guidelines ask for separation, not a foreign location.","The same city would expose both sites to the same disaster."],
  GC,"para 5.5.4","shall be separated from each other by a distance of at least 250 kilometers, or the DRS shall be designed and constructed to meet the resilience requirements of a higher seismic zone vis-a-vis the PDC",1)
c("DOM/BCP/844",3,"Two deadlines, one missed",[("Date","15 December 2026"),("Wind-down framework","Not in place"),("Compliant recovery site","Still being built")],
  "Which deadline has the custodian missed?",["Both","The wind-down framework only","The recovery site only","Neither"],1,
  "The wind-down framework was due by 23 September 2026, so it is late. The recovery site has until 23 March 2029.",
  ["The recovery site has a longer deadline, 23 March 2029.","It is the other way round: the recovery site is the one with time left.","The wind-down date passed in September 2026."],
  GC,"para 7.1","The framework for orderly wind down, in terms of provisions of Para 5.4.1 of this Circular, shall be put in place on or before September 23, 2026.",0)
c("DOM/RPT/845",2,"The report nobody reads",[("Report","ISIN-wise assets of FPI clients, every fortnight, to SEBI"),("Date","June 2026"),("New joiner","Asks whether it is still due")],
  "Is this report still required?",["Yes, every fortnight","Yes, but monthly now","No, unless FPI assets exceed ₹1,000 crore","No. SEBI has discontinued it"],3,
  "SEBI discontinued this report from March 2026, because custodians already give the data to NSDL and CDSL.",
  ["It was discontinued with effect from 24 March 2026.","It wasn't moved to a monthly cycle. It was stopped.","There is no asset threshold."],
  GC,"para 6.2","it has been decided that the following reports to SEBI shall be discontinued: - 6.2.1. Report on fortnightly basis to submit ISIN wise AUC details of FPIs",0)
# ---- fees ----
c("DOM/FEE/846",2,"The small custodian's fee",[("Month","November 2026"),("Assets under custody","₹5,000 crore"),("0.0000416% of that","₹20,800")],
  "What is the monthly fee?",["₹20,800","₹10,00,000","₹85,000","₹1,05,800"],2,
  "The monthly fee is ₹85,000 or 0.0000416% of assets under custody, whichever is higher. ₹85,000 is higher than ₹20,800.",
  ["That is the percentage figure, but the higher of the two applies.","₹10 lakh was the minimum under the old annual fee, before 1 October 2026.","The two are compared, not added."],
  CR,"Second Schedule, Part A (iii)","Monthly fee Rs.85,000 or 0.0000416 per cent of the \"assets under custody\" of the custodian, whichever is higher.",2)
c("DOM/FEE/847",3,"The large custodian's fee",[("Month","November 2026"),("Assets under custody","₹10,00,000 crore"),("Rate","0.0000416% a month")],
  "What is the monthly fee?",["₹41.6 lakh","₹85,000","₹4.16 lakh","₹4.16 crore"],0,
  "₹10,00,000 crore is 10 trillion rupees. 0.0000416% of that is ₹41.6 lakh, which is higher than the ₹85,000 minimum.",
  ["₹85,000 applies only when the percentage gives less.","This is ten times too low.","This is ten times too high."],
  CR,"Second Schedule, Part A (iii)","Monthly fee Rs.85,000 or 0.0000416 per cent of the \"assets under custody\" of the custodian, whichever is higher.",1)
c("DOM/FEE/848",1,"When is the fee due?",[("Fee","SEBI's monthly fee for custodians"),("Month","November 2026, now complete"),("Finance team","Wants the last safe date")],
  "By when must it be paid?",["31 March 2027","15 December 2026","30 November 2026","31 December 2026"],1,
  "Since 1 October 2026 the fee is monthly and is payable within 15 days of completion of the month.",
  ["Year-end payment belongs to the old annual fee.","The fee is payable after the month is complete.","The window is 15 days, not a full month."],
  CR,"Second Schedule, Part B, II(1)","the monthly fee shall be payable with reference to each month, within 15 days of completion of the month.",1)
# ---- the client side: mutual funds, AIFs, portfolio managers ----
c("DOM/MFC/851",1,"Who picks the custodian?",[("Client","A new mutual fund"),("In place","Sponsor, trustees and AMC"),("Missing","A custodian")],
  "Who appoints the custodian?",["The AMC","The sponsor","SEBI","The trustees"],3,
  "The trustees appoint the custodian for a mutual fund and enter into the custodian agreement.",
  ["The AMC runs the schemes. The trustees make this appointment.","The sponsor sets up the fund but doesn't make this appointment.","SEBI is told of the appointment. It doesn't make it."],
  MF,"Regulation 13(1)","The trustees shall appoint a custodian for the mutual fund and enter into a custodian agreement")
c("DOM/MFC/852",2,"Telling SEBI about the appointment",[("Custodian appointed","1 July"),("Agreement","Signed the same day"),("SEBI told","Not yet, on 10 July")],
  "Is the mutual fund late?",["No. It has 15 calendar days","Yes. It had 7 days","Yes. SEBI must be told first","No. It has 30 days"],0,
  "SEBI must be told within fifteen calendar days of the appointment. 10 July is within that period.",
  ["The period is fifteen calendar days.","The rule asks for intimation after the appointment, not before it.","The answer for today is right, but the limit is fifteen days, not thirty."],
  MF,"Regulation 13(1)","send intimation to the Board within fifteen calendar days of such appointment.",0)
c("DOM/MFC/853",3,"A friendly boardroom",[("Mutual fund sponsor","Champa Financial"),("Custodian's board","Ten directors, five representing Champa"),("Champa's stake in the custodian","None")],
  "Can it be the fund's custodian?",["Yes. Champa owns no shares in it","Yes, if both sign an undertaking","No. Half its directors represent the sponsor","No. A custodian can't have even one sponsor director"],2,
  "A custodian can't be appointed if 50% or more of its directors represent the interest of the fund's sponsor or its associates. Five out of ten is exactly 50%.",
  ["The board test stands on its own, whatever the shareholding.","An undertaking is one of the conditions in a different sub-regulation, on shareholding.","The bar starts at 50% of directors, not at one."],
  MF,"Regulation 13(4)","A custodian in which fifty per cent or more of the directors represent the interest of the mutual fund sponsor or its associates shall not be appointed as custodian for a mutual fund constituted by the same sponsor",1)
c("DOM/MFC/854",3,"In-house custody",[("Sponsor's stake in custodian","60% of voting rights"),("Sponsor's net worth","₹18,000 crore"),("Other conditions","All met")],
  "Can this custodian serve the sponsor's own fund?",["Yes. A majority stake is fine","No. The sponsor's net worth is too low","Yes, because all the other conditions are met","No. Any related custodian is barred"],1,
  "Where the sponsor holds 50% or more of the custodian's voting rights, every listed condition must be met. One is a sponsor net worth of at least ₹20,000 crore at all times.",
  ["A stake of 50% or more is what brings the conditions into play.","All the conditions must be met, including net worth.","A related custodian is allowed if every condition is met."],
  MF,"Regulation 13(5)(a)","the sponsor has a net worth of at least twenty thousand crore rupees at all points of time;",1)
c("DOM/AIF/861",2,"Too small to need one?",[("Fund","A Category II AIF"),("Corpus","₹200 crore"),("Manager's view","\"Custodians are only for funds above ₹500 crore\"")],
  "Is the manager right?",["Yes. The threshold is ₹500 crore","Yes, unless the investors ask for a custodian","No. The threshold is ₹100 crore","No. Every AIF must have a custodian"],3,
  "The ₹500 crore threshold went when the rule was replaced in January 2024. The sponsor or manager must now appoint a SEBI-registered custodian whatever the corpus.",
  ["That was the rule before January 2024.","It isn't left to investors.","The current rule has no corpus threshold."],
  AI,"Regulation 20(11)","The Sponsor or Manager of the Alternative Investment Fund shall appoint a Custodian registered with the Board for safekeeping of the securities of the Alternative Investment Fund",2)
c("DOM/AIF/862",3,"One director too many",[("Custodian","An associate of the AIF's manager"),("Manager's net worth","₹25,000 crore"),("Boards","One person sits on both")],
  "Can the associate be the AIF's custodian?",["No. They can't have common directors","Yes. The net worth test is met","Yes, if that director abstains from related votes","No. An associate can never be custodian"],0,
  "An associate can act as custodian only when all the listed conditions are met. One is that the custodian and the sponsor or manager have no common directors.",
  ["Net worth is only one of five conditions.","The condition is no common directors. Abstaining doesn't meet it.","An associate can act if all the conditions are met."],
  AI,"Regulation 20(11A)(d)","the custodian and the Sponsor or Manager of the Alternative Investment Fund do not have common directors;",2)
c("DOM/PMS/871",1,"Advice only",[("Portfolio manager","Gives only advisory services"),("Client securities","Never managed or administered by it"),("Question from client","\"Who is your custodian?\"")],
  "Must this portfolio manager appoint a custodian?",["Yes. Every portfolio manager must","Yes, once it has more than 50 advisory clients","No. Advisory-only managers are exempt","No, but only for its first year"],2,
  "Portfolio managers must appoint a custodian for the securities they manage or administer, but not if they provide only advisory services. The 2026 regulations keep this rule from 1 April 2027.",
  ["The general rule has an exception for advisory-only managers.","There is no client-count test.","The exemption isn't limited in time."],
  PM,"Regulation 26, first proviso","Provided that this regulation shall not apply to a portfolio manager who provides only advisory services",0)
