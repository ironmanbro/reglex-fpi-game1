"""More 'Which route?' cases, December 2026: the licence, the category and the Indian product a client belongs in. Format: cards2.py."""
import os, runpy
TEXT = """
%fpireg Regulation 5(a)(ii) :: Pension funds and university funds;
@2|0|T|A pension fund's category
F Applicant = Foreign pension fund ; Wants = Listed Indian shares ; Form says = Category II
Q Which FPI category fits?
+ Category I
- Category II, as it isn't a government body :: Pension funds are named in Category I.
- Category II, until it has run for five years :: The five-year test is for a university's age, not this.
- Neither. It needs an FVCI licence :: Listed shares are the FPI route.
W Pension funds and university funds are Category I.
%fpireg Regulation 5(b)(ii) :: endowments and foundations;
@3|0|T|A foundation's category
F Applicant = Foreign family foundation, no university behind it ; Wants = Listed Indian shares ; Form says = Category I, "like a pension fund"
Q Which FPI category fits?
+ Category II
- Category I, as it isn't run for profit :: Not making a profit isn't the test.
- Category I, if it is five years old :: That test is about universities.
- Neither. Foundations can't register :: They can.
W Endowments and foundations are Category II, apart from the university kind.
%=ONB/CAT/208
@3|0|T|Two university endowments
F Endowment A = Of a university opened in 2018 ; Endowment B = Of a university opened in 1950 ; Both from = A FATF member country ; Today = December 2026
Q Which is Category I?
+ Both. Each university is over five years old
- Only B :: A's university has passed five years too.
- Only A :: B's is older still.
- Neither. Endowments are Category II :: Those of older universities are Category I.
W The endowment is Category I if its university has existed for more than five years.
@3|1|N|How old is old enough?
F University = Opened on 1 January 2015 ; Its endowment = Set up in 2025 ; Country = FATF member
Q Is the endowment itself too young for Category I?
+ No. The university's age is what counts
- Yes. The endowment is under five years old :: The rule looks at the university.
- Yes. Both need five years :: Only the university does.
- No. Age is never looked at :: The university's age is.
W The five years are counted for the university, not for its endowment.
%fpireg Regulation 5(b)(v) :: family offices;
@2|0|T|A family office with a big name
F Applicant = Family office in a FATF country ; Assets = Larger than many pension funds ; Wants = Category I
Q Which category fits?
+ Category II
- Category I, because of its size :: Size isn't a test.
- Category I, because of its country :: The country alone isn't enough.
- Neither. It has to come in as FDI :: Family offices can be FPIs.
W Family offices are named in Category II.
%fpireg Regulation 5(b)(iv) :: corporate bodies;
@2|0|T|A company with spare cash
F Applicant = Foreign car maker with spare cash ; Wants = Small stakes in listed Indian companies ; Regulated = No
Q Which licence fits?
+ FPI, Category II
- FPI, Category I :: A corporate body that isn't regulated is Category II.
- FVCI :: That is for venture investing, mostly unlisted.
- None. A company can only do FDI :: Corporate bodies can register as FPIs.
W Corporate bodies are named in Category II.
%fpireg Regulation 5(a)(iii) :: Appropriately regulated entities such as insurance or reinsurance entities, banks,
@3|0|T|A bank with its own money
F Applicant = Foreign bank, regulated at home ; Money = Its own ; Wants = Listed Indian shares
Q Which FPI category fits?
+ Category I
- Category II, as banks are corporate bodies :: Regulated banks are named in Category I.
- Category II, unless a government owns it :: Regulation is the test here, not ownership.
- Neither. Banks can't be FPIs :: They can.
W Regulated banks, insurers, asset managers and the like are Category I.
%=ONB/CLT/113
@3|1|T|The same bank, its clients' money
F Applicant = Foreign bank, regulated at home ; Money = Belongs to its private clients ; Wants = Listed Indian shares for them
Q Which FPI category fits this registration?
+ Category II
- Category I, as the bank is regulated :: That is for its own money.
- Category I, if the clients are rich :: Wealth isn't the test.
- None. It can't invest for clients :: It can, on conditions.
W A regulated entity investing for its clients registers in Category II for that.
@3|1|C|A company on the client list
F FPI = Foreign bank, Category II, investing for clients ; Clients = Two families and a trading company ; Bank = "All three passed our KYC"
Q Which client can't be in this registration?
+ The trading company
- The two families :: Family offices and individuals are allowed.
- None. All passed KYC :: KYC isn't the only condition.
- All three. Only funds are allowed :: It is the other way round.
W Clients of such an FPI can only be individuals and family offices.
%=ONB/CAT/105
@3|1|T|Whose manager is it?
F Fund A = Unregulated, its manager is a Category I FPI in the US ; Fund B = Unregulated, its manager isn't registered as an FPI ; Both from = The Cayman Islands
Q Which can seek Category I through its manager?
+ Only A
- Both, as both have managers :: The manager has to be a Category I FPI.
- Only B :: It is the other way round.
- Neither, as neither is regulated :: A can, through its manager.
W The manager must be from a FATF member country, be a Category I FPI, and take responsibility for the fund.
@3|2|C|The manager won't sign
F Fund = Unregulated ; Manager = Category I FPI from a FATF country ; Responsibility for the fund's acts = Manager refuses to take it
Q Which category is open to the fund through this path?
+ Not Category I. It should look at Category II
- Category I, as the manager qualifies :: The manager also has to take responsibility.
- Category I, for the first three years :: There is no trial period.
- None. It can't be an FPI at all :: Unregulated funds can be Category II.
W Without the manager's undertaking, this way into Category I is closed.
%=ONB/CAT/209
@3|1|N|Seventy-five, or just over
F Applicant = Unregulated company in Jersey ; Owner = Regulated insurer from a FATF country, 76 per cent ; Undertaking = Insurer will sign
Q Does its owner's stake fall short for Category I?
+ No. The owner needs at least 75 per cent
- No. More than half is control :: The test here is 75 per cent ownership.
- No. The undertaking is enough :: Both are needed.
- Yes. The owner needs 100 per cent :: 75 is enough.
W The eligible entity has to own at least 75 per cent, directly or indirectly.
%fpireg Regulation 5(a)(i) :: entities controlled or at least 75% directly or indirectly owned by such
@3|1|T|Sixty per cent, but in control
F Applicant = Foreign investment company ; Owner = Foreign government, 60 per cent, and it controls the company ; Form says = Category II, "below 75"
Q Is the form right?
+ No. Control by itself is enough
- Yes. 75 per cent is needed :: It is control or 75 per cent.
- Yes. Only a government itself fits :: Entities it controls or owns fit too.
- No. Any government share is enough :: It takes control or 75 per cent.
W An entity that the government controls, or owns at least 75 per cent of, is Category I.
@3|1|T|Sixty per cent and no control
F Applicant = Foreign investment company ; Owner = Foreign government, 60 per cent, control lies with others by agreement ; Applicant itself = Not regulated
Q Does it fall outside the government related sub-category?
+ Yes. It has neither control nor 75 per cent
- No. Over half is owned by a government :: The line is 75 per cent.
- No. A government owner is always enough :: Control or 75 per cent is needed.
- Yes. Only central banks fit :: Entities a government controls fit too.
W Both tests fail, so it has to look at another sub-category.
%fpireg Regulation 5(b)(vi) :: Individuals;
@2|0|C|A person, not a firm
F Applicant = Citizen and resident of Japan ; Wants = An FPI licence in their own name ; Desk = "One person can be an FPI"
Q Is the desk right?
+ Yes. Individuals can be Category II FPIs
- No. A person has to use FDI :: Individuals are named in Category II.
- No. A person has to set up a fund :: No fund is needed.
- Yes. Individuals are Category I :: They are Category II.
W Individuals are named in Category II. They also have the route for individuals living abroad.
%=ONB/NRI/106
@3|0|T|An NRI wants the licence
F Applicant 1 = NRI, in their own name ; Applicant 2 = Foreign fund in which NRIs hold 10 per cent in all, none in control
Q Who can be an FPI?
+ Only applicant 2
- Both. Both are abroad :: An NRI can't be an FPI in person.
- Only applicant 1 :: It is the other way round.
- Neither. NRI money is barred :: It is allowed inside a fund, within limits.
W NRIs can be constituents of an FPI within limits. In person they use the individuals' or non-repatriation route.
%=ONB/ELG/755
@3|0|T|Regulated because of its address
F Fund A = Unregulated, set up in GIFT City's financial centre ; Fund B = Unregulated, set up in Mauritius
Q Which is treated as appropriately regulated by its address alone?
+ Only A
- Both, as both are financial centres :: Only the Indian IFSC is named.
- Only B :: It is the other way round.
- Neither. Regulation is never by address :: For an IFSC it is.
W An applicant set up in an IFSC is deemed to be appropriately regulated.
%=ONB/CAT/102
@3|1|C|The bank whose central bank isn't in the club
F Applicant = Foreign bank, regulated by its home banking regulator ; Home central bank = Not a BIS member ; Desk = "No FPI licence at all"
Q Is the desk right?
+ No. It can apply in Category II
- Yes. BIS membership is always needed :: There is a way in without it.
- No. It can apply in Category I :: The circular points it to Category II.
- Yes, unless it becomes an FVCI :: That isn't the answer to this.
W A bank regulated at home whose central bank isn't in the BIS can register in Category II.
%=ONB/CAT/757
@2|0|C|Doing good with the money
F Applicant = Foreign charitable organisation ; Wants = Bonds and listed shares in India
Q Where does it belong?
+ FPI, Category II
- FPI, Category I :: Charities are named in Category II.
- GS-FPI, as it is a charity :: That is for those buying only government bonds.
- FVCI, as it does good :: That is for venture investing.
W Charitable organisations, endowments and foundations are Category II.
%=GSF/TRN/312
@2|1|T|Government bonds and nothing else
F Investor = Foreign fund ; Wants = Only Indian government securities ; Other plans = None
Q Which registration is made for it?
+ FPI, declared as a GS-FPI
- FPI, declared as a SWAGAT-FI :: That is about who the investor is, not what it buys.
- FVCI :: Government bonds aren't venture investing.
- None. Government bonds need no licence here :: It asks to come in as a foreign portfolio investor.
W An applicant that will buy only government securities can declare itself a GS-FPI when it joins.
@3|1|T|Government bonds and one company bond
F Investor = Foreign fund ; Wants = Indian government securities and a few company bonds
Q Is it ruled out as a GS-FPI?
+ Yes. That is for government securities only
- No. Both are bonds :: Company bonds aren't government securities.
- No, if company bonds stay below 10 per cent :: No such share is allowed.
- Yes. Bond buyers can't be FPIs :: They can be ordinary FPIs.
W The label is for those willing to invest only in government securities.
%=GSF/TRN/310
@3|1|C|Changing the label midway
F FPI = Ordinary, holds shares and government bonds ; Wants = To become a GS-FPI ; Plan = "Keep the shares, buy no more"
Q Does the plan work?
+ No. The shares have to be sold first
- Yes. It is future buying that counts :: Other holdings have to go first.
- Yes, for up to a year :: No such time is given.
- No. The change isn't allowed :: It is, after selling the rest.
W The DDP makes sure that everything except government securities has been sold.
%=SWG/ELG/201
@3|1|T|Open to everyone, or only to some
F Fund A = Regulated mutual fund, open to retail investors, diversified ; Fund B = Regulated fund, open only to accredited investors
Q Which can be a SWAGAT-FI in the mutual fund group?
+ Only A
- Both, as both are regulated :: It must be open to retail investors with no such condition.
- Only B :: It is the other way round.
- Neither. Only governments can :: Retail funds like A can.
W The fund has to be open to retail investors without conditions such as being accredited.
@3|2|C|A retail fund with a boss
F Fund = Regulated, open to retail investors ; Portfolio = Common and diversified ; Largest investor = Runs its day-to-day decisions
Q Can it be a SWAGAT-FI?
+ No. Investors may not control daily operations
- Yes. It is open to retail investors :: That is one condition of several.
- Yes. The largest investor may guide it :: Contributors can't have such control.
- No. Mutual funds are left out :: They are included on conditions.
W Contributors can't control the fund's daily operations, and the manager has to be independent of them.
%=SWG/ELG/203
@3|1|T|An insurer's own money
F Insurer A = Invests its own funds, no segregated portfolios ; Insurer B = Runs a segregated portfolio for each large client ; Both = Regulated
Q Which can be a SWAGAT-FI as an insurer?
+ Only A
- Both, as both are regulated :: B has segregated portfolios.
- Only B :: It is the other way round.
- Neither. Insurers are left out :: They are included on conditions.
W The insurer invests its own funds and has no segregated portfolios.
%=SWG/FVC/211
@3|1|C|Two licences, one set of papers
F Investor = SWAGAT-FI registered as an FPI ; Also wants = To back unlisted biotech companies ; Desk = "Start a new application with all papers"
Q What does the desk have wrong?
+ It can add the FVCI licence without more papers
- It has to give up the FPI licence first :: It can hold both.
- It can buy them all as an FPI already :: These are unlisted companies.
- It can't get an FVCI licence at all :: SWAGAT-FIs have that option.
W A SWAGAT-FI that is an FPI can also register as an FVCI without further documents.
%fpireg Regulation 20(1)(d) :: derivatives traded on a recognized stock exchange;
@3|1|T|Futures through which door?
F Investor = Foreign trading firm ; Wants = Index futures on an Indian exchange ; Choices = FDI, FVCI or FPI
Q Which door leads to these?
+ FPI
- FDI, if it takes 10 per cent :: FDI is a stake in a company.
- FVCI, as futures are risky :: Its list has no index futures.
- Any of the three :: Only FPIs have them on their list.
W Derivatives traded on a recognised exchange are on the FPI list.
%=INV/SEC/762
@3|1|T|Three AIFs for one FPI
F Fund 1 = Category I AIF ; Fund 2 = Category II AIF ; Fund 3 = Category III AIF ; Buyer = FPI, using its FPI licence
Q Whose units are on its list?
+ Only fund 3's
- All three, as all are AIFs :: SEBI's FPI list names Category III.
- Only fund 1's :: That fits an FVCI.
- Funds 1 and 2 :: Neither is on the FPI list.
W The FPI list has units of REITs, InvITs and Category III AIFs.
@3|1|T|The same units, another licence
F Units = Category I AIF ; Buyer 1 = FPI, using its FPI licence ; Buyer 2 = FVCI
Q Whose list has these units?
+ Only the FVCI's
- Both lists :: The FPI list names Category III only.
- Only the FPI's :: It is the other way round.
- Neither list :: The FVCI list has Category I.
W FPI list: Category III AIFs. FVCI list: venture capital funds and Category I AIFs.
%fpireg Regulation 20(1)(f) :: Indian Depository Receipts;
@2|0|C|A foreign company, listed in India
F Security = Indian Depository Receipts of a foreign bank ; Buyer = FPI ; Desk = "It's a foreign company, but the FPI list allows it"
Q Is the desk right?
+ Yes. These receipts are on the FPI list
- No. Only Indian companies' shares are :: The receipts are named on their own.
- No, unless it buys 10 per cent :: That line isn't the test here.
- Yes. An FPI can buy anything listed :: It buys only what is on its list.
W Indian Depository Receipts are named in the FPI list.
%fimd Annex 9 para 2.1 :: An FPI or an NRI or an OCI may purchase, hold or sell IDRs
@3|0|T|Who may hold the receipts?
F Buyer 1 = FPI ; Buyer 2 = NRI ; Buyer 3 = Foreign car maker with no licence ; Wants = Indian Depository Receipts
Q Who is named as a foreign buyer?
+ Buyers 1 and 2
- Only buyer 1 :: NRIs and OCIs are named too.
- All three :: The car maker isn't an FPI, NRI or OCI.
- Only buyer 2 :: FPIs are named too.
W FPIs, NRIs and OCIs may buy, hold or sell them.
%fimd Annex 9 para 3.2 :: IDRs shall not be redeemable into underlying equity shares before the expiry of one year from the date of issue.
@3|0|N|Swapping receipts for shares
F Receipts issued = 1 May 2026 ; Holder asks to swap = 1 February 2027 ; For = The foreign company's shares
Q Is it too early for the swap?
+ Yes. A year has to pass first
- No. Nine months is enough :: It takes one year from issue.
- No. Receipts can be swapped any time :: Not in the first year.
- Yes. They can never be swapped :: They can after a year.
W The receipts can't be redeemed into shares within one year of issue.
%fimd Annex 9 para 1.4 :: IDRs shall be denominated in Indian Rupees only
@2|1|C|Priced in dollars
F Issuer = Foreign company ; Plans = Indian Depository Receipts priced in US dollars ; Reason = "Its shares are in dollars"
Q Is there a problem with this currency?
+ Yes. They are in rupees only
- No, if FPIs are the only buyers :: The buyer doesn't change it.
- No, with the price shown in both :: Rupees is the only currency.
- Yes. They have to be in the issuer's currency :: It is the rupee.
W Indian Depository Receipts are denominated only in rupees.
%fimd Annex 8 para 1.1 :: Depository Receipts can be issued against any security or unit in which a person resident outside India is allowed to invest
@3|2|T|Indian or not?
F Paper A = Issued in India against a foreign company's shares ; Paper B = Issued abroad against an Indian company's shares ; Client = Wants to hold an Indian company from abroad
Q Which paper fits the client?
+ Paper B, a depository receipt
- Paper A, an Indian Depository Receipt :: That stands for a foreign company's shares.
- Either. Both are receipts :: They stand for different companies.
- Neither. It has to use FDI :: Receipts abroad are a way in.
W Depository receipts abroad stand for Indian securities. Indian Depository Receipts stand for foreign shares.
%fimd Annex 8 para 1.4 :: The aggregate of eligible instruments which may be issued or transferred to foreign depositories, along with eligible instruments already held by persons resident outside India, shall not exceed the limit on foreign holding
@3|2|N|Room for receipts
F Company's foreign limit = 49 per cent ; Foreigners hold = 41 per cent ; Planned receipts abroad = Against 7 per cent
Q Is the plan over the limit?
+ No. There is room for 8 per cent
- No. Receipts aren't foreign holding :: The shares behind them count.
- No. Each route has its own 49 :: All are added.
- Yes. There is room for 5 per cent :: 49 less 41 is 8.
W Shares behind receipts are added to other foreign holdings.
%fimd Annex 5 para 1.2 :: is permitted to contribute to the capital of an LLP operating in sectors/ activities where foreign investment up to 100 percent is permitted under automatic route and there are no FDI linked performance conditions.
@3|1|T|A hundred per cent, with strings
F Target = Indian LLP ; Sector = 100 per cent foreign money allowed, automatic, but with performance conditions ; Investor = Foreign company
Q Can it join the LLP?
+ No. The conditions rule it out
- Yes. The sector allows 100 per cent :: It also has to be free of performance conditions.
- Yes, up to 49 per cent :: No such share is given.
- No. Foreigners can't join LLPs :: They can in the right sectors.
W The sector has to allow 100 per cent, by the automatic route, with no performance conditions.
%fimd Annex 5 para 1.5 :: A company having foreign investment, engaged in a sector where foreign investment up to 100 percent is permitted under the automatic route and there are no FDI linked performance conditions, can be converted into an LLP under the automatic route.
@3|1|C|From company to LLP
F Company = 60 per cent foreign owned ; Sector = 100 per cent automatic, no conditions ; Wants = To become an LLP ; Lawyer = "No need to ask the Government"
Q Is the lawyer right?
+ Yes. This can use the automatic route
- No. Every change of form needs approval :: Not in such a sector.
- No. Foreign owners have to leave first :: They needn't.
- Yes. No change of form ever needs approval :: The sector and its conditions decide.
W In such a sector the company can become an LLP under the automatic route.
%fimd Annex 5 para 1.3 :: Investment by way of ‘profit share’ will fall under the category of reinvestment of earnings.
@3|1|C|Profit left in the LLP
F Foreign partner = Has a share of profit ; Decision = Leaves it in the LLP as capital ; Desk = "Not foreign investment, no money came in"
Q How is it seen?
+ As reinvested earnings
- As a loan to the LLP :: Profit share is treated as reinvested earnings.
- As portfolio investment :: That is for listed companies.
- As nothing at all :: It has its own label.
W Investment by way of profit share counts as reinvestment of earnings.
%fimd Annex 4 Part B para 1.1 :: An NRI or an OCI is permitted to invest, on a non-repatriation basis, by way of contribution to the capital of a firm or a proprietary concern in India.
@3|1|T|A share in a family shop
F Target = A family's partnership firm, not an LLP ; Investor A = NRI, money stays in India ; Investor B = Foreign company
Q Who has this route?
+ Only investor A
- Both, as firms are like LLPs :: This route is for NRIs and OCIs.
- Only investor B :: It is the other way round.
- Neither. Firms can't take money from abroad :: NRIs and OCIs can put it in.
W NRIs and OCIs can put capital into a firm or proprietary concern on a non-repatriation basis.
%fimd Annex 4 Part B para 3.1 :: The disinvestment proceeds should be credited only to the NRO account of the person concerned
@3|1|C|Leaving the family shop
F Investor = NRI, partner in a firm on a non-repatriation basis ; Paid from = NRE account ; Now = Leaves and is paid out
Q Where does the money go?
+ To the NRO account
- To the NRE account it came from :: The account used at the start doesn't matter.
- To a bank account abroad :: This money isn't free to leave this way.
- To either NRE or NRO :: Only NRO.
W On this route the money goes only to the NRO account.
%fimd Annex 4 para 1.3 :: cannot invest in equity instruments or units of a Nidhi company or a company engaged in agricultural/ plantation activities or real estate business
@3|2|T|Like a resident, but not quite
F Investor = OCI, non-repatriation basis ; Company A = Makes furniture ; Company B = Runs a plantation
Q Which can this OCI buy into by this route?
+ Only A
- Both, as it counts as domestic money :: A few businesses are still shut.
- Only B :: It is the other way round.
- Neither. OCIs need approval :: Not for A.
W Even here, nidhi companies, plantations, farming, real estate business and trading in development rights are shut.
%fimd Annex 11 para 1.1 :: A permissible holder as defined under the FEM (NDI) Rules, 2019 may purchase or sell equity Shares of a public company which is listed or to be listed on an International Exchange
@3|1|T|Listed in GIFT City
F Company = Indian public company, listing its shares on an international exchange ; Buyer = Permissible holder abroad ; Has = No FPI licence
Q Is there a route for this purchase?
+ Yes. The rules have one for these listings
- No. Every listed share needs an FPI licence :: This route has its own rule.
- No. Indian companies can't list there :: Public companies can.
- Yes, but only through an FVCI :: No such licence is asked for.
W A permissible holder may buy or sell such shares on an international exchange.
%fimd Annex 11 para 2.1.2 :: through banking channels to a foreign currency account of the Indian company
@3|1|C|Paid without touching rupees
F Company = Indian, listing on an international exchange ; Buyers pay into = Its foreign currency account ; Desk = "The money needn't come to India"
Q Is the desk right?
+ Yes. This account is one of the allowed ways
- No. FDI money is always turned into rupees :: These listings have their own payment rule.
- No. It has to come within 60 days :: No such step is given here.
- Yes. Any account of any owner is fine :: It has to be the company's own, held under the rules.
W Money can come to India or go to the company's foreign currency account.
%=RTE/IND/006
@3|1|T|The exchange or the founder?
F Investor = Individual living in France, not of Indian origin ; Deal 1 = 1 per cent of a listed company, on the exchange ; Deal 2 = 1 per cent of an unlisted company, from its founder
Q Which deal fits the route for individuals abroad?
+ Only deal 1
- Both, as both are 1 per cent :: The route is for listed companies on an exchange.
- Only deal 2 :: It is the other way round.
- Neither. It is only for NRIs :: Since June 2026 it is for any individual abroad.
W Deal 2 is an unlisted company, so it is FDI.
%=RTE/IND/004
@3|2|T|Same person, two passports
F Buyer = Moved from Pune to Toronto in 2010 ; Passport = Changed from Indian to Canadian ; Card = Holds an OCI card ; Desk = "An OCI can still use the individuals' route"
Q Is the desk right?
+ Yes. The route covers every individual abroad
- No. Only Indian citizens have it :: OCIs and others living abroad have it too.
- No, unless the money stays in India :: That is another route, also open to OCIs.
- Yes. An OCI is treated as a resident :: Not on a repatriation basis.
W The route covers an individual living abroad, including an NRI or OCI.
%=RTE/AIF/005
@3|1|T|A share or a unit?
F Investor = Foreign company with no Indian licence ; Paper A = Units of an Indian AIF ; Paper B = 2 per cent of a listed company on the exchange
Q Which can it buy without an FPI licence or control of the company?
+ Only A
- Both :: On the exchange FDI needs control of the company.
- Only B :: It is the other way round.
- Neither :: Units of investment vehicles have their own route.
W A foreign investor may buy units of investment vehicles, such as AIFs, REITs and InvITs.
%=RTE/LLP/009
@3|0|T|Three foreign investors at the LLP's door
F Investor 1 = Foreign company ; Investor 2 = FPI ; Investor 3 = FVCI ; Target = LLP in a fully open sector
Q Who can put in capital?
+ Only investor 1
- All three :: FPIs and FVCIs are kept out.
- Investors 1 and 3 :: The FVCI is kept out too.
- None :: An ordinary foreign company can.
W An FPI or an FVCI can't contribute to an LLP's capital.
%=RTE/FPI/001
@3|1|C|Nine per cent and a board seat
F Investor = FPI with no group ; Holds = 9 per cent of a listed company ; Company offers = A board seat ; Desk = "A board seat makes it FDI"
Q What decides whether it is portfolio or FDI?
+ The size of the stake
- The board seat :: The definition looks at the percentage.
- How long the shares are held :: Time isn't in the definition.
- What the investor calls it :: The definition decides.
W Below 10 per cent of a listed company, fully diluted, is portfolio investment. A board seat can matter under other rules, such as takeovers.
%=RTE/FDI/002
@3|2|C|Listed next month
F Company = Unlisted today, IPO next month ; Investor = Foreign fund ; Buys today = 3 per cent from the company
Q What is today's purchase?
+ FDI, as it is unlisted today
- Portfolio investment, as it is under 10 per cent :: That applies to listed companies.
- Portfolio investment, as it will soon be listed :: It is judged as it stands.
- Neither, until the shares are listed :: It is already foreign investment.
W Any stake in an unlisted company is FDI.
%=RTE/DBT/012
@3|1|T|The word "may"
F Paper A = "May convert into shares in year 3" ; Paper B = "Half must convert in year 3, half is repaid" ; Buyer = Foreign company, not an FVCI or FPI ; Both = Fully paid debentures
Q Which goes by the borrowing rules?
+ Both. Neither has to convert in full
- Only A. B has to convert :: Only half of B has to.
- Only B. A can turn into shares :: "May" isn't enough.
- Neither. Both can become shares :: They have to convert fully to count as equity.
W Debentures that needn't convert fully are debt for these rules.
%=AIF/INV/001
@2|1|T|Eighty lakh to place
F Client = Resident Indian, not accredited ; Money = ₹80 lakh ; Choices = AIF, PMS
Q Which door is open on the amount alone?
+ PMS
- AIF :: An ordinary AIF investor needs ₹1 crore.
- Both :: The AIF minimum is higher.
- Neither :: PMS starts at ₹50 lakh.
W Usual minimums: AIF ₹1 crore, PMS ₹50 lakh.
@2|1|T|A crore and twenty lakh
F Client = Resident Indian, not accredited ; Money = ₹1.2 crore ; Wants = A share of a common pool backing start-ups
Q Where does this client fit?
+ An AIF
- A PMS :: It is run for each client separately, not as a pool.
- A mutual fund :: Start-up investing in private isn't its field.
- None. It takes ₹10 crore :: The AIF minimum is ₹1 crore.
W An AIF pools money from investors who each bring ₹1 crore or more.
%=AIF/INV/003
@3|0|T|An accredited investor with sixty lakh
F Client = Accredited investor ; Money = ₹60 lakh ; Wants = An AIF ; Desk = "₹60 lakh is fine here"
Q Is the desk right?
+ Yes. That minimum isn't for accredited investors
- No. Everyone needs ₹1 crore :: Accredited investors are let off.
- Yes. The minimum is ₹25 lakh for them :: That is for the manager's own staff.
- No. ₹60 lakh fits only a PMS :: It can go into an AIF too.
W The ₹1 crore minimum doesn't apply to an accredited investor.
%=AIF/INV/002
@3|1|T|Staff money
F Investor A = Employee of the AIF's manager, ₹30 lakh ; Investor B = Director of the AIF itself, ₹30 lakh ; Accredited = Neither
Q Who can invest this much in the AIF?
+ Both. ₹25 lakh is enough for them
- Only A :: The AIF's own directors are covered too.
- Only B :: The manager's employees are covered too.
- Neither. ₹1 crore applies to all :: These people have a lower minimum.
W ₹25 lakh is for employees or directors of the AIF or of its manager.
%=AIF/SOC/155
@3|1|C|A thousand rupees in an AIF
F Investor = Individual, ₹5,000 ; Fund = Social impact fund that buys only securities of non-profits listed on a social stock exchange ; Desk = "₹5,000 is enough for this one"
Q Is the desk right?
+ Yes. This fund starts at ₹1,000
- No. All AIFs need ₹1 crore :: This kind is different.
- Yes. Social funds have no minimum :: They have one, a small one.
- No, unless the investor is accredited :: The type of fund makes the difference here.
W For this kind of social impact fund an individual's minimum is ₹1,000.
%=AIF/ANG/162
@3|0|T|Angel money
F Investor A = Accredited, ₹15 lakh ; Investor B = Accredited, ₹2 crore ; Wants = To join an angel fund
Q Who can join?
+ Both. No minimum is set per investor
- Only B. It takes ₹1 crore :: That is for ordinary AIF investors.
- Only A. Larger sums go to other AIFs :: No such upper limit is set for an investor.
- Neither. It takes ₹25 crore :: That is the most an angel fund puts in one company.
W Angel funds raise money only from accredited investors, and have no minimum per investor.
%=AIF/SSF/173
@3|1|T|Loans gone bad
F Fund's plan = Buy only stressed loans and similar assets ; Choices = Venture capital fund, special situation fund, Category III fund
Q Which kind of AIF is it?
+ Special situation fund
- Venture capital fund :: That backs young unlisted companies.
- Category III fund :: That is for complex trading strategies.
- None. AIFs can't buy bad loans :: This kind can.
W A special situation fund is a Category I AIF that invests in special situation assets.
%=AIF/CAT/031
@3|1|T|Borrowing to trade
F Fund A = Uses borrowing and derivatives to trade ; Fund B = Buys unlisted companies, borrows only for short gaps
Q Which is a Category III AIF?
+ Only A
- Both, as both borrow :: Borrowing for short gaps isn't leverage for trading.
- Only B :: It is the other way round.
- Neither. AIFs can't borrow :: Category III can use leverage.
W Category III funds use diverse or complex trading strategies and may employ leverage.
%=AIF/TEN/135
@3|1|T|A door that stays open
F Manager wants = An AIF that takes and returns money all year ; Choices = Category I, II or III
Q Which can be open-ended?
+ Only Category III
- Only Category II :: Categories I and II are close-ended.
- All three :: Categories I and II are close-ended.
- None. All AIFs are close-ended :: Category III can choose.
W Category III schemes may be open-ended or close-ended.
%=AIF/VCF/150
@3|1|C|Venture capital fund or not?
F Fund says = "We are a venture capital fund" ; In unlisted shares of venture companies or SME listings = 60 per cent ; Rest = Large listed companies
Q What is wrong with the label?
+ The rule asks for at least 75 per cent there
- The rule asks for all of it there :: 75 per cent is enough.
- It can't hold any listed shares :: SME listings, and a smaller part elsewhere, are possible.
- Nothing. More than half is enough :: The line is 75 per cent.
W A venture capital fund puts at least 75 per cent of its investable funds there.
%=AIF/CT2/159
@3|1|T|Better or worse than A
F Fund = Category II AIF ; Bond 1 = Listed, rated AA ; Bond 2 = Listed, rated A+
Q Which counts towards what the fund mainly invests in?
+ Neither. Both are rated above A
- Both. Both are listed bonds :: Listed debt counts only if rated A or below.
- Only bond 1 :: AA is above A.
- Only bond 2 :: A+ is above A.
W A Category II fund invests mainly in unlisted securities or listed debt rated A or below.
%=AIF/COI/179
@3|1|T|A second helping of one company
F Investor A = Accredited investor in a Category II AIF ; Investor B = Not accredited, in the same AIF ; Both want = More of one company the AIF holds, through its co-investment scheme
Q Who can join the scheme?
+ Only A
- Both, as both are in the AIF :: The scheme is only for accredited investors.
- Only B :: It is the other way round.
- Neither. It needs a PMS :: A scheme under the AIF rules exists too.
W Only accredited investors of the AIF can join a co-investment scheme.
%=PMS/COI/147
%=PMS/MIN/001
@2|1|T|Forty-nine and a half
F Client = Ordinary client, not accredited ; Brings = Shares worth ₹30 lakh and ₹19.5 lakh in cash ; Wants = A PMS, not the PRIM kind
Q Is it too little?
+ Yes. It is ₹50,000 short
- No. Shares and cash are counted apart :: They are added.
- No. ₹25 lakh is enough :: That is for PRIM.
- Yes. It has to be all in cash :: Shares count.
W Funds and securities are added, and have to reach ₹50 lakh.
%=PMS/PRM/024
@3|1|T|Thirty lakh, twice asked
F Client = Not accredited, ₹30 lakh ; Date = May 2027 ; Service A = Ordinary PMS ; Service B = PRIM manager
Q Which can take the client?
+ Only B
- Both :: An ordinary PMS needs ₹50 lakh.
- Only A :: It is the other way round.
- Neither. It takes ₹1 crore :: That is for AIFs.
W From 1 April 2027 the PRIM kind starts at ₹25 lakh, and the ordinary PMS stays at ₹50 lakh.
%=MFU/SIF/199
@3|1|T|Between a mutual fund and a PMS
F Client = Ordinary investor, not accredited ; Money = ₹12 lakh ; Wants = More than a usual mutual fund scheme can do
Q Which has a minimum this client meets?
+ A specialised investment fund
- A PMS :: It takes ₹50 lakh.
- An AIF :: It takes ₹1 crore.
- None of them :: ₹10 lakh is enough for this one.
W A specialised investment fund, run by a mutual fund, starts at ₹10 lakh.
@3|0|T|Below ten lakh
F Client A = Accredited, ₹6 lakh ; Client B = Not accredited, ₹6 lakh ; Both want = A specialised investment fund
Q Who can invest?
+ Only A
- Both. It is a mutual fund product :: It has its own minimum of ₹10 lakh.
- Only B :: It is the other way round.
- Neither. ₹10 lakh applies to all :: Accredited investors are let off.
W The ₹10 lakh minimum doesn't apply to an accredited investor.
%=MFU/DEF/102
@2|1|T|Bought like a share
F Client wants = A mutual fund scheme it can buy and sell on the exchange all day ; Listing = Must be compulsory
Q Which kind of scheme is it?
+ An exchange traded fund
- An open-ended debt scheme :: Its units needn't be traded on an exchange.
- A liquid scheme :: Its units needn't be traded on an exchange.
- A specialised investment fund :: Listing isn't what defines it.
W An exchange traded fund's units have to be listed and traded on an exchange.
%=PMS/MIN/008
@3|0|T|Twenty lakh in a PMS
F Client A = Accredited, ₹20 lakh ; Client B = Not accredited, ₹20 lakh ; Both want = An ordinary PMS
Q Whom can the manager take?
+ Only A
- Neither. ₹50 lakh applies to all :: Accredited investors are let off.
- Both, with a signed waiver :: No waiver is provided for B.
- Only B :: It is the other way round.
W The minimum doesn't apply to an accredited investor, with disclosures and agreed terms.
%=PMS/DEF/103
@3|1|C|Accredited isn't always "large value"
F Client = Accredited investor ; PMS account = ₹7 crore ; Desk = "Not enough for the large value terms"
Q Is the desk right?
+ Yes. That label starts at ₹10 crore
- No. Being accredited is enough :: The amount counts too.
- No. It starts at ₹5 crore :: It starts at ₹10 crore.
- Yes. That label is only for AIFs :: The PMS rules have one too.
W A large value accredited investor is accredited and has at least ₹10 crore with the manager.
%=AIF/ACC/108
@3|1|T|The same label, a different sum
F Investor = Accredited, ₹15 crore ; In a PMS = Large value starts at ₹10 crore ; Now wants = A large value fund for accredited investors, an AIF
Q Does ₹15 crore make them a large value investor in the AIF?
+ No. The AIF label starts at ₹25 crore
- Yes. ₹10 crore is the line everywhere :: That is the PMS line.
- Yes. ₹1 crore is enough for an AIF :: That is the ordinary minimum.
- No. The AIF label starts at ₹70 crore :: It is ₹25 crore.
W Large value means ₹10 crore in a PMS and ₹25 crore in an AIF.
%=AIF/ACC/107
@3|1|T|One investor who isn't accredited
F Fund = Wants to be an "accredited investors only" AIF ; Investors = 40 accredited, 1 not accredited and not linked to the manager
Q Can it use the label?
+ No. Every outside investor has to be accredited
- Yes. More than 95 per cent are :: The rule leaves no such room.
- Yes, if the one invests ₹25 crore :: The amount doesn't change it.
- No. The manager's staff have to be too :: They are left out of the test.
W Every investor, other than the manager, sponsor and their people, has to be accredited.
%=AIF/BOR/148
@3|1|T|Who may borrow to invest?
F Fund 1 = Category I AIF ; Fund 2 = Category II AIF ; Fund 3 = Category III AIF ; Plan = Borrow to buy more
Q Which can do this?
+ Only fund 3
- All three, with investors' consent :: Categories I and II can't borrow to invest.
- Funds 2 and 3 :: Category II can't borrow to invest.
- None :: Category III can, within a limit.
W A Category III fund can use leverage with its investors' consent and up to a limit.
%=AIF/SSF/174
@3|1|T|A fund buying another fund
F Buyer = Category II AIF ; Wants = Units of a special situation fund ; Argues = "AIFs can invest in AIFs"
Q Will the special situation fund take the money?
+ No. It takes no other AIF but its own kind
- Yes. AIFs can invest in AIFs :: This kind has its own rule.
- Yes, if it brings ₹10 crore :: The amount doesn't change it.
- No. It takes only foreign money :: That isn't the rule.
W Of AIFs, only another special situation fund can invest in it.
%=AIF/ANG/165
@3|1|N|Too much for an angel fund
F Start-up wants = ₹30 crore from one investor ; Offered by = An angel fund ; Alternative = A venture capital fund
Q Why can't the angel fund give it all?
+ It can put at most ₹25 crore in one company
- It can put at most ₹10 crore in one company :: The most is ₹25 crore.
- It can't invest in start-ups :: That is what it does.
- It needs the Government's approval :: It doesn't.
W An angel fund puts ₹10 lakh to ₹25 crore in one company.
%=INV/ELG/401
@3|1|C|A flat in Mumbai
F Investor = FPI ; Wants = Property income in India ; Idea 1 = Buy a flat ; Idea 2 = Buy units of a REIT
Q Which idea fits the FPI list?
+ Only idea 2
- Both. Both are property :: A flat isn't a security on the list.
- Only idea 1 :: It is the other way round.
- Neither. FPIs can't touch property :: REIT units are on the list.
W The list has units of REITs, not land or buildings.
%=RTE/IND/008
@3|1|T|Deemed domestic, and what it costs
F Investor = NRI ; Choice A = Non-repatriation, no percentage limit ; Choice B = Repatriation, with limits ; Need = Take the sale money abroad freely
Q Which choice serves the need?
+ Choice B
- Choice A, as it has no limits :: Its money isn't free to go abroad.
- Either. Both let the money leave :: A doesn't in the same way.
- Neither. NRI money can't leave :: Under B it can, after tax.
W No limits, but the money stays in India: that is the trade in choice A.
%=RTE/FDI/007
@3|1|C|Which door in an IPO?
F Investor = FPI with a fund group ; IPO bid = Would give the group 11 per cent after the issue ; Desk = "The 10 per cent line counts in an IPO too"
Q Is the desk right?
+ Yes. Portfolio means under 10 per cent here too
- No. Public offers have no such limit :: The limit applies after the IPO as well.
- No. It starts once the shares are listed :: It applies to the allotment too.
- Yes. In an IPO the line is even lower, 5 per cent :: It is 10 per cent here too.
W The 10 per cent line counts for shares got in a public offer too.
%=FDI/DEF/104
@3|1|N|One cap for all doors
F Sector's foreign limit = 74 per cent ; FDI = 60 per cent ; FPIs = 10 per cent ; FVCI wants = 5 per cent of new shares
Q Is this too much?
+ Yes. Only 4 per cent is left
- No. FVCIs are outside the limit :: The limit adds all foreign investment.
- No. Each route has its own 74 :: There is one limit for all.
- Yes. Only 1 per cent is left :: 74 less 70 is 4.
W All kinds of foreign investment are added for the sector's limit.
%=FDI/DEF/102
@3|1|C|Held in a resident's name
F Shares are held in the name of = A resident Indian ; Real owner = A foreign fund ; Company = "No foreign investment here"
Q How is the holding treated?
+ As foreign investment
- As domestic, as a resident holds it :: The real owner decides.
- As domestic, until it is sold :: It counts from the start.
- As portfolio investment in every case :: The size and the company decide which kind.
W Shares held by a resident for a foreign beneficial owner count as foreign investment.
%=RTE/FDI/010
@3|1|T|The owner buys more
F Owner A = Took 30 per cent and control under the takeover rules, still in control ; Owner B = 30 per cent, bought from a founder, no control ; Both want = 1 per cent more on the exchange as FDI
Q Who can?
+ Only A
- Both, as both are over 10 per cent :: Buying on the exchange needs control under the takeover rules.
- Only B :: It is the other way round.
- Neither. FDI never buys on the exchange :: A can.
W The investor must have taken control under the takeover rules and still hold it.
%=RTE/FVC/003
@3|2|T|Which door for an unlisted biotech?
F Investor A = FVCI ; Investor B = FPI ; Target = Shares of an unlisted biotech company, IPO not planned
Q Whose own licence covers this purchase?
+ Only A's
- Both :: The FPI list has shares listed or about to be listed.
- Only B's :: It is the other way round.
- Neither. Only FDI can :: The FVCI route covers this sector.
W Biotechnology is on the FVCI sector list, and the company is unlisted.
%=RTE/IND/006
@3|1|N|Eight per cent for one person
F Investor = Individual living in Spain, not of Indian origin ; Company = Listed ; Wants = 8 per cent, on the exchange ; Control = None
Q Is this too much for the route for individuals abroad?
+ No. One person stays below 10 per cent
- No. Up to 24 per cent is fine :: That is for all such individuals together.
- No, with a company resolution :: That doesn't lift one person's limit.
- Yes. One person stays below 5 per cent :: The line is 10 per cent.
W One individual's holding has to stay under 10 per cent, and all such individuals together within 24 per cent.
%=RTE/FVC/014
@3|1|T|A start-up label changes the answer
F Company = Clothing chain, unlisted ; In 2026 = A recognised start-up ; Suppose in 2036 = No longer one ; Buyer = FVCI
Q When can the FVCI buy its new shares?
+ Only while it is a start-up
- At both times, as it is unlisted :: Clothing isn't on the sector list.
- Only after it stops being a start-up :: It is the other way round.
- At neither time :: A start-up can be in any sector.
W Without the start-up label the sector list applies, and clothing isn't on it.
%=RTE/FDI/007
@3|1|T|Ten on the dot
F Investor A = 10.00 per cent of a listed company ; Investor B = 10.01 per cent of a listed company ; Both = Fully diluted
Q Who holds portfolio investment?
+ Neither. Both have reached 10 per cent
- Only A, as ten isn't above ten :: Portfolio means less than ten.
- Both, as the line is 26 per cent :: The line is 10.
- Only B :: B is further over the line.
W Portfolio is less than 10 per cent. FDI is 10 per cent or more.
%=AIF/COI/181
@3|1|C|Two AIF ideas that don't mix
F Fund = Angel fund ; Manager's plan = Launch a co-investment scheme next to it ; Reason = "Every Category I fund can"
Q Is the reason right?
+ No. Angel funds are left out
- Yes. An angel fund is a Category I AIF :: It is, but it is the exception.
- Yes, if all investors are accredited :: They already are, and it is still barred.
- No. Only Category III funds can :: The schemes are for Categories I and II.
W An angel fund can't launch a co-investment scheme.
%=PMS/INV/139
@3|1|T|Derivatives in a PMS
F Client wants = Hedging with derivatives in a portfolio ; Contract 1 = Traded on an exchange ; Contract 2 = Private, with a bank ; Date = May 2027
Q Which can the portfolio manager use?
+ Only contract 1
- Both, if the client agrees :: The rule names exchange traded ones.
- Only contract 2 :: It is the other way round.
- Neither :: Exchange traded ones are allowed.
W A portfolio manager may invest in exchange traded derivatives.
%=AIF/CT3/160
@3|1|T|Same strategy, another home
F Strategy = Shares, derivatives and complex products in one pool ; Offered as = A Category II AIF ; Investors = ₹1 crore each
Q Where does this strategy belong?
+ In a Category III AIF
- In a Category I AIF :: That is for start-ups, small firms, social and infrastructure funds.
- In a PMS :: It is a pool, not separate portfolios.
- Where it is. Category II allows all :: Trading in complex products is Category III.
W Category III funds may use shares, derivatives, other AIFs' units and complex products.
%=MFU/DEF/101
@3|1|N|An equity fund by name
F Scheme says = "Equity scheme" ; In shares and similar = 60 per cent ; Rest = Bonds
Q Is the label right?
+ No. It takes at least 65 per cent
- Yes. More than half is enough :: The line is 65 per cent.
- No. It takes at least 80 per cent :: It is 65 per cent.
- Yes. The name is the manager's choice :: The rules define it.
W An equity oriented scheme has at least 65 per cent in equity and related instruments.
%fimd Para 2.9 :: less than 10 percent of the paid-up value of each series of equity instruments of a listed Indian company.
@3|2|T|Same paper, two series
F Company = Listed ; Buyer = FPI ; Holds of series A = 8 per cent ; Holds of series B = 9 per cent
Q Is either series over the portfolio line?
+ No. Each series is tested alone
- Yes. Together they make 17 per cent :: Series aren't added for this test.
- Yes. Series B is too close to 10 :: Under 10 is under 10.
- No. Series have no line at all :: Each has a 10 per cent line.
W The test is under 10 per cent of each series.
%fimd Annex 2 para 1.4 :: In case the total holding of an FPI increases to 10 percent or more of the total paid-up equity capital on a fully diluted basis
@3|0|T|Ten per cent, two ways to get there
F Holder = FPI ; Way A = Bought more shares, now 10.5 per cent ; Way B = Buyback by the company, now 9.8 per cent
Q In which case can the holding become FDI?
+ Only way A
- Both, as the share went up in both :: In B it is still under 10 per cent.
- Only way B :: It is the other way round.
- Neither. An FPI's holding is never FDI :: At 10 per cent or more it can be.
W At 10 per cent or more the FPI's holding is reclassified as FDI, on SEBI's conditions and with the reports made.
%fimd Para 6.12.1 :: the nature of investment (FDI or FPI) shall remain the same as that of original investment against which rights were issued;
@3|0|T|Rights on an FDI holding
F Holder = Foreign company, 14 per cent of a listed company as FDI ; Event = Takes up its rights shares ; Desk = "Bought through the exchange system, so portfolio"
Q What are the new shares?
+ FDI, like the holding they came from
- Portfolio investment, as the company is listed :: The original holding decides.
- Portfolio investment until they pass 10 per cent :: They follow the original holding.
- A new class that needs approval :: Rights shares keep the same nature.
W Rights shares keep the nature of the original investment.
%fimd Para 6.12.2 :: exercising a right which was issued when he/ she was a person resident in India can hold the equity instruments so acquired on exercising the right on a non-repatriation basis.
@3|0|T|Moved abroad with a right in hand
F Rights issued = While the holder lived in Pune ; Right used = After moving to Oslo ; Desk = "Now abroad, so repatriable"
Q On which basis are the shares held?
+ Non-repatriation
- Repatriation, as the holder is abroad :: The right was issued while resident.
- Whichever the holder picks :: The rule sets it.
- As FDI with approval :: No approval is asked for this.
W A right issued to someone while resident gives shares on a non-repatriation basis.
%fimd Para 6.13.2 :: exercising an option which was issued when he/ she was a person resident in India shall hold the equity instruments so acquired on exercising the option on a non-repatriation basis.
@3|1|T|Two employees, the same stock options
F Employee A = Got options while living in Mumbai, uses them in Dubai ; Employee B = Got options while living in Dubai, uses them in Dubai
Q Whose shares have to be on a non-repatriation basis?
+ Only A's
- Both, as both live in Dubai now :: What matters is where they lived when they got the options.
- Only B's :: It is the other way round.
- Neither, as employees are exempt :: A isn't.
W Options granted while resident lead to shares on a non-repatriation basis.
%fimd Para 6.14.5 :: An NRI or an OCI may acquire convertible notes on a non-repatriation basis in accordance with the instructions at para 6.4
@3|1|C|A start-up note for an OCI
F Investor = OCI, money stays in India ; Paper = Convertible note of a start-up ; Desk = "Notes are only for foreign funds"
Q Is the desk right?
+ No. This basis covers notes too
- Yes. Individuals can't hold them :: NRIs and OCIs can.
- Yes, unless it becomes an FVCI :: No licence is needed.
- No, but it needs RBI's approval :: The route doesn't ask for that.
W NRIs and OCIs may buy start-up convertible notes on a non-repatriation basis.
%fimd Para 6.14.2 :: engaged in a sector where investment by a person resident outside India requires Government approval, can issue convertible notes to a person resident outside India only with such approval.
@3|1|T|A note in an approval sector
F Issuer = Recognised start-up ; Sector = Foreign money needs Government approval ; Plan = Convertible note now, approval when it converts
Q Is the plan right?
+ No. The approval is needed for the note itself
- Yes. A note isn't shares yet :: The rule asks for approval at this stage.
- Yes, if the note is under ₹1 crore :: The amount doesn't change it.
- No. Such a start-up can't issue notes at all :: It can, with approval.
W In an approval sector, the start-up can issue notes to a foreigner only with that approval.
%fimd Para 7.1.4 :: the FPI is required to sell such equity instruments within five trading days after settlement to a person resident in India
@3|1|T|Who can take the extra shares?
F Seller = FPI, its purchase broke the sectoral limit ; Buyer A = Resident Indian fund ; Buyer B = Resident Indian individual, may hold the shares
Q Who can buy the excess to cure this?
+ Either of them
- Only buyer A. It has to be an institution :: The rule asks for an eligible resident, not an institution.
- Only buyer B :: The fund is an eligible resident too.
- Neither. The trade is cancelled :: It is sold on, not cancelled.
W The excess is sold within five trading days after settlement to an eligible person resident in India.
%fimd Para 5.2.6.3 :: Foreign investment in investing companies registered as Non-Banking Financial Companies (NBFCs) with the RBI , will be under 100% automatic route.
@3|1|T|One licence, another route
F Company A = Only holds shares, registered with RBI as an NBFC, not a core investment company ; Company B = Only holds shares, not registered ; Investor = Foreign company
Q Which needs the Government's approval?
+ Only B
- Both, as both only hold shares :: A's registration opens the automatic route.
- Only A :: It is the other way round.
- Neither :: B does.
W Registered as an NBFC: automatic. Not registered, or a core investment company: approval.
%fimd Para 2.6.4 :: Foreign investment is not permitted in Inventory based model of e-commerce.
@3|1|T|Two online sellers
F Company A = Runs a site where other sellers sell ; Company B = Owns the goods and sells them online itself ; Investor = Foreign company
Q Into which can foreign money go?
+ Only A
- Both, as both sell online :: B's model is closed to foreign money.
- Only B :: It is the other way round.
- Neither. Online trade is closed :: The market place model is open.
W The market place model is open, on conditions. The inventory model isn't.
%=FDI/DEF/104
@2|1|T|Which holdings share the sector's limit?
F Holding 1 = FDI ; Holding 2 = FPIs' shares ; Holding 3 = NRI's shares on a repatriation basis ; Question = What counts towards the composite limit?
Q Which count?
+ All three
- Only holding 1 :: The limit is for all foreign investment.
- Holdings 1 and 2 :: Repatriable NRI holdings count too.
- None. Each has its own :: They share one.
W The composite limit covers foreign investment of every kind.
%=RTE/IND/008
@3|1|T|The NRI holding that doesn't count
F Holding A = NRI, repatriation basis ; Holding B = NRI, non-repatriation basis ; Question = Which is seen as resident money?
Q Which is treated like a resident's?
+ Only B
- Both. An NRI is Indian :: The basis decides, not citizenship.
- Only A :: It is the other way round.
- Neither. Both came from abroad :: B is deemed domestic.
W Investment on a non-repatriation basis is deemed domestic.
%=RTE/FVC/003
@3|1|C|Two licences, one company
F Investor = Has FPI and FVCI licences ; Target = Unlisted nanotechnology company, no listing planned ; Desk = "Book it under the FPI licence, it's quicker"
Q What should the desk do?
+ Book it under the FVCI licence
- Book it under the FPI licence :: An unlisted company with no listing planned isn't on that list.
- Book half under each :: The FPI half would still be wrong.
- Refuse. No licence covers it :: The FVCI one does.
W Nanotechnology is on the FVCI list, and the shares aren't listed.
@3|1|T|Now it is listed
F Investor = Has FPI and FVCI licences ; Target = Listed nanotechnology company ; Buying = 1 per cent, existing listed shares on the exchange
Q Which licence is the usual one for this?
+ The FPI licence
- The FVCI licence, as the sector fits :: That list is for securities not listed at the time of issue.
- Neither. It is FDI :: 1 per cent of a listed company is portfolio investment.
- Both together :: A trade goes under one.
W Small stakes in listed companies on the exchange are what the FPI route is for.
%=AIF/ACC/104
@3|1|T|A company that wants to be accredited
F Company A = Net worth ₹60 crore ; Company B = Net worth ₹30 crore, securities market exposure ₹22 crore ; Company C = Net worth ₹30 crore, exposure ₹5 crore
Q Which can be accredited investors on these numbers?
+ A and B
- Only A :: B passes on its market exposure.
- All three :: C fails both tests.
- None. Only people can be accredited :: Companies can be too.
W A company needs a net worth of ₹50 crore or a securities market exposure of ₹20 crore.
%=AIF/ACC/101
@3|1|T|Rich in land
F Person A = Net worth ₹9 crore, ₹4 crore of it in financial assets ; Person B = Net worth ₹9 crore, ₹2 crore of it in financial assets ; Income of both = Low
Q Who passes the net worth test to be accredited?
+ Only A
- Both, as both are above ₹7.5 crore :: A part has to be financial assets.
- Only B :: It is the other way round.
- Neither. Income is needed too :: This test stands by itself.
W Net worth of ₹7.5 crore, with at least ₹3.75 crore in financial assets.
%=PMS/PRM/168
@3|1|T|Which licence can the firm afford?
F Firm = Wants to manage clients' portfolios ; Net worth = ₹3 crore ; Date = After 1 April 2027
Q Which licence fits its net worth?
+ A PRIM licence
- An ordinary portfolio manager's licence :: That needs ₹5 crore.
- Either of them :: The ordinary one needs more.
- Neither. It takes ₹50 crore :: That is for a mutual fund's manager.
W A PRIM manager needs ₹2 crore of net worth. An ordinary portfolio manager needs ₹5 crore.
%=AIF/SOC/157
@3|1|C|A gift, not an investment
F Giver = Company, ₹12 lakh, wants no return ; Receiver = Social impact fund ; Desk = "Take it, a grant can be this small"
Q Is the desk right?
+ Yes. Grants start at ₹10 lakh
- No. ₹1 crore applies to all money :: A grant has its own minimum.
- No. Funds can't take gifts :: This kind can take grants.
- Yes. Grants have no minimum :: They do, ₹10 lakh.
W A social impact fund may accept grants of at least ₹10 lakh.
%=AIF/COI/071
@3|1|C|Two companies, one co-investment scheme
F Investors = Accredited, in a Category II AIF ; Want = To co-invest in two of its companies ; Plan = One co-investment scheme for both
Q What does the plan need?
+ A separate scheme for each company
- Nothing. One scheme can hold both :: Each scheme holds one company.
- A PMS licence for each investor :: Investors don't need a licence.
- A Category III fund :: These schemes sit with Categories I and II.
W Each co-investment scheme invests in only one company.
%=AIF/TEN/011
@3|1|C|Money back any day
F Client wants = To leave whenever they like ; Offered = A Category II AIF ; Seller = "You can redeem any day, it's open-ended"
Q What is wrong with the pitch?
+ Category II funds are close-ended
- Category II funds are only for foreigners :: They aren't.
- Category II funds need ₹10 crore :: The usual minimum is ₹1 crore.
- Nothing. It is the manager's choice :: Only Category III has that choice.
W Categories I and II are close-ended, so an open-ended product is a better fit for this client.
%=PMS/LVA/030
@3|1|T|Nothing but unlisted shares
F Client A = Accredited, ₹12 crore with the manager ; Client B = Ordinary, ₹60 lakh with the manager ; Both want = A PMS wholly in unlisted shares
Q For whom do the 2026 rules allow it?
+ Only A
- Both, as each has a separate portfolio :: This is for large value accredited investors.
- Only B :: It is the other way round.
- Neither. A PMS can't hold unlisted shares :: For A it can go up to 100 per cent.
W For large value accredited investors, up to 100 per cent can be in unlisted securities.
%=PMS/COI/022
@3|1|C|A few listed shares on the side
F Service = Co-investment portfolio management ; Client = Investor in the AIF ; Wants = 80 per cent in the AIF's unlisted companies, 20 per cent in listed shares
Q Does this mix fit the service?
+ No. It has to be all unlisted companies of the AIF
- Yes. Most of it is unlisted :: 100 per cent is asked for.
- Yes, up to 25 per cent can be listed :: No such part is allowed.
- No. It has to be all listed shares :: It is the other way round.
W A co-investment portfolio manager puts all the money in unlisted securities of the AIF's investee companies.
%=MFU/INV/061
@3|1|T|A private company for the scheme?
F Investment = Shares of a company with no plan to list ; Buyer A = Equity mutual fund scheme ; Buyer B = Category II AIF
Q Whose rules fit this purchase?
+ Only B's
- Both, within limits :: A scheme's shares have to be listed or about to be.
- Only A's :: It is the other way round.
- Neither :: Category II funds are made mainly for this.
W A mutual fund scheme buys shares that are listed or to be listed. A Category II AIF invests mainly in unlisted securities.
%=AIF/ANG/167
@3|1|T|Start-up or subsidiary?
F Company A = New firm promoted by a group with ₹900 crore turnover ; Company B = New firm related to a group with ₹350 crore turnover ; Buyer = Angel fund
Q Which can the angel fund back?
+ Neither. Both groups are too large
- Both, as both are new firms :: The group behind them counts.
- Only B, as it isn't promoted by the group :: Being related to it is enough.
- Only A :: Its group is far over the line.
W The start-up can't be promoted by, or related to, a group whose turnover is over ₹300 crore.
%=RTE/CLS/132
@3|0|T|A newer fund of the same kind
F Fund = Registered as an AIF under the 2012 rules, venture capital sub-category ; Investor = Overseas company ; Plan = Buy units
Q Is this fund an investment vehicle under the foreign investment rules?
+ Yes. AIFs are named there
- Yes. Every venture fund is one :: Funds under the 1996 rules aren't.
- No. Only REITs and InvITs are :: AIFs are named too.
- No. Venture funds are always left out :: Only those under the 1996 rules are.
W REITs, InvITs and AIFs are investment vehicles. A fund under the 1996 rules isn't.
%=RTE/CLS/135
@3|1|T|No way out but shares
F Instrument = Preference shares ; Term = Fully paid, must convert into equity shares, no cash option ; Buyer = Overseas company
Q Which rules cover the issue?
+ Foreign investment rules, as conversion is compulsory
- Borrowing rules, as preference shares are always debt :: Only those that needn't fully convert are.
- Borrowing rules, until they have been turned into shares :: They count as equity from the start.
- Whichever of the two sets of rules the company picks :: The terms decide, not the company.
W Preference shares that must fully convert are equity instruments. The others are debt.
%=RTE/CLS/150
@3|2|T|Shares first this time
F Event = Resident sells shares of an unlisted company to a foreign buyer ; Shares moved = 1 June 2026 ; Money received = 1 July 2026 ; FC-TRS filed = 10 August 2026
Q Was the form late?
+ Yes. It was due by 31 July
- Yes. It was due by 1 July :: The form has 60 days, not 30.
- No. It was due by 30 August :: That counts from the money. The shares moved first.
- No. It was due by 30 September :: The days run from the earlier date.
W 60 days run from the transfer or the money, whichever is earlier. Here that is 1 June.
%=RTE/CLS/153
@2|2|T|Units in August, form in October
F Event = AIF issues units to an overseas investor ; Date = 5 August 2026 ; Form InVI filed = 1 October 2026
Q Is anything wrong?
+ Yes. The form was due within 30 days
- Yes. The form should have been FC-GPR :: Units go in Form InVI.
- No. The form was due within 60 days :: It has 30 days from the issue.
- No. The form was due at the year's end :: It has 30 days from the issue.
W An investment vehicle reports units issued abroad in Form InVI within 30 days.
%=RTE/CLS/154
@2|2|T|The form that waited for the agreement
F Event = LLP receives capital from an overseas partner ; Money in = 1 July 2026 ; Form LLP (I) filed = 14 August 2026 ; LLP = "The agreement came on 20 July"
Q Was the form late?
+ Yes. It was due by 31 July
- Yes. It was due by 15 July :: It has 30 days, not two weeks.
- No. It was due by 19 August :: That counts from the agreement. The money counts.
- No. It was due by 30 August :: 60 days is for Form LLP (II).
W An LLP reports capital received in Form LLP (I) within 30 days of receiving the money.
%=RTE/CLS/155
@2|1|T|Receipts, a month and a half later
F Event = Depository receipts issued abroad against Indian shares ; Close of issue = 10 May 2026 ; Form DRR filed = 25 June 2026, by the domestic custodian
Q What is wrong?
+ The date. It was due within 30 days
- The filer. The company has to file :: The domestic custodian files.
- The form. It has to be FC-GPR :: Receipts go in Form DRR.
- Nothing. It was due within 60 days :: It was due within 30.
W The domestic custodian files Form DRR within 30 days of the close of the issue.
%=RTE/CLS/156
@2|2|T|Seven weeks after the note
F Event = Start-up issues a convertible note to an overseas angel ; Date = 1 June 2026 ; Form CN filed = 20 July 2026
Q Was the form late?
+ Yes. It was due within 30 days
- Yes. It was due within 7 days :: It has 30.
- No. It was due within 60 days :: It has 30.
- No. It is due when the note converts :: The issue of the note starts the clock.
W A start-up files Form CN within 30 days of issuing a convertible note to a foreigner.
%=RTE/CLS/158
@2|2|T|The right account
F Investor = FVCI ; Paying for = Shares of an unlisted biotech company ; Paid from = Its foreign currency account in India
Q Can the purchase be paid from this account?
+ Yes. The FVCI route names it
- Yes. Any account of the FVCI will do :: Only two kinds are named, besides money from abroad.
- No. Only a rupee account will do :: The foreign currency account is named too.
- No. Money has to come from abroad each time :: It can also come from these accounts.
W An FVCI can pay from abroad, or from its foreign currency or SNRR account.
%=RTE/CLS/160
@3|1|T|The same NRI, another basis
F Buyer = NRI ; Basis = Repatriation ; Target = New shares of an unlisted company ; Price = Below fair value
Q Is the buyer let off from the pricing rules?
+ No. That is only for non-repatriation
- No. NRIs are never let off :: They are, on a non-repatriation basis.
- Yes. NRIs are let off on every basis :: Only when the money stays in India.
- Yes. Unlisted shares have no pricing rules :: They do for foreign investors.
W The pricing guidelines don't apply to investment on a non-repatriation basis. On a repatriation basis they do.
%=RTE/CLS/161
@3|3|T|Eight rupees above
F Buyer = Overseas company, FDI ; Target = New shares of an unlisted company ; Fair value = ₹100 ; Offer = ₹108
Q Is the price all right under the floor rule?
+ Yes. It is above ₹100
- Yes. FDI has no floor price :: It has one: the fair value.
- No. It has to be exactly ₹100 :: ₹100 is the lowest price, not the only one.
- No. It has to be ₹110 at least :: The floor is the fair value.
W New shares can't go to a foreign investor below the fair value. Above it is fine.
%=RTE/CLS/163
@3|0|T|Bonus shares
F Holder = FPI with 5 per cent of a listed company ; Event = Gets bonus shares ; Desk = "They come from the company, so they are FDI"
Q Is the desk right?
+ No. They stay portfolio investment
- No. Bonus shares aren't foreign investment :: They are, of the same kind as the holding.
- Yes. Anything the company issues is FDI :: They keep the nature of the original holding.
- Yes, until they are sold on the exchange :: They keep the nature of the original holding.
W Rights and bonus shares keep the nature of the original investment, FDI or FPI.
%=RTE/CLS/165
@3|1|T|Not a rupee from abroad
F Fund = Category III AIF ; Investors = All resident Indians ; Manager = "We still buy only what FPIs can"
Q Does the FPI list bind this fund?
+ No. It has no foreign investment
- No. It never binds an Indian fund :: It does once foreign money comes in.
- Yes. It binds every Category III fund :: Only those with foreign investment.
- Yes. It binds every AIF :: It is about Category III funds with foreign investment.
W A Category III AIF with foreign investment can make portfolio investments only in what FPIs are allowed to buy.
%=RTE/CLS/172
@2|0|T|The university's fund
F Applicant = University fund from the United States ; Wants = Listed Indian shares ; Desk = "Category II, it isn't a pension fund"
Q Is the desk right?
+ No. University funds are Category I
- No. University funds can't be FPIs :: They can, in Category I.
- Yes. Only pension funds are Category I :: University funds are named beside them.
- Yes. Universities are treated as companies :: They are named in Category I.
W Pension funds and university funds are Category I.
%=RTE/CLS/178
@3|0|T|A bank nobody supervises
F Applicant = Calls itself a bank ; Regulated or supervised at home = By no one ; Wants = Category I as a regulated entity
Q Does the word "bank" get it in as a regulated entity?
+ No. It has to be regulated
- No. Banks can't be Category I :: Regulated ones can.
- Yes. Every bank is Category I :: Only appropriately regulated ones on this ground.
- Yes, if it invests its own money :: Whose money it is doesn't replace regulation.
W Appropriately regulated banks, insurers, asset managers and the like are Category I.
%=RTE/CLS/183
@3|1|T|Seventy-four
F Applicant = Unregulated company in Jersey ; Owner = Regulated insurer from a FATF country, 74 per cent ; Undertaking = Insurer will sign
Q Does its owner's stake fall short for Category I?
+ Yes. The owner needs at least 75 per cent
- Yes. The owner needs at least 90 per cent :: The line is 75.
- No. The owner needs at least 51 per cent :: The line is 75.
- No. The undertaking makes up for it :: The undertaking is needed on top of the stake.
W The eligible entity has to own at least 75 per cent, directly or indirectly.
%=RTE/CLS/187
@3|1|T|Too much from NRIs
F Applicant = Foreign fund ; NRIs together = 56 per cent of the corpus ; Largest single NRI = 9 per cent ; Resident Indians = None
Q Do the NRIs hold too much?
+ Yes. Together they have to be below 50 per cent
- Yes. Together they have to be below 25 per cent :: 25 per cent is the line for one of them.
- No. Together they have to be below 75 per cent :: The line is 50.
- No. Each of them is below 25 per cent :: The total has its own line.
W One NRI, OCI or resident Indian stays below 25 per cent, and all of them together below 50.
%=RTE/CLS/193
@3|1|T|Sold first, then changed
F FPI = Ordinary, wants to become a GS-FPI ; Shares = All sold last week ; Still holds = Government securities only
Q Do its holdings now fit the change?
+ Yes. Only government securities are left
- Yes. Holdings are never looked at :: The DDP makes sure the rest has been sold.
- No. It has to sell everything it holds :: Government securities can stay.
- No. It has to wait a year after selling :: There is no such wait.
W The DDP makes sure that everything except government securities has been sold.
%=RTE/CLS/198
@3|1|T|A private deal with a bank
F Investor = FPI ; Wants = A private contract with a bank on Indian shares, not traded on any exchange ; Desk = "Derivatives are on the FPI list"
Q Does this contract fit that item on the list?
+ No. It has to be exchange traded
- No. FPIs can't use derivatives :: They can, on a recognised exchange.
- Yes. All derivatives fit :: Only those traded on a recognised exchange.
- Yes. A bank on the other side is enough :: The place of trading is the test.
W Derivatives traded on a recognised exchange are on the FPI list.
%=RTE/CLS/203
@3|1|T|Thirteen months of receipts
F Receipts issued = 1 May 2026 ; Holder asks to swap = 1 June 2027 ; For = The foreign company's shares
Q Can the receipts be swapped now?
+ Yes. A year has passed
- Yes. Receipts can be swapped any time :: Not within a year of issue.
- No. Two years have to pass :: It is one year.
- No. Three years have to pass :: It is one year.
W The receipts can't be redeemed into shares within one year of issue.
%=RTE/CLS/206
@3|2|T|Two per cent too many
F Company's foreign limit = 49 per cent ; Foreigners hold = 41 per cent ; Planned receipts abroad = Against 10 per cent
Q Is the plan over the limit?
+ Yes. There is room for 8 per cent
- Yes. There is room for 5 per cent :: 49 less 41 is 8.
- No. There is room for 49 per cent :: Receipts are added to the other holdings.
- No. Receipts aren't foreign holding :: The shares behind them count.
W Shares behind receipts are added to other foreign holdings.
%=RTE/CLS/212
@3|1|T|A farm of one's own
F Investor = NRI, non-repatriation basis ; Company = Grows vegetables on its own land ; Desk = "This money counts as domestic, so anything goes"
Q Is the desk right?
+ No. Farming companies are shut even here
- No. This money counts as foreign :: It is deemed domestic, but some sectors are still shut.
- Yes. Domestic money has no closed sectors :: Farming, plantations, nidhis and real estate are shut.
- Yes, up to 49 per cent :: No share is allowed.
W Even here, nidhi companies, plantations, farming, real estate business and trading in development rights are shut.
%=RTE/CLS/224
@3|0|T|Sixty lakh, no badge
F Client = Not accredited, no link to the fund ; Money = ₹60 lakh ; Wants = An ordinary AIF ; Desk = "₹60 lakh is fine here"
Q Is the desk right?
+ No. It takes ₹1 crore
- No. It takes ₹2 crore :: It is ₹1 crore.
- Yes. It takes ₹50 lakh :: That is for an ordinary PMS.
- Yes. It takes ₹25 lakh :: That is for the fund's or manager's own staff and directors.
W The ₹1 crore minimum doesn't apply to an accredited investor. This client isn't one.
%=RTE/CLS/225
@3|0|T|The auditor's thirty lakh
F Investor = Partner in the firm that audits the AIF, ₹30 lakh ; Accredited = No ; Desk = "Close to the fund, so ₹25 lakh is enough"
Q Is the desk right?
+ No. The lower minimum is for staff and directors
- No. Even the fund's own staff need ₹1 crore :: Staff and directors need ₹25 lakh.
- Yes. Anyone who works with the fund can use it :: It is for employees and directors of the fund or its manager.
- Yes. ₹25 lakh is the minimum for everyone :: The usual minimum is ₹1 crore.
W ₹25 lakh is for employees or directors of the AIF or of its manager.
%=RTE/CLS/226
@3|1|T|Five thousand, ordinary fund
F Investor = Individual, not accredited, ₹5,000 ; Fund = Category II AIF that lends to companies ; Desk = "AIFs start at ₹1,000 now"
Q Is the desk right?
+ No. That is for one kind of social fund
- No. No AIF takes less than ₹1 crore :: That kind of social impact fund does.
- Yes. The new minimum is for all AIFs :: It is for one kind of social impact fund.
- Yes, for individuals in any AIF :: Only in that kind of fund.
W ₹1,000 is for social impact funds that buy only securities of non-profits listed or registered on a social stock exchange.
%=RTE/CLS/227
@3|0|T|Rich, but no certificate
F Investor = Not accredited, offers ₹5 crore ; Wants = To join an angel fund ; Manager = "At that size it doesn't matter"
Q Can the angel fund take the money?
+ No. The investor has to be accredited
- No. An angel fund takes ₹2 crore at most :: No such limit is set per investor.
- Yes. ₹5 crore is above the minimum :: The size doesn't replace accreditation.
- Yes. Anyone can join an angel fund :: Only accredited investors can.
W Angel funds raise money only from accredited investors.
%=RTE/CLS/231
@3|1|T|Eighty per cent venture
F Fund = Registered as a venture capital fund ; In unlisted shares of venture companies or SME listings = 80 per cent ; Rest = Listed companies
Q Is the venture part large enough for the label?
+ Yes. It needs at least 75 per cent
- Yes. It needs at least 50 per cent :: It needs 75.
- No. It needs at least 85 per cent :: It needs 75.
- No. It needs all of it there :: It needs 75 per cent.
W A venture capital fund puts at least 75 per cent of its investable funds there.
%=RTE/CLS/232
@3|1|T|One notch lower
F Fund = Category II AIF ; Bond = Listed, rated A ; Junior = "Listed bonds never count"
Q Does the bond count towards what the fund mainly invests in?
+ Yes. Listed debt rated A or below counts
- Yes. All listed debt counts :: Only debt rated A or below.
- No. Only unlisted securities count :: Listed debt rated A or below counts too.
- No. It has to be rated below A :: A itself is included.
W A Category II fund invests mainly in unlisted securities or listed debt rated A or below.
%=RTE/CLS/234
@2|1|T|Cash and shares together
F Client = Ordinary client, not accredited ; Brings = Shares worth ₹35 lakh and ₹16 lakh in cash ; Wants = A PMS, not the PRIM kind
Q Is it enough?
+ Yes. It comes to ₹51 lakh
- Yes. ₹25 lakh is enough :: That is for the PRIM kind.
- No. The cash alone has to be ₹50 lakh :: Funds and securities are added.
- No. ₹1 crore is needed :: That is for an AIF.
W Funds and securities are added, and have to reach ₹50 lakh.
%=RTE/CLS/235
@3|0|T|Twenty lakh for PRIM
F Client = Not accredited, ₹20 lakh ; Date = May 2027 ; Service = PRIM manager
Q Is this too little?
+ Yes. It takes ₹25 lakh
- Yes. It takes ₹50 lakh :: That is for an ordinary PMS.
- No. It takes ₹10 lakh :: It takes ₹25 lakh.
- No. It takes ₹15 lakh :: It takes ₹25 lakh.
W From 1 April 2027 the PRIM kind starts at ₹25 lakh, and the ordinary PMS stays at ₹50 lakh.
%=RTE/CLS/240
@3|1|T|Eleven crore
F Client = Accredited investor ; PMS account = ₹11 crore ; Desk = "Large value starts at ₹25 crore"
Q Is the desk right for a PMS?
+ No. It starts at ₹10 crore
- No. It starts at ₹5 crore :: It starts at ₹10 crore.
- Yes. It starts at ₹25 crore :: That is for an AIF.
- Yes. A PMS has no such label :: It has one, from ₹10 crore.
W A large value accredited investor is accredited and has at least ₹10 crore with the manager.
%=RTE/CLS/241
@3|0|T|Twenty-six crore
F Investor = Accredited, ₹26 crore ; Wants = A large value fund for accredited investors, an AIF ; Desk = "The line is still ₹70 crore"
Q Is the desk right?
+ No. The line is ₹25 crore
- No. The line is ₹10 crore :: That is for a PMS.
- Yes. The line is ₹70 crore :: That was the earlier line.
- Yes. The line is ₹50 crore :: It is ₹25 crore.
W Large value means ₹10 crore in a PMS and ₹25 crore in an AIF.
%=RTE/CLS/243
@3|1|T|Leverage without asking
F Fund = Category III AIF ; Plan = Borrow to buy more, within the limit ; Investors = Haven't been asked for consent
Q Is anything missing?
+ Yes. The investors have to consent
- Yes. It has to become a Category II fund :: Category II funds can't use leverage to invest.
- No. The limit alone is enough :: Consent is needed as well.
- No. Leverage is the manager's own choice :: It takes the investors' consent.
W A Category III fund can use leverage with its investors' consent and up to a limit.
%=RTE/CLS/244
@3|0|T|One of its own kind
F Buyer = Special situation fund ; Wants = Units of another special situation fund ; Junior = "It takes no AIF money at all"
Q Can the second fund take the money?
+ Yes. Its own kind is the exception
- Yes. It can take money from any AIF :: Only from another special situation fund.
- No. It takes no AIF money at all :: It takes it from its own kind.
- No. An AIF can never buy an AIF's units :: Some can, as here.
W Of AIFs, only another special situation fund can invest in it.
%=RTE/CLS/245
@3|1|T|Five lakh for a start-up
F Start-up wants = ₹5 lakh ; Offered by = An angel fund ; Start-up = "Small is fine for angels"
Q Is the amount too small for an angel fund?
+ Yes. It has to be ₹10 lakh or more
- Yes. It has to be ₹25 lakh or more :: The lower end is ₹10 lakh.
- No. It has to be ₹1 lakh or more :: The lower end is ₹10 lakh.
- No. Angel funds have no lower end :: They have one: ₹10 lakh.
W An angel fund puts ₹10 lakh to ₹25 crore in one company.
%=RTE/CLS/250
@3|0|T|Really one's own
F Shares are held in the name of = A resident Indian ; Beneficial owner = The same person ; Money from abroad = None
Q Does this count as foreign investment?
+ No. No one abroad is behind it
- No. Shares in a resident's name never count :: They do if someone abroad is the beneficial owner.
- Yes. It counts until the owner proves otherwise :: Nothing here points to an owner abroad.
- Yes, if the company also has foreign shareholders :: Each holding is looked at by itself.
W Shares held by a resident for a foreign beneficial owner count as foreign investment. These aren't.
%=RTE/CLS/257
@3|1|T|Not on any exchange
F Client = Wants a hedge in an ordinary PMS portfolio ; Contract offered = Private, with a bank ; Date = May 2027 ; Client says = "I agree to it in writing"
Q Does the client's consent make this contract possible?
+ No. It has to be exchange traded
- No. A PMS can't use derivatives :: It can, if they are exchange traded.
- Yes. Consent opens every product :: It doesn't change what the manager may invest in.
- Yes, for hedging only :: The contract still has to be exchange traded.
W A portfolio manager may invest in exchange traded derivatives.
%=RTE/CLS/259
@3|1|T|Seventy in shares
F Scheme says = "Equity oriented" ; In shares and similar = 70 per cent ; Rest = Bonds
Q Is the label right?
+ Yes. It needs at least 65 per cent
- Yes. It needs at least 50 per cent :: It needs 65.
- No. It needs at least 80 per cent :: It needs 65.
- No. It needs at least 75 per cent :: It needs 65.
W An equity oriented scheme has at least 65 per cent in equity and related instruments.
%=RTE/CLS/260
@3|2|T|One series too far
F Company = Listed ; Buyer = FPI, no group ; Holds of series A of its warrants = 4 per cent ; Holds of series B = 11 per cent
Q Is either series over the portfolio line?
+ Yes. Series B is over it
- Yes. Both are, as they add up to 15 per cent :: Each series is tested alone.
- No. The average is 7.5 per cent :: Averages don't count. Each series is tested alone.
- No. The line is only for shares :: It covers each series of equity instruments, warrants too.
W The test is under 10 per cent of each series.
%=RTE/CLS/263
@3|0|T|A right that came later
F Holder = Moved from Pune to Oslo in 2020, holds shares on a repatriation basis ; Rights issued = In 2026 ; Right used = In 2026, from Oslo
Q Does the special rule for rights issued to residents apply?
+ No. The holder already lived abroad
- No. That rule is only for companies :: It is for individuals who moved abroad.
- Yes. The holder once lived in India :: What counts is where they lived when the right was issued.
- Yes. All rights used abroad fall under it :: Only those issued while resident.
W A right issued to someone while resident gives shares on a non-repatriation basis. This one came later.
%=RTE/CLS/264
@3|0|T|Options granted abroad
F Employee = Lives in Dubai since 2019 ; Options granted = In 2023 ; Used = In 2026, from Dubai ; Desk = "Non-repatriation, as with all options"
Q Is the desk right?
+ No. That is for options granted in India
- No. Options have no such basis at all :: They do, if granted while resident.
- Yes. All stock options are treated so :: Only those granted while the person was resident.
- Yes, as the company is Indian :: Where the person lived at the grant decides.
W Options granted while resident lead to shares on a non-repatriation basis. These were granted abroad.
%=RTE/CLS/267
@3|2|T|Sold on day eight
F Seller = FPI, its purchase broke the sectoral limit ; Settlement = Monday 1 June 2026 ; Excess sold = Wednesday 10 June, to a resident ; Holidays = Only weekends
Q Was the sale too late to cure it?
+ Yes. It had until Monday 8 June
- Yes. It had until Tuesday 2 June :: It had five trading days, not one.
- No. It had until Monday 15 June :: That is ten trading days. It had five.
- No. It had until Wednesday 1 July :: It had five trading days.
W The excess is sold within five trading days after settlement to an eligible person resident in India.
%=RTE/CLS/274
@3|1|T|Nineteen isn't twenty
F Company = Wants to be an accredited investor ; Net worth = ₹35 crore ; Securities market exposure = ₹19 crore
Q Does it pass either test?
+ No. It falls short on both
- No. Companies can't be accredited :: They can, on either test.
- Yes. The two add up to ₹54 crore :: They aren't added up.
- Yes. ₹35 crore of net worth is enough :: It takes ₹50 crore.
W A company needs a net worth of ₹50 crore or a securities market exposure of ₹20 crore.
%=RTE/CLS/276
@3|1|T|Six crore of net worth
F Firm = Wants to manage clients' portfolios ; Net worth = ₹6 crore ; Date = After 1 April 2027 ; Adviser = "You can only have a PRIM licence"
Q Is the adviser right on net worth?
+ No. It is enough for either licence
- No. It is too little for either licence :: PRIM takes ₹2 crore and the ordinary licence ₹5 crore.
- Yes. The ordinary licence takes ₹10 crore :: It takes ₹5 crore.
- Yes. The ordinary licence takes ₹25 crore :: It takes ₹5 crore.
W A PRIM manager needs ₹2 crore of net worth. An ordinary portfolio manager needs ₹5 crore.
%=RTE/CLS/277
@3|0|T|A smaller gift
F Giver = Company, ₹6 lakh, wants no return ; Receiver = Social impact fund, not the kind that backs only listed non-profits ; Desk = "Grants have no minimum"
Q Is the desk right?
+ No. A grant starts at ₹10 lakh
- No. A grant starts at ₹1 crore :: It starts at ₹10 lakh.
- Yes. A grant can be any amount :: It starts at ₹10 lakh.
- Yes. A grant starts at ₹5 lakh :: It starts at ₹10 lakh.
W A social impact fund may accept grants of at least ₹10 lakh.
%=RTE/CLS/283
@3|1|T|A smaller group behind it
F Company = New start-up promoted by a group ; Group's turnover = ₹250 crore ; Buyer = Angel fund ; Junior = "No group can be behind it"
Q Does the group behind it rule the start-up out?
+ No. The line is ₹300 crore
- No. A group's size doesn't matter :: It does, above ₹300 crore.
- Yes. The line is ₹200 crore :: It is ₹300 crore.
- Yes. The line is ₹100 crore :: It is ₹300 crore.
W The start-up can't be promoted by, or related to, a group whose turnover is over ₹300 crore.
"""
TEXT = TEXT.replace(" ; Neither = Accredited... no", " ; Accredited = Neither")
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(TEXT, "RTE", "RTE/CLS", 172)
