"""More FDI cases (chapter FDI), December 2026, from the RBI Master Direction on Foreign Investment and FEMA 395.
Card format: see cards.py. Quotes are verbatim; tools/check_quotes.py fdi_more DIR compares them.
When RBI's draft foreign investment rules of 21 July 2026 become final, recheck every case here."""
import os, runpy
T = """
@FDI/DEF/101 | 2 | 1 | Two hats, one company
F Foreign investor = Holds some shares as FDI ; Also holds = Some shares as portfolio investment ; Company = The same Indian company
Q Can it hold both kinds?
+ No. It must be one or the other
- Yes, if there are two accounts :: The number of accounts doesn't matter.
- Yes, if both stay under 10 per cent :: One company, one kind of holding.
- Yes, with the custodian's consent :: A custodian can't allow it.
W In any one Indian company, a foreign investor holds either FDI or portfolio investment, not both.
S para 2.11.3 :: may hold foreign investment either as Foreign Direct Investment or as Foreign Portfolio Investment in any particular Indian company.
@FDI/DEF/102 | 3 | 1 | The name on the register
F Registered shareholder = A resident Indian ; Declared beneficial owner = A company in Dubai ; Desk = "It's domestic. The holder is Indian"
Q How is this holding counted?
+ As foreign investment
- As domestic, by the name on record :: The declared beneficial interest decides it.
- Half domestic and half foreign :: The whole interest is counted as foreign.
- Not counted at all :: It counts as foreign investment.
W If a person outside India is declared as the beneficial owner, the holding counts as foreign, even in a resident's name.
S para 2.11.2 :: even though the investment may be made by a resident Indian citizen, the same shall be counted as foreign investment.
@FDI/DEF/103 | 2 | 0 | Counting shares that don't exist yet
F Term = "Fully diluted basis" ; Company = Has shares, and debentures that will convert ; Trainee = Counts only today's shares
Q What should be counted?
+ Today's shares and all possible conversions
- Only shares already issued today :: Shares that could still come are counted too.
- Only shares held by foreigners now :: The total covers everyone's shares.
- Only shares that trade on an exchange :: Listing has nothing to do with it.
W Fully diluted means the total shares there would be if everything that can convert did convert.
S para 2.8.2 :: the total number of shares that would be outstanding if all possible sources of conversion are exercised.
@FDI/DEF/104 | 2 | 1 | Adding up to the limit
F Company = Limited to 49 per cent foreign holding ; Direct foreign holding = 40 per cent ; Indirect foreign holding = 12 per cent
Q Is it within its limit?
+ No. The two are added together
- Yes. Direct holding is only 40 per cent :: Indirect foreign holding counts too.
- Yes. Only the larger figure counts :: They are added.
- No. Any indirect holding is banned :: It is allowed, but it counts.
W A sectoral cap covers direct and indirect foreign investment together. Here that is 52 per cent.
S para 2.27 :: This shall be the composite limit for the investee Indian entity.
@FDI/DEF/105 | 2 | 0 | An Indian abroad
F Person = Citizen of India ; Lives in = Kenya ; Question = What does FEMA call this person?
Q Which term fits?
+ Non-Resident Indian
- Overseas Citizen of India :: An OCI holds an OCI card and isn't an Indian citizen.
- Foreign portfolio investor :: That needs a registration.
- Resident Indian citizen :: This person lives outside India.
W An NRI is a person living outside India who is a citizen of India.
S para 2.23 :: is an individual resident outside India who is citizen of India.
@FDI/DEF/106 | 2 | 0 | Old fund, new rules
F Fund = Set up as a trust, registered under the 1996 venture capital fund rules ; Desk = Calls it an "Investment Vehicle" ; Rulebook = RBI's foreign investment direction
Q Is the desk right?
+ No. It is left out of that term
- Yes. Every SEBI fund is one :: REITs, InvITs and AIFs are. This kind isn't.
- Yes, because it is a trust :: The form doesn't bring it in.
- No. Only mutual funds are :: Mutual funds aren't on the list either.
W Investment vehicles are REITs, InvITs and AIFs. A fund under the 1996 venture capital rules isn't one.
S para 2.19.1 :: will not be considered as an Investment Vehicle for the purpose of the NDI Rules and this Master Direction.
@FDI/PRO/107 | 1 | 0 | A flutter on the river
F Indian company = Runs a casino ; Foreign buyer = Wants 10 per cent ; Route suggested = Government approval
Q Can the foreign buyer invest?
+ No. The sector is closed
- Yes, with Government approval :: Approval can't open a prohibited sector.
- Yes, up to 24 per cent as FDI :: No FDI is allowed there.
- Yes, if the casino is licensed :: A licence doesn't change it.
W Gambling and betting, including casinos, is closed to foreign direct investment.
S para 3.1 :: Gambling and betting including casinos.
@FDI/PRO/108 | 1 | 0 | Savings circle
F Indian company = Runs a chit fund ; Investor = A foreign company ; Stake = 5 per cent
Q Is this FDI allowed?
+ No. Chit funds are closed to FDI
- Yes, as the stake is small :: No size is small enough.
- Yes, up to 49 per cent :: There is no limit to use. The sector is closed.
- Yes, under the automatic route :: No route is open.
W Chit funds are on the prohibited list, with lotteries, Nidhi companies and a few others.
S para 3.1 :: Chit funds Nidhi company
@FDI/PRO/109 | 2 | 0 | Building flats, not trading land
F Indian company = Builds housing townships ; Foreign investor = Wants to invest ; Trainee = "Real estate is prohibited"
Q Is the trainee right?
+ No. Building townships isn't barred
- Yes. All property work is barred :: Only dealing in land for profit and farm houses are barred.
- Yes, unless the flats are rented :: Construction itself is allowed.
- No. All real estate work is open :: Trading in land for profit is closed.
W The bar on "real estate business" doesn't cover townships, homes, offices, roads or bridges.
S para 3.1, Explanation :: shall not include development of townships, construction of residential or commercial premises, roads or bridges
@FDI/PRO/110 | 2 | 0 | Help with the paperwork of property
F Indian company = A real estate broker ; It earns = Fees for finding buyers ; Foreign parent = Wants 100 per cent
Q Is that allowed?
+ Yes, without prior approval
- No. Real estate is prohibited :: Broking services are left out of that term.
- Yes, but only up to 49 per cent :: 100 per cent is allowed.
- Yes, with Government approval :: It is under the automatic route.
W Real estate broking isn't "real estate business". It is open to 100 per cent foreign investment on the automatic route.
S para 2.26, Explanation :: 100% foreign investment is allowed in real estate broking services under automatic route.
@FDI/PRO/111 | 2 | 0 | Rolling tobacco
F Indian company = Makes cigarettes ; Foreign group = Offers to buy half ; Reason = Better machines
Q Can it take the money as FDI?
+ No. Cigarette making is closed
- Yes, up to half :: No share is allowed.
- Yes, if all output is exported :: Exporting doesn't open the sector.
- Yes, if RBI is told in advance :: Telling RBI doesn't open it.
W Making cigars, cigarettes and tobacco substitutes is closed to foreign investment.
S para 3.1 :: Manufacturing of Cigars, cheroots, cigarillos and cigarettes, of tobacco or of tobacco substitutes.
@FDI/PRO/112 | 2 | 0 | Only the brand name
F Indian company = Runs a lottery ; Foreign company = Won't invest, but will license its brand ; Fee = A yearly royalty
Q Is the brand licence allowed?
+ No. That is barred too
- Yes. No shares are bought :: Technology and brand tie-ups are barred as well.
- Yes, for up to five years :: No period is allowed.
- Yes, if the fee is small :: The size of the fee doesn't matter.
W For lotteries, gambling and betting, foreign brand, franchise and management deals are barred too, not only investment.
S para 3.1 :: is also prohibited for lottery business and gambling and betting activities
@FDI/PRO/113 | 3 | 1 | The bank everyone owns
F Investor = A multilateral development bank ; India = Is a member ; One other member = Shares a land border with India
Q Does the land border rule catch it?
+ No. It isn't tied to one country
- Yes, because of that one member :: Such a bank isn't treated as belonging to any country.
- Yes, unless India chairs it :: India only needs to be a member.
- No. The rule covers only people :: It covers entities too.
W A multilateral bank or fund with India as a member isn't treated as an entity of any one country.
S para 3.2.1, proviso :: shall not be treated as an entity of a particular country
@FDI/PRO/115 | 3 | 2 | A plant for defence parts
F Investor = A company incorporated in Pakistan ; Indian target = Makes defence equipment ; It offers = To seek Government approval
Q Can approval make this possible?
+ No. That sector stays closed to it
- Yes. Approval covers any sector :: Defence, space and atomic energy are left out.
- Yes, up to 26 per cent :: No stake is allowed.
- Yes, if a bank guarantees it :: A guarantee changes nothing.
W A Pakistani investor needs Government approval for any sector, and can't invest in defence, space or atomic energy at all.
S para 3.3 :: invest in sectors/ activities other than defence, space, atomic energy
@FDI/INS/116 | 2 | 0 | A warrant to buy later
F Indian company = Issues share warrants to a foreign investor ; Paid now = 10 per cent of the price ; Rest = Next year
Q Is enough being paid up front?
+ No. At least 25 per cent is due
- Yes. Any amount will do :: There is a minimum.
- No. All of it is due now :: The rest can follow within eighteen months.
- No. At least half is due now :: The minimum is a quarter.
W For share warrants, 25 per cent is paid up front and the rest within eighteen months.
S para 4.4.2 :: At least twenty five percent of the consideration has to be received upfront and the balance amount within eighteen months of issuance of share warrants.
@FDI/INS/117 | 2 | 2 | The slow balance
F Share warrants issued = 1 January 2025 ; Paid at issue = 25 per cent ; Balance paid = 1 December 2026
Q Was the balance on time?
+ No. It had eighteen months
- Yes. It had twenty-four months :: The limit is eighteen.
- No. It had twelve months :: Twelve is for partly paid shares.
- Yes. There is no time limit :: There is one.
W The balance on share warrants must come within eighteen months of issue.
S para 4.4.2 :: the balance amount within eighteen months of issuance of share warrants.
@FDI/INS/118 | 3 | 1 | Convertible, if we feel like it
F Instrument = Preference shares ; Terms = The investor may choose to convert ; Company = Reports them as FDI
Q Is the company right?
+ No. They are treated as debt
- Yes. Preference shares are equity :: Only those that must convert fully are.
- Yes, once the investor converts :: The terms at issue decide how they are treated.
- No. They can't be issued at all :: They can, under the borrowing rules.
W Preference shares count as equity instruments only if they must convert, in full. Others are debt.
S para 4.7.2 :: which are not fully, compulsorily and mandatorily convertible preference shares are debt instruments
@FDI/INS/120 | 2 | 1 | Out after six months
F Shares issued = January, with an option to exit ; Option used = July, the same year ; Sector rule = None
Q What is the problem?
+ The one-year lock-in isn't over
- Options need three years :: One year is the general minimum.
- Nothing. Six months is enough :: The minimum is one year.
- Only residents can have options :: Foreign investors can have them.
W Shares with an exit option carry a lock-in of at least one year, or longer if the sector says so.
S para 4.8 :: subject to a minimum lock-in period of one year or as prescribed for the specific sector, whichever is higher
@FDI/INS/121 | 2 | 1 | We'll decide the ratio later
F Instrument = Debentures that must convert into shares ; Conversion price = "To be agreed on conversion" ; Investor = Foreign
Q What must be fixed at the start?
+ The price or its formula
- Nothing. It can be agreed later :: It must be set at issue.
- Only the date of conversion :: The price or formula is needed.
- The market price on conversion day :: Nobody can know that at the start.
W For convertible instruments the price, or a formula for it, must be fixed when they are issued.
S para 8.1.2 :: the price/ conversion formula of the instrument is required to be determined upfront at the time of issue of the instrument.
@FDI/INS/122 | 3 | 2 | Converting on the cheap
F Fair value when issued = ₹200 a share ; Fair value today = ₹120 ; Company plans = To convert at ₹120
Q Can it convert at ₹120?
+ No. ₹200 is the lowest price
- Yes. Today's value is what counts :: The value at issue sets the floor.
- Yes, if the investor agrees :: Agreement can't go below the floor.
- No. ₹160 is the lowest price :: The two values aren't averaged.
W The conversion price can't be below the fair value worked out when the instrument was issued.
S para 8.1.2 :: should not in any case be lower than the fair value worked out, at the time of issuance of such instruments
@FDI/RTE/123 | 2 | 1 | Not on any list
F Indian company = Makes toys ; Its sector = Not named in Schedule I and not prohibited ; Foreign parent = Wants 100 per cent
Q What is allowed?
+ 100 per cent, with no prior approval
- Up to 49 per cent, with no prior approval :: The full 100 per cent is open.
- 100 per cent, with Government approval :: No approval is needed for such sectors.
- Nothing, until the sector is listed :: Being unlisted here means it is open.
W A sector that is neither listed nor prohibited is open to 100 per cent on the automatic route, except financial services.
S para 5.2.3 :: in sectors/ activities not listed in Schedule I of the NDI Rules and not prohibited
@FDI/RTE/125 | 2 | 1 | Where do we apply?
F Investment = Needs Government approval ; Company = Drafting a letter to RBI ; Question = Where does the application go?
Q Which is the right place?
+ The foreign investment portal
- RBI's regional office :: RBI doesn't take these applications.
- SEBI's intermediary portal :: That is for SEBI registrations.
- The company's own bank branch :: The bank handles reporting, not this.
W Applications for Government approval go through the Foreign Investment Facilitation Portal of DPIIT.
S para 5.1.3 :: may make applications for Government approval on the Foreign Investment Facilitation Portal (FIFP)
@FDI/RTE/126 | 3 | 1 | A company that only holds shares
F Indian company = Only invests in other Indian companies ; NBFC registration = None ; Foreign investor = Wants 60 per cent
Q What does the investment need?
+ Prior Government approval
- Nothing. It is automatic :: That is for investing companies registered as NBFCs.
- RBI registration of the investor :: The approval is from the Government.
- A listing on an exchange first :: Listing isn't asked for.
W Foreign investment in an investing company that isn't a registered NBFC needs Government approval.
S para 5.2.6.1 :: both engaged in the activity of investing in the capital of other Indian entities, will require prior Government approval.
@FDI/RTE/127 | 3 | 1 | A company with nothing in it yet
F Indian company = No business and no investments yet ; Plans = To enter an automatic route sector without conditions ; Foreign money = Ready
Q Does it need Government approval?
+ No. It can take the money now
- Yes. Shell companies always do :: Not if the planned activity is on the automatic route.
- Yes, until it has made a profit :: Profit isn't a test.
- No, whatever it plans to do :: Approval route activities do need it.
W A company with no operations can take foreign money automatically if its planned activity is on the automatic route.
S para 5.2.7 :: an Indian company which does not have any operations and also has not made any downstream investment, may receive investment
@FDI/RTE/128 | 3 | 2 | Our auditors only
F Foreign investor = Insists on its own global audit firm ; Indian company = Agrees ; Auditor appointed = That firm alone
Q What is missing?
+ A second auditor from another network
- Nothing. The investor may choose :: It may, but then the audit must be joint.
- RBI's approval of the firm :: RBI doesn't approve auditors here.
- A government auditor :: Any auditor outside the network will do.
W If a foreign investor picks an auditor with an international network, the audit must be joint, with one auditor outside that network.
S para 5.2.9 :: should be carried out as joint audit wherein one of the auditors is not part of the same network.
@FDI/RTE/129 | 3 | 0 | Counting the capital twice
F Sector rule = A minimum capital from foreign investors ; Buyer = Paid ₹50 crore to an existing shareholder ; Company = Received nothing
Q Does the ₹50 crore count towards the minimum?
+ No. The company didn't get it
- Yes. It is foreign money :: It must reach the company.
- Yes, half of it :: None of it counts.
- Yes, if the buyer is a parent :: Who the buyer is doesn't matter.
W Minimum capital counts only what the company receives on issuing shares, including the premium.
S para 5.2.5 :: it should be received by the company upon issue of such instruments to a person resident outside India.
@FDI/RIG/130 | 2 | 1 | Rights at a discount to locals
F Unlisted Indian company = Making a rights issue ; Price to residents = ₹150 ; Price to foreign holders = ₹120
Q Is this pricing allowed?
+ No. Foreigners can't pay less
- Yes. The company sets the price :: Not below what residents pay.
- Yes, if the board approves :: The board can't allow it.
- No. Rights issues exclude foreigners :: They can take part.
W In an unlisted company, foreign holders can't be offered rights at a lower price than residents.
S para 6.12.1 :: should not be at a price less than the price offered to persons resident in India
@FDI/RIG/131 | 2 | 1 | Rights in a listed company
F Listed Indian company = Making a rights issue ; Foreign holder = Asks who sets the price ; Desk = Unsure
Q Who sets the price for the foreign holder?
+ The company
- RBI :: RBI doesn't set rights prices.
- A merchant banker's valuation :: That isn't required for listed rights issues.
- The highest price of the last year :: There is no such rule.
W For a listed company, rights go to foreign holders at the price the company decides.
S para 6.12.1 :: shall be at a price determined by the company
@FDI/RIG/132 | 3 | 1 | Bonus on a holding that can't go home
F Original shares = Held on a non-repatriation basis ; Bonus shares = Received this month ; Investor = Wants to send the sale money abroad
Q Can the bonus shares be treated differently?
+ No. They follow the original shares
- Yes. Bonus shares are free :: Free or not, the same limits apply.
- Yes, after one year :: Time doesn't change it.
- Yes, if tax has been paid :: Tax doesn't change it either.
W Rights and bonus shares carry the same conditions as the original holding, including on sending money abroad.
S para 6.12.1 :: will be subject to the same conditions including restrictions in regard to repatriability as applicable to the original holding
@FDI/RIG/133 | 3 | 1 | The rights arrived after the move
F Person = Lived in India when the rights were issued ; Now = Lives in Canada ; Uses the right = Today
Q On what basis are the new shares held?
+ Non-repatriation
- Repatriation :: The right came while they were resident.
- As a foreign portfolio investor :: That needs a registration.
- They can't use the right now :: They can use it.
W Someone who got the right as a resident, and uses it after moving abroad, holds the shares on a non-repatriation basis.
S para 6.12.2 :: can hold the equity instruments so acquired on exercising the right on a non-repatriation basis.
@FDI/ESO/134 | 2 | 1 | Options for a colleague abroad
F Indian company = Gives stock options to staff of its overseas subsidiary ; Sector = Automatic route ; Scheme = Follows the law
Q Is this allowed?
+ Yes, within the sector's cap
- No. Only resident staff can have options :: Staff of an overseas subsidiary can too.
- Yes, and sector caps don't matter :: The cap still applies.
- Yes, but only to directors :: Employees can have them as well.
W An Indian company can give options to overseas staff of its group, as long as the sector's cap is respected.
S para 6.13.1 :: are in compliance with the sectoral cap applicable to the said company
@FDI/ESO/135 | 3 | 0 | One employee needs more
F Company's sector = Automatic route ; Employee = A citizen of Bangladesh, living abroad ; Offer = Stock options
Q What is needed first?
+ Government approval
- Nothing. The sector is automatic :: This employee's citizenship brings in approval.
- RBI registration :: The approval is from the Government.
- A one-year wait :: There is no waiting rule.
W Options for citizens of Bangladesh or Pakistan need prior Government approval.
S para 6.13.1 :: to a citizen of Bangladesh or Pakistan shall require prior government approval.
@FDI/ESO/136 | 2 | 1 | Reporting the options
F Options issued to overseas staff = 1 March ; Reported to RBI = 20 May ; Form = ESOP
Q Was the report on time?
+ No. It was due in thirty days
- Yes. It had ninety days :: The limit is thirty days.
- Yes. It is due once a year :: It is due after each issue.
- No. It was due in seven days :: The limit is thirty days.
W Form ESOP is filed within thirty days of issuing the options.
S FEMA 395 Regulation 4(4) :: shall file Form-ESOP, within 30 days from the date of issue of employees' stock option.
@FDI/CON/138 | 2 | 1 | How long can a note run?
F Convertible note issued = 2026 ; Investor = Hasn't chosen shares or repayment ; Start-up = "You have forever"
Q What is the longest it can run?
+ Ten years
- Five years :: The limit is now ten.
- Eighteen months :: That is for share warrants.
- No limit at all :: It must convert or be repaid within ten years.
W A convertible note must turn into shares or be repaid within ten years of issue.
S para 6.14.8 :: may either be converted to equity shares or repaid within 10 years from the date of the issue at the option of the holder.
@FDI/CON/139 | 2 | 1 | The note is issued. Now what?
F Start-up = Issued a convertible note to a foreign investor ; Date = 5 June ; Form = CN
Q By when must it report to RBI?
+ Within thirty days
- Within sixty days :: Sixty days is for FC-TRS.
- By 15 July each year :: That is the FLA return.
- Only when it converts :: The issue itself is reported.
W Form CN is filed within thirty days of issuing the note.
S FEMA 395 Regulation 4(12) :: shall file Form CN within 30 days of such issue.
@FDI/TRF/140 | 2 | 1 | A quarter later
F Resident sells shares to a foreign buyer = ₹10 crore ; Paid now = ₹8 crore ; Rest = ₹2 crore in twelve months
Q Is the delayed payment allowed?
+ Yes. It is within the limits
- No. All must be paid at once :: Up to 25 per cent can wait.
- No. Only 10 per cent can wait :: The limit is 25 per cent.
- Yes, and any amount can wait :: Not more than 25 per cent.
W Up to 25 per cent of the price can be paid later, within eighteen months of the agreement.
S para 7.9.1 :: an amount not exceeding twenty five per cent of the total consideration, can be paid by the buyer on a deferred basis within a period not exceeding eighteen months
@FDI/TRF/142 | 3 | 1 | A present for a nephew
F Giver = Resident in India ; Receiver = Nephew living in London ; Gift = Shares of an Indian company
Q What must the giver get first?
+ RBI's approval
- Nothing. Family gifts are free :: Gifts to someone abroad need approval.
- SEBI's approval :: The approval is RBI's.
- The Government's approval :: The rule names RBI.
W A resident can gift shares to a person outside India only with RBI's prior approval, and other conditions apply.
S para 7.7.1 :: by way of gift with the prior approval of the RBI
@FDI/TRF/143 | 3 | 1 | How generous can you be?
F Gift = Shares worth USD 70,000 ; From = Resident parent to a daughter abroad ; Other gifts abroad this year = None
Q Is the amount within the limit?
+ No. USD 50,000 is the most
- Yes. Close relatives have no limit :: Being relatives is a condition, not an exception.
- Yes. The limit is USD 250,000 :: The limit for this is USD 50,000.
- No. The most is USD 10,000 :: The limit is USD 50,000.
W Securities gifted to people abroad can't exceed USD 50,000 in value in a financial year.
S para 7.7.1 :: does not exceed the rupee equivalent of USD 50,000
@FDI/TRF/144 | 2 | 1 | A gift going the other way
F Giver = A foreign investor ; Receiver = A person living in India ; Gift = Shares of an Indian company
Q Is RBI's approval needed?
+ No. This gift is allowed
- Yes. All gifts need approval :: This direction doesn't.
- Yes, above USD 50,000 :: That limit is for gifts to people abroad.
- Gifts of shares aren't allowed :: They are.
W A foreign investor can sell or gift shares to a person resident in India.
S para 7.6.1 :: is permitted to transfer the same to a person resident in India by way of sale/ gift
@FDI/TRF/145 | 2 | 1 | Foreigner to foreigner
F Seller = A US company ; Buyer = A Japanese company ; Shares = Indian company, automatic route sector
Q Can they do this without prior approval?
+ Yes
- No. RBI must approve it :: No RBI approval is asked for.
- No. A resident must be in the middle :: They can deal directly.
- No. The Government must approve it :: Only where the sector needs approval.
W Shares can pass by sale or gift between two foreign investors. Approval is needed only where the sector needs it.
S para 7.1.1 :: may transfer by way of sale or gift the equity instruments of an Indian company or units held by him to any person resident outside India.
@FDI/PLE/146 | 3 | 1 | Shares as security for the company's loan
F Foreign shareholder = Pledges its Indian shares ; To = A bank in India ; Loan is for = The same Indian company
Q Is RBI's approval needed?
+ No, if the conditions are met
- Yes. Every pledge needs it :: This kind is allowed on conditions.
- Yes, for loans above ₹10 crore :: The rule sets no such amount.
- No, and no conditions apply :: The auditor must certify how the loan is used, for example.
W Shares can be pledged to an Indian bank for a loan to that Indian company. Conditions include a certificate on how the loan is used.
S para 7.11.2 :: In favour of a bank in India to secure the credit facilities being extended to such Indian company for bona-fide purposes
@FDI/PLE/147 | 3 | 2 | Borrow abroad, invest here
F Foreign shareholder = Pledges Indian shares to an overseas bank ; Loan = For its own use ; Plan = Invest the money in India
Q What is wrong?
+ The money can't come back to India
- Overseas banks can't take a pledge :: They can, on conditions.
- Pledges need SEBI's approval :: The condition here is about where the money goes.
- Nothing is wrong with the plan :: The use of the loan breaks a condition.
W A loan from an overseas bank against Indian shares can be used only for real business abroad, not invested in India.
S para 7.11.2 :: loan is utilized for genuine business purposes overseas and not for any investments either directly or indirectly in India
@FDI/PLE/148 | 3 | 1 | Any other pledge
F Foreign shareholder = Wants to pledge Indian shares ; Lender = A private finance firm abroad, not a bank ; Rule = Fits none of the listed cases
Q What is needed?
+ RBI's prior approval
- Only the company's consent :: Consent isn't enough.
- A report within sixty days :: Approval comes first.
- Nothing. Pledges are free :: Only the listed kinds are.
W A pledge that isn't one of the listed kinds needs RBI's prior approval.
S para 7.11.3 :: Any other transfer by way of pledge would require the prior approval of the RBI
@FDI/PRC/149 | 2 | 0 | Signing the first page
F New Indian company = Being formed ; Foreign founder = Signs the memorandum of association ; Shares = Face value ₹10
Q At what price are those shares issued?
+ ₹10, the face value
- A price set by a valuer :: No valuation is used for founders' shares.
- A price set by SEBI :: SEBI doesn't price these.
- Any price above ₹10 :: They are issued at face value.
W Shares taken by signing the memorandum are issued at face value.
S para 8.5 :: such investments shall be made at face value subject to entry route and sectoral caps.
@FDI/PRC/151 | 3 | 0 | Shares for shares
F Deal = Swap of shares between an Indian and a foreign company ; Value = ₹40 lakh ; Valued by = A chartered accountant
Q Is that valuer right for a swap?
+ No. It needs a merchant banker
- Yes, as the value is small :: The amount doesn't matter for swaps.
- Yes. Any accountant can do it :: Swaps need a merchant or investment banker.
- No. RBI must do the valuation :: RBI doesn't value shares.
W Every swap, whatever its size, is valued by a SEBI-registered merchant banker or a regulated investment banker abroad.
S para 8.4 :: irrespective of the amount, valuation will have to be made by a Merchant Banker registered with SEBI or an Investment Banker outside India
@FDI/PRC/152 | 3 | 1 | Money that stays here
F Buyer = An NRI, on a non-repatriation basis ; Price = Below fair value ; Seller = A resident
Q Do RBI's pricing rules stop this sale?
+ No. They don't apply to it
- Yes. The price is too low :: The floor isn't used for non-repatriation purchases.
- Yes, unless RBI approves :: No approval is needed for the price.
- No, if it is above half of fair value :: No such line exists.
W Pricing rules don't apply when a person outside India invests on a non-repatriation basis.
S para 8.10.1 :: The pricing guidelines will not apply for investment in equity instruments by a person resident outside India on non-repatriation basis.
@FDI/LLP/153 | 2 | 1 | Partners from abroad
F LLP = Works in a sector open to 100 per cent, no conditions ; Foreign company = Wants to put in capital ; Route = Automatic
Q Can the LLP take the money?
+ Yes
- No. LLPs can't take foreign money :: They can, in such sectors.
- Yes, but only up to 49 per cent :: No such limit applies here.
- Yes, if it first becomes a company :: It can stay an LLP.
W Foreign money can go into an LLP where 100 per cent is allowed automatically with no performance conditions.
S Annex 5, para 1.2 :: is permitted to contribute to the capital of an LLP operating in sectors/ activities where foreign investment up to 100 percent is permitted under automatic route
@FDI/LLP/155 | 2 | 1 | The LLP's form
F LLP received capital from abroad = 10 May ; Reported = 25 June ; Form = LLP (I)
Q Was it on time?
+ No. It had thirty days
- Yes. It had sixty days :: Sixty days is for Form LLP (II).
- Yes. It had until 15 July :: That is the yearly FLA return.
- No. It had ten days :: The limit is thirty days.
W Form LLP (I) is due within thirty days of receiving the money.
S FEMA 395 Regulation 4(6) :: shall file Form LLP (I), within 30 days from the date of receipt of the amount of consideration.
@FDI/LLP/156 | 3 | 0 | A partner sells out
F Deal = A foreign partner sells its LLP share to a resident ; Money received = 1 August ; Form = LLP (II)
Q By when is the form due?
+ Within sixty days
- Within thirty days :: Thirty days is for Form LLP (I).
- Within seven days :: The limit is sixty.
- By 15 July next year :: That is the FLA return.
W Transfers of an LLP share between a resident and a non-resident go in Form LLP (II), within sixty days of the money coming in.
S FEMA 395 Regulation 4(7) :: shall be filed in Form LLP(II) within 60 days from the date of receipt of funds.
@FDI/NRI/157 | 2 | 1 | Which account gets the money?
F Investor = NRI, on a non-repatriation basis ; Paid from = NRE account ; Now = Selling the shares
Q Where must the sale money go?
+ The NRO account
- Back to the NRE account :: How it was paid doesn't matter.
- Any account abroad :: This money can't be sent out as the investment's proceeds.
- A resident savings account :: The rule names the NRO account.
W Sale money from non-repatriation investments goes only to the NRO account, whatever account paid for them.
S Annex 4, para 3.1 :: should be credited only to the NRO account of the investor, irrespective of the type of account from which the consideration was paid.
@FDI/NRI/159 | 3 | 1 | A farm from afar
F Investor = NRI, non-repatriation basis ; Target = A company that runs a plantation ; Friend = "It counts as domestic, so go ahead"
Q Can the NRI buy the shares?
+ No. That business is off limits
- Yes. It counts as domestic :: Some businesses are still closed to it.
- Yes, up to 10 per cent :: No share is allowed.
- Yes, with the company's consent :: Consent doesn't help.
W Even without repatriation, NRIs can't invest in companies in farming or plantations, real estate business or Nidhi companies.
S Annex 4, para 1.3 :: cannot invest in equity instruments or units of a Nidhi company or a company engaged in agricultural/ plantation activities
@FDI/NRI/160 | 2 | 1 | Buying on the exchange from abroad
F Investor = An individual living in Germany ; Basis = Repatriation ; Wants = 12 per cent of a listed company, on the exchange
Q Is this within the individual limit?
+ No. It must stay below 10 per cent
- Yes. The limit is 24 per cent :: 24 per cent is for all such people together.
- Yes. The limit is 49 per cent :: The individual limit is below 10 per cent.
- No. It must stay below 5 per cent :: The line is 10 per cent.
W One individual abroad must hold less than 10 per cent. All such people together can hold up to 24 per cent.
S Annex 3, para 1.1 :: The total holding by any individual person resident outside India shall be less than ten percent of the total paid-up equity capital
@FDI/ISS/161 | 3 | 1 | Shares for a machine
F Foreign supplier = Sent a new machine worth ₹5 crore ; Payment = Shares instead of cash ; Valuation = None made
Q What is missing?
+ An independent valuation
- Nothing. The invoice is enough :: A third party must value the machine.
- A cash payment first :: Shares can be issued against machines.
- RBI's own inspection :: RBI doesn't inspect them.
W Shares can be issued against imported machines if a third party has valued them independently.
S Annex 1, para 1.4.4 :: There is an independent valuation of the capital goods/ machineries/ equipment by a third party entity
@FDI/ISS/162 | 3 | 0 | A used machine
F Supplier abroad = Offers a second-hand machine ; Wants = Shares in return ; Value = Agreed by both
Q Can shares be issued for it?
+ No. Used machines are left out
- Yes, if it works well :: Second-hand machines are excluded.
- Yes, at half the value :: No value is allowed.
- Yes, if both sides agree :: Agreement doesn't change the rule.
W Shares can be issued against imported capital goods, but not second-hand ones.
S Annex 1, para 1.4.4 :: Import of capital goods/ machinery/ equipment (excluding second-hand machinery)
@FDI/ISS/165 | 3 | 1 | Costs before the company existed
F Foreign parent = Spent USD 800,000 setting up its Indian subsidiary ; Subsidiary = Wants to issue shares for all of it ; 5 per cent of authorised capital = USD 700,000
Q How much can be covered by shares under this rule?
+ USD 500,000
- USD 800,000 :: There is a cap.
- USD 700,000 :: The lower of the two limits applies.
- Nothing at all :: Set-up costs can be covered, within the cap.
W Shares for set-up costs are capped at 5 per cent of authorised capital or USD 500,000, whichever is less.
S Annex 1, para 1.3.1 :: up to a limit of five per cent of its authorised capital (as defined in the Companies Act, 2013) or USD 500,000 whichever is less
@FDI/DWN/167 | 2 | 1 | Exactly half
F Foreign holding = Exactly 50 per cent ; Resident holding = 50 per cent ; Question = Do foreigners "own" the company?
Q Is it owned by foreigners?
+ No. It takes more than half
- Yes. Half is enough :: It must be more than 50 per cent.
- Yes, at any holding above 26 per cent :: The line is more than 50 per cent.
- No. It takes 75 per cent :: More than 50 per cent is enough.
W Ownership means holding more than 50 per cent. Control is a separate test.
S para 9.1.1 :: is the beneficial holding of more than 50 percent of the equity instruments of such company.
@FDI/DWN/168 | 2 | 1 | Control without the shares
F Foreign holding = 40 per cent ; Agreement = Lets the foreign investor name most of the directors ; Company = "We're Indian controlled"
Q Is the company right?
+ No. The foreign investor controls it
- Yes. 40 per cent is a minority :: Control can come from an agreement.
- Yes, until it reaches 50 per cent :: That is the ownership test.
- No. Any foreign holding is control :: It is the right to pick most directors that matters.
W Control includes the right to appoint most of the directors, even through an agreement.
S para 9.1.7 :: is the right to appoint majority of the directors or to control the management or policy decisions
@FDI/DWN/169 | 3 | 1 | It was Indian when it bought
F Company A = Bought 30 per cent of Company B while Indian owned ; This year = Company A became foreign owned ; Company A = "We bought it as residents"
Q What must Company A do now?
+ Report it within thirty days
- Nothing. The old status counts :: It counts as downstream investment from the change.
- Sell the holding at once :: Selling isn't asked for.
- Report it within one year :: The limit is thirty days.
W From the day the buyer becomes foreign owned, its earlier holdings count as downstream investment, reported in Form DI.
S para 9.1.15, Explanation 1 :: shall require to be reported by the investor entity within 30 days from the date of such reclassification in form DI
@FDI/DWN/170 | 2 | 1 | Two notices, one investment
F Downstream investment = Made on 1 June ; Form DI to RBI = Filed ; DPIIT = Not told
Q Is anything missing?
+ Yes. DPIIT must be told too
- No. Form DI covers everyone :: DPIIT gets its own notice.
- Yes. SEBI must be told as well :: The rule names DPIIT.
- No, if the amount is small :: The size doesn't matter.
W The company making the investment files Form DI with RBI and also tells DPIIT, both within thirty days.
S FEMA 395 Regulation 4(11) :: shall notify the Secretariat for Industrial Assistance, DPIIT within 30 days of such investment
@FDI/DWN/171 | 2 | 1 | The yearly certificate
F Foreign-owned Indian company = Has two subsidiaries below it ; Question = Who confirms the rules were followed ; How often = Not sure
Q What must the company get?
+ A yearly certificate from its auditor
- A one-time letter from RBI :: RBI doesn't issue one.
- A certificate from each subsidiary's bank :: The company's own statutory auditor gives it.
- Nothing, if no money moved this year :: It is needed every year.
W The first-level company gets a certificate from its statutory auditor each year.
S para 9.7.1 :: shall obtain a certificate to this effect from its statutory auditor on an annual basis.
@FDI/DWN/172 | 3 | 2 | Using its own profits
F Foreign-owned Indian company = Wants to buy into another company ; Money = Profits after tax, kept in reserves ; Desk = "It must come from abroad"
Q Can it use its own profits?
+ Yes
- No. Only new money from abroad :: Profits after tax are allowed as well.
- Yes, and local loans too :: Money borrowed in India isn't allowed.
- No. Profits must go to shareholders :: They can be reinvested.
W Such investment can be paid for with money from abroad or the company's own after-tax profits, but not local borrowing.
S para 9.3.7 :: internal accruals will mean profits transferred to reserve account after payment of taxes.
@FDI/REM/173 | 2 | 1 | Taking the money home
F Foreign investor = Sold its shares ; Held on = A repatriation basis ; Price = Followed the pricing rules
Q Can the bank send the money abroad?
+ Yes, after tax
- No. RBI must approve it :: Not when the pricing rules were followed.
- Yes, before tax :: Tax is taken off first.
- No. It must stay for a year :: There is no such wait.
W A bank can send sale money abroad, net of tax, if the holding was repatriable and the pricing rules were followed.
S para 10.2.2 :: the security was held by the seller on repatriation basis
@FDI/REM/174 | 1 | 1 | A question for RBI
F Company = Unsure how a rule applies ; Plan = Write to RBI directly ; Bank = Its authorised dealer
Q Whom should it ask first?
+ Its authorised dealer bank
- RBI's head office :: The bank passes on what it can't answer.
- SEBI :: These are foreign exchange rules.
- The stock exchange :: It doesn't answer these.
W Questions on foreign investment go to the authorised dealer bank first. The bank writes to RBI if needed.
S para 11 :: may be made to the Authorized Dealer (AD) bank concerned.
@FDI/REP/175 | 2 | 1 | Late again
F Form FC-GPR = Filed four months late ; Company = "We've filed it, so it's done" ; Bank = Says something is still due
Q What is still due?
+ A late submission fee
- Nothing at all :: Late filing has a cost.
- A fresh issue of the shares :: The shares stay valid.
- A new valuation of the company :: The delay is what is charged.
W Late reports carry a late submission fee, decided by RBI.
S FEMA 395 Regulation 5 :: shall be liable for payment of late submission fee
@FDI/REP/176 | 2 | 1 | Units sold to a foreign investor
F Fund = An AIF, a trust ; Units issued to a foreign investor = 3 March ; Form = InVI
Q By when must it report?
+ Within thirty days
- Within sixty days :: The limit is thirty.
- Within one week :: The limit is thirty days.
- By 15 July each year :: That is the FLA return.
W An investment vehicle files Form InVI within thirty days of issuing units to a person outside India.
S FEMA 395 Regulation 4(10) :: shall file Form InVI within 30 days from the date of issue of units.
@FDI/REP/177 | 3 | 1 | One sale, three payments
F Shares sold = With part of the price delayed ; Payments = Three, over a year ; Company = Plans one FC-TRS at the end
Q When must it be reported?
+ After each payment
- Once, at the end :: Each tranche is reported.
- Once, at the start :: Each tranche is reported.
- Never, as it is a private sale :: Such transfers are reported.
W Where payment is delayed, Form FC-TRS is filed on receipt of every tranche.
S FEMA 395 Regulation 4(3)(c) :: shall be reported in Form FC-TRS on receipt of every tranche of payment.
@FDI/REP/178 | 3 | 1 | No form this time
F Seller = NRI holding on a non-repatriation basis ; Buyer = A resident ; Desk = Preparing FC-TRS
Q Is the form needed?
+ No
- Yes. Every NRI sale needs it :: This kind of sale is left out.
- Yes, above ₹1 crore :: The rule sets no amount.
- Yes, but filed by the NRI :: Nobody files it here.
W A sale between a non-repatriation holder abroad and a resident isn't reported in FC-TRS.
S FEMA 395 Regulation 4(3) :: is not required to be reported in Form FC-TRS.
@FDI/IDR/179 | 3 | 2 | A foreign company raises rupees
F Foreign company = Issues Indian Depository Receipts ; Raised = ₹500 crore ; Plan = Keep the money in India for three years
Q Is the plan allowed?
+ No. It must leave India at once
- Yes. It can stay for five years :: The money goes out immediately.
- Yes, in a rupee deposit :: It can't be parked here.
- No. Half must leave at once :: All of it must.
W Money raised through Indian Depository Receipts must be sent out of India immediately.
S Annex 9, para 1.5 :: shall be immediately repatriated outside India by the companies issuing such IDRs.
@FDI/IDR/180 | 2 | 1 | Swap the receipt for the share
F Investor = Holds Indian Depository Receipts ; Issued = Eight months ago ; Wants = The foreign company's shares instead
Q Can the investor convert now?
+ No. One year must pass
- Yes, at any time :: There is a one-year wait.
- No. Three years must pass :: The wait is one year.
- No. They can never be converted :: They can, after a year.
W Indian Depository Receipts can't be turned into shares until one year after issue.
S Annex 9, para 3.2 :: shall not be redeemable into underlying equity shares before the expiry of one year from the date of issue.
"""
P = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.py"))["parse"]
CASES = P(T, "FDI", "RBI Master Direction on Foreign Investment in India (updated to 15 June 2026), ", "RBI Foreign Investment MD, ", "BDACCADBACBDDBCA")
RP = "FEMA 395/2019-RB, Payment and Reporting Regulations (amended to 13 June 2026), "
for c in CASES:   # clauses marked FEMA 395 come from RBI's payment and reporting regulations
    i = c["q1s"].find("FEMA 395 Regulation")
    if i > 0:
        clause = c["q1s"][i + 9:]
        c["q1s"], c["cite"] = RP + clause, "RBI FEMA 395, " + clause.replace("Regulation", "Reg")
