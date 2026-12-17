# RBI debt-route files, 4 Dec 2026. Sources: RBI Press Release 2026-2027/1640 (4 Dec 2026, Statement on
# Developmental and Regulatory Policies); RBI (Non-resident Investment in Debt Instruments) Directions, 2026
# (RBI/FMRD/2026-27/481, 4 Dec 2026); FEMA 396(5)/2026-RB (4 Dec 2026). Quotes are checked by merge_new4.py.
Q=[]
def add(ref,d,title,facts,q,opts,ans,why,no,cite,src,quote):
    Q.append(dict(ch="DEB",ref=ref,d=d,title=title,facts=facts,q=q,opts=opts,ans=ans,why=why,no=no,cite=cite,status="live",
      q1s=cite,q1=quote,q2s="",q2="",as_of="Dec 2026",src=src))
D="RBI Non-resident Investment in Debt Instruments Directions, 2026 (4 Dec 2026), "
PR="RBI press release 2026-2027/1640 (4 Dec 2026), item 3"

add("RBD/SAR/801",1,"One door for corporate bonds",
 [["Investor","FPI"],["Wants","New investment in corporate bonds"],["Date","After 4 Dec 2026"],["Question","Which route?"]],
 "Which route does a fresh FPI corporate-bond investment use?",
 ["The General Route","The Voluntary Retention Route","The Single Access Route","The Fully Accessible Route"],2,
 "RBI introduced a Single Access Route for FPI investment in corporate debt securities, excluding money market instruments. It replaces the General Route and the VRR for fresh investments.",
 ["The General Route now covers Government securities.","The VRR takes no new investment.",None,"The FAR is a Government securities route."],
 PR,"rbipr","Introduce a Single Access Route for foreign portfolio investment (FPI) in corporate debt securities (excluding money market instruments), replacing the existing General Route and Voluntary Retention Route (VRR) for fresh investments")
add("RBD/SAR/802",1,"The cap on corporate bonds is gone",
 [["FPI","Buys a large corporate bond issue"],["Route","Single Access Route"],["Question","Is there an investment limit?"],["Instrument","Not a money market instrument"]],
 "Is the investment under this route subject to an investment limit?",
 ["Yes, 15% of the outstanding corporate bonds","Yes, 50% of each issue","No investment limit applies","Yes, a limit set each year"],2,
 "FPI investments in eligible instruments under the Single Access Route are not subject to any investment limit.",
 ["No 15% cap applies under this route.","No issue-wise limit applies.",None,"The Directions set no annual limit."],
 D+"para 19","rbidir","FPI investments in eligible instruments under this Route shall not be subject to any investment limit.")
add("RBD/SAR/803",2,"Money market instruments stay out",
 [["FPI","Wants commercial paper"],["Route","Single Access Route"],["Instrument","Money market instrument"],["Question","Is it eligible?"]],
 "What does the Single Access Route cover?",
 ["All corporate debt securities including money market instruments","Corporate debt securities excluding money market instruments","Government securities only","Only listed bonds"],1,
 "The eligible instruments are corporate debt securities, excluding money market instruments.",
 ["Money market instruments are excluded.",None,"Government securities have their own routes.","The route isn't limited to listed bonds."],
 D+"para 18","rbidir","Corporate debt securities excluding money market instruments.")
add("RBD/VRR/804",2,"A fund already in the VRR",
 [["FPI","Committed under the Voluntary Retention Route in 2025"],["Retention period","Runs to 2028"],["Date","After 4 Dec 2026"],["Question","What happens?"]],
 "How are its existing investments treated?",
 ["They must be sold at once","They continue under the earlier instructions until the retention period ends","They move to the Single Access Route immediately","They are cancelled"],1,
 "No further investment under the VRR is permitted. Existing VRR investments stay under the earlier instructions until the end of their retention periods.",
 ["The Directions don't force a sale.",None,"Existing VRR investments are governed by the earlier instructions.","The Directions don't cancel them."],
 D+"para 7","rbidir","Existing investments by FPIs under the VRR shall continue to be governed by the instructions prevailing prior to the issuance of these Directions")
add("RBD/VRR/805",2,"New money into the VRR",
 [["FPI","Wants to add a fresh tranche to the VRR"],["Date","After 4 Dec 2026"],["Question","Can it?"],["Route","Voluntary Retention Route"]],
 "Can it make fresh VRR investments?",
 ["Yes, with RBI approval","Yes, up to its Committed Portfolio Size","No further investments under the VRR are permitted","Yes, but only in Government securities"],2,
 "The Directions say no further investments in debt instruments under the VRR shall be permitted.",
 ["No approval path is given.","The VRR no longer takes fresh investment.",None,"No fresh VRR investment is permitted at all."],
 D+"para 7","rbidir","No further investments in debt instruments under the VRR shall be permitted.")
add("RBD/EFF/806",1,"When it applies",
 [["Instrument","RBI Non-resident Investment in Debt Instruments Directions, 2026"],["Dated","4 December 2026"],["Question","From when?"],["Source","Commencement paragraph"]],
 "From when are the Directions applicable?",
 ["1 January 2027","1 April 2027","The date of Gazette notification of the Fifth Amendment","Immediate effect"],3,
 "The Directions say they are applicable with immediate effect. The 1 January 2027 date in the press release belongs to the FX help desk and records items.",
 ["The 1 January 2027 date applies to other measures in the press release.","No April 2027 date is given.","The Directions' own commencement paragraph governs them.",None],
 D+"para 2","rbidir","These Directions shall be applicable with immediate effect.")
add("RBD/RES/807",3,"Options inside the first year",
 [["FPI","Eyes a corporate bond"],["Feature","Put option exercisable 9 months after issue"],["Route","Single Access Route"],["Question","Can it buy?"]],
 "Can the FPI invest in this bond?",
 ["Yes, there is no restriction on options","No, an optionality clause exercisable within a year of issue bars it","Only if it is unlisted","Only up to a quarter of the issue"],1,
 "An FPI cannot invest in corporate debt securities with any optionality clause exercisable within a year of issue.",
 ["The Directions bar early options.",None,"Listing status doesn't lift the bar.","No quarter-of-issue cap exists."],
 D+"para 20(1)(i)","rbidir","corporate debt securities with any optionality clause that is exercisable within a year from the date of issue")
add("RBD/RES/808",3,"Partly paid bonds",
 [["FPI","Offered a partly paid debenture"],["Route","Single Access Route"],["Question","Allowed?"],["Listed","Yes"]],
 "May the FPI invest in a partly paid debt instrument?",
 ["Yes, if listed","No; partly paid debt instruments are barred","Yes, if the unpaid part is under 25%","Yes, with custodian approval"],1,
 "An FPI shall not invest in partly paid debt instruments, among the other barred categories.",
 ["Listing doesn't lift the bar.",None,"No 25% test exists.","A custodian cannot lift this bar."],
 D+"para 20(1)(iii)","rbidir","partly paid debt instruments")
add("RBD/RES/809",2,"Unlisted debentures and end use",
 [["FPI","Buys unlisted NCDs"],["Issuer","Private company"],["Question","What end-use limits apply?"],["Route","Single Access Route"]],
 "What end-use restrictions apply to the unlisted NCDs?",
 ["None","On real estate business, capital market and purchase of land","On exports only","On working capital only"],1,
 "FPI investment in unlisted NCDs and bonds is subject to end-use restrictions on real estate business, capital market, and purchase of land.",
 ["Unlisted NCDs carry end-use limits.",None,"Exports aren't the restricted use.","Working capital isn't the restricted use."],
 D+"para 20(2)","rbidir","shall be subject to end-use restrictions on investments in real estate business, capital market, and purchase of land")
add("RBD/RES/810",3,"A bond that must list",
 [["FPI","Buys a 'to be listed' corporate bond"],["Listing","Not done within SEBI's period"],["Term","Issuer redemption clause"],["Question","What follows?"]],
 "What must the FPI do if the bond is not listed in time?",
 ["Hold it until listed","Immediately sell it to the issuer or a third party","Convert it into equity","Report it and wait"],1,
 "If it is not listed within the SEBI-prescribed period, the FPI shall immediately sell it to the issuer or a third party. The offer terms must contain a clause requiring the issuer to redeem or buy it back.",
 ["It cannot simply be held.",None,"No conversion is provided.","Reporting alone isn't enough."],
 D+"para 20(3)","rbidir","the FPI shall immediately sell the corporate debt security to the issuer or to a third party")
add("RBD/IND/811",2,"A non-resident individual who is not an FPI",
 [["Investor","Foreign national, not an NRI or OCI"],["Wants","FPI-eligible debt"],["Registered as FPI","No"],["Question","Allowed?"]],
 "Can this individual invest without registering as an FPI?",
 ["No; registration as an FPI is compulsory","Yes, on repatriation basis, with no investment limit under the Directions","Yes, but only in Government securities","Yes, up to a cap fixed each year"],1,
 "Individual PROIs other than NRIs and OCIs may invest on repatriation basis, without registering as an FPI, in debt instruments an FPI may hold. Their investments are not subject to any limit under the Directions.",
 ["Registration isn't needed.",None,"They may hold what an FPI may hold.","The Directions set no cap."],
 D+"para 31","rbidir","without the need to register as an FPI")
add("RBD/IND/812",2,"NRIs and OCIs and corporate bonds",
 [["Investor","NRI"],["Before","Government securities"],["Now","FPI-eligible corporate debt"],["Question","Any limit?"]],
 "Is an NRI's investment in FPI-eligible debt subject to a limit under the Directions?",
 ["Yes, a per-investor cap","Yes, 5% of each issue","No investment limit","Yes, but only for corporate debt"],2,
 "NRIs and OCIs may invest in the specified debt instruments, and such investments are not subject to any investment limit under the Directions.",
 ["No per-investor cap applies.","No 5% limit applies.",None,"Corporate debt has no limit for them either."],
 D+"para 30","rbidir","Such investments shall not be subject to any investment limit under these Directions.")
add("RBD/GRT/813",3,"Government securities still have limits",
 [["Route","General Route"],["Instrument","Central Government securities other than 'specified securities'"],["Question","What is the limit?"],["Investor","FPI"]],
 "What limit applies to those Central Government securities?",
 ["No limit","Six per cent of the outstanding stock of those securities","Fifteen per cent of the outstanding stock","Two per cent of the outstanding stock"],1,
 "Under the General Route the limit is six per cent of the outstanding stock of Central Government securities other than specified securities. State Government securities have a two per cent limit.",
 ["The General Route keeps limits for Government securities.",None,"Fifteen per cent was the old corporate bond cap.","Two per cent is the State Government securities limit."],
 D+"para 9, Table-I","rbidir","Six per cent of the outstanding stock of Central Government Securities other than ‘specified securities’ under the Fully Accessible Route.")
add("RBD/FAR/814",2,"The Fully Accessible Route",
 [["FPI","Buys a specified Government security"],["Route","Fully Accessible Route"],["Question","Which limit applies?"],["Status","Specified security"]],
 "Does the General Route limit apply?",
 ["Yes, six per cent","No; FAR investment in specified securities is not subject to the General Route limit","Yes, two per cent","Yes, but only above US$100 million"],1,
 "FPI investment in specified securities under the FAR is not subject to any investment limit applicable to the General Route.",
 ["The General Route limit doesn't bind the FAR.",None,"Two per cent is the State securities limit.","No dollar threshold exists."],
 D+"para 15","rbidir","shall not be subject to any investment limit as applicable for investments in Government Securities through the General Route")
add("RBD/MIN/815",3,"A minor violation",
 [["FPI","Breaches a debt limit unintentionally"],["Nature","Temporary, corrected on detection"],["Custodian","Approves regularising"],["Question","By when?"]],
 "Within what time can the FPI regularise a minor violation?",
 ["Immediately on notice, and in any case within five working days of the violation","Within 30 days of the violation","Within the same quarter","Within one year"],0,
 "With the custodian's approval, an FPI may regularise minor violations immediately on notice, and in any case within five working days of the violation. Custodians report other violations and unregularised minor ones to SEBI.",
 [None,"Thirty days is too long.","The quarter-end isn't the test.","One year is far too long."],
 D+"para 40","rbidir","within five working days from occurrence of the violation")
add("RBD/OTC/816",3,"Reporting an OTC Government securities trade",
 [["FPI","Trades Government securities over the counter"],["Venue","Not the NDS-OM web module"],["Question","By when is it reported?"],["Platform","NDS-OM"]],
 "When must the trade be reported to NDS-OM?",
 ["The next working day","On the trade date, within three hours after the close of trading hours","Within seven days","At the month end"],1,
 "OTC trades in Government securities by FPIs, other than those through the NDS-OM web module, are reported to NDS-OM on the trade date within three hours after trading hours close.",
 ["It isn't the next day.",None,"Seven days is too long.","Month-end reporting isn't allowed."],
 D+"para 33(4)","rbidir","on the trade date within three hours after the close of trading hours")
add("RBD/FX5/817",2,"Fifth Amendment to the Debt Instruments Regulations",
 [["Notification","FEMA.396(5)/2026-RB"],["Dated","4 December 2026"],["Question","When did it come into force?"],["Amends","Schedule 1, para 1"]],
 "When did the Fifth Amendment Regulations come into force?",
 ["On the date of their publication in the Official Gazette","On 1 January 2027","On 1 April 2027","After 90 days"],0,
 "The Regulations come into force on the date of their publication in the Official Gazette.",
 [None,"1 January 2027 is the date for other measures.","No April date is given.","No 90-day wait is given."],
 "FEMA.396(5)/2026-RB (4 Dec 2026), para 1(ii)","fe5","They shall come into force with effect from the date of their publication in the")
