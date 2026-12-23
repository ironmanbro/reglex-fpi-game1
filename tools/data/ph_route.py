"""Which route? Cases for product heads, December 2026. Format: cards2.py."""
import os, runpy
FOREIGN = """
%=FDI/DEF/001
@2|1|T|Nine and a half per cent, unlisted
F Investor = Overseas fund with an FPI licence ; Target = Unlisted Indian company ; Stake = 9.5 per cent, new shares
Q How is this stake classed?
+ FDI, because the company is unlisted
- FPI, because the stake is under 10 per cent :: The 10 per cent test is only for listed companies.
- FPI, because the buyer holds an FPI licence :: The licence doesn't decide the class. The company does.
- FDI, because the buyer is a fund :: Right class, wrong reason. The type of buyer isn't the test.
W Any equity stake in an unlisted company is FDI, however small. The 10 per cent line matters only when the company is listed.
@2|1|T|Nine and a half per cent, listed
F Investor = Overseas fund with an FPI licence ; Target = Listed Indian company ; Stake = 9.5 per cent, bought on the exchange
Q How is this stake classed?
+ Foreign portfolio investment, as it is under 10 per cent
- FDI, as any foreign stake is direct investment :: That is so only for unlisted companies.
- FDI, as it is over 5 per cent :: The line is 10 per cent.
- Foreign portfolio investment, as it was bought on the exchange :: Right class, wrong reason. The size of the stake decides it.
W In a listed company, a stake below 10 per cent of the fully diluted capital is portfolio investment. The only change from the twin file is that this company is listed.
@3|2|N|The options tip it over
F Company = Listed ; Shares issued today = 100 lakh ; If every option and warrant converts = 125 lakh ; Foreign buyer will hold = 11 lakh shares
Q Is the stake FDI?
+ No. It is 8.8 per cent of the fully diluted capital
- Yes. It is 11 per cent of the shares issued today :: The test uses fully diluted capital, not today's shares.
- Yes. It is over 10 per cent on either count :: 11 of 125 is 8.8 per cent.
- No. It is 11 per cent, but the line is 26 per cent :: The line is 10 per cent.
W The 10 per cent test is on a fully diluted basis: 11 lakh over 125 lakh is 8.8 per cent, so it isn't FDI.
@3|2|T|The same shares, fewer options
F Company = Listed ; Shares issued today = 100 lakh ; If every option and warrant converts = 108 lakh ; Foreign buyer will hold = 11 lakh shares
Q Is the stake FDI?
+ Yes. It is about 10.2 per cent when fully diluted
- No. It is about 9.8 per cent when fully diluted :: 11 over 108 is about 10.2 per cent.
- Yes. It is 11 per cent, and options are ignored :: Right outcome, wrong sum. Options are counted.
- No. FDI is only for unlisted companies :: A stake of 10 per cent or more in a listed company is FDI too.
W 11 lakh over 108 lakh is about 10.2 per cent. Fewer options outstanding pushes the same holding past the line.
%=FDI/DEF/003
@3|2|C|Sold down to four per cent
F Holding = Listed company, held as FDI ; Was = 14 per cent ; Now = 4 per cent, after a sale
Q How is the 4 per cent classed today?
+ Still FDI, as FDI stays FDI when it falls below 10
- Portfolio investment, as it is now below 10 per cent :: The 10 per cent test isn't run again on the way down.
- Portfolio investment, once the investor files a form :: A fall in the stake doesn't change its class.
- FDI for one year, then portfolio investment :: There is no time limit.
W An existing FDI stake that drops below 10 per cent keeps its FDI class.
@3|1|E|The desk's reclassification request
F Holding = 12 per cent of a listed company, held as FDI ; Event = Diluted to 9 per cent by a new issue ; Desk note = "Move the shares to the FPI account today"
Q What is wrong with the desk note?
+ The stake is still FDI, so nothing needs to move
- It should wait 30 days before the move :: There is no move to make.
- It should ask RBI first, then move the shares :: No approval is needed, as the class doesn't change.
- It should move only the 3 per cent that was lost :: Dilution doesn't take shares away from the holder.
W Dilution below 10 per cent doesn't turn FDI into portfolio investment.
%=RTE/FDI/007
@3|2|C|Just one series
F Investor = FPI ; Company = Listed ; Equity held = 3 per cent ; Buying = 10 per cent of the paid-up value of one series of convertible debentures
Q Does this stay within portfolio investment?
+ No. Each series has its own under-10 limit
- Yes. Its equity stake is only 3 per cent :: The limit is also applied to each series of instruments.
- Yes. Exactly 10 per cent is allowed :: It has to be less than 10 per cent.
- No. FPIs can't hold convertible debentures :: They can, below 10 per cent of the series.
W Portfolio investment means less than 10 per cent of the equity, or less than 10 per cent of each series. Exactly 10 per cent of a series is too much.
@2|2|T|Nine point nine nine
F Investor = FPI with no group ; Company = Listed ; Holding after the trade = 9.99 per cent, fully diluted
Q Can it hold this as an FPI?
+ Yes. It is still less than 10 per cent
- No. It must stop at 9 per cent :: There is no buffer in the rule.
- No. Rounded up, this is 10 per cent :: The rule doesn't round.
- Yes, and up to and including 10 per cent :: At exactly 10 per cent it is no longer portfolio investment.
W The test is "less than 10 per cent". 9.99 passes and 10.00 doesn't.
%=FDI/DEF/101
@2|-|C|Two hats in one company
F Investor = Overseas pension fund ; Already holds = 15 per cent of a listed company as FDI ; Asks = "Can we also buy 2 per cent as an FPI?"
Q What is the right answer?
+ No. In any one company it is one or the other
- Yes, if a second custodian holds the 2 per cent :: The number of custodians doesn't matter.
- Yes, as the 2 per cent is under the FPI limit :: The limit isn't the problem. Holding both ways in one company is.
- No. An FDI investor can never be an FPI :: It can, in other companies.
W A foreign investor may hold as FDI or as portfolio investment in a particular Indian company, not both.
@2|1|T|Two hats, two companies
F Investor = Overseas pension fund ; Holds = 15 per cent of company A as FDI ; Wants = 2 per cent of listed company B as an FPI
Q Is that allowed?
+ Yes. The one-route rule applies company by company
- No. It has to pick FDI or FPI for all of India :: The choice is made for each company.
- Yes, but only if A and B are unrelated :: The rule doesn't ask that.
- No. It must sell A down below 10 per cent first :: Its stake in A doesn't affect B.
W The rule speaks of "any particular Indian company". Different companies can be held in different ways.
%=RTE/FVC/014
@2|1|T|A dairy with a stock exchange listing
F Investor = FVCI ; Target = Dairy company, listed for years ; Buying = New shares from the company
Q Does this clause of the FVCI route cover the deal?
+ No. The securities are listed at the time of issue
- Yes. Dairy is on the list of sectors :: The sector passes, but the listing test fails.
- Yes. New shares are always treated as unlisted :: These shares belong to a listed company.
- No. Dairy isn't on the list of sectors :: Dairy is on it. The listing is the problem.
W Both tests must be met: a listed sector, and securities that aren't listed when issued. The sector is right but the shares are listed.
@2|1|T|A dairy that isn't listed
F Investor = FVCI ; Target = Unlisted dairy company, ten years old ; Buying = New shares from the company
Q Can the FVCI route be used?
+ Yes. The sector and the unlisted test both pass
- No. The company is too old to be a startup :: Dairy is on the sector list, so it needn't be a startup.
- Yes. An FVCI can buy into any unlisted company :: Outside startups, the sector must be on the list.
- No. Food businesses need the FDI route :: Dairy is one of the named sectors.
W Dairy is a named sector and the shares are unlisted, so the FVCI route is open.
@3|1|C|New medicines or old ones
F Investor = FVCI ; Target = Unlisted drug maker, 15 years old ; Business = Makes well-known generic tablets
Q Does the pharma entry on the sector list help it?
+ No. The list covers research into new chemical entities
- Yes. The whole pharmaceutical sector is listed :: Only one kind of pharma work is listed.
- Yes. Generic makers count as biotechnology :: Making generic tablets isn't biotechnology.
- No. Pharma is barred for venture investors :: Research into new chemical entities is on the list.
W The entry is "research and development of new chemical entities in pharmaceutical sector". Making generics isn't that.
@2|1|C|Farm technology
F Investor = FVCI ; Target = Unlisted company, not a startup ; Business = Develops new seed varieties
Q Can the FVCI route be used?
+ Yes. Seed research and development is on the list
- No. All farming is closed to foreign money :: Seed research is one of the named sectors.
- Yes. All agriculture is on the list :: Right outcome, wrong reason. Only seed research is.
- No. Only biotechnology firms qualify :: Biotechnology is one entry among several.
W Seed research and development is a named sector.
%=FVC/SEC/023
@3|1|T|The fashion startup
F Investor = FVCI ; Target = Recognised Indian startup selling clothes ; Buying = Convertible instruments
Q The clothing sector isn't on the FVCI list. Does that stop the deal?
+ No. For a startup, the sector doesn't matter
- Yes. The sector list applies to every company :: Startups are let through whatever their sector.
- No. The list applies to equity only :: Right outcome, wrong reason. The startup status is what helps.
- Yes, unless the government approves it :: No such approval is asked for here.
W An FVCI can invest in any Indian startup, whatever its sector. Compare the older clothing chain, which failed.
@2|2|C|A plain loan to a startup
F Investor = FVCI ; Target = Recognised Indian startup ; Buying = Debt instrument, not convertible
Q Does the FVCI route allow debt here?
+ Yes. Equity, equity-linked and debt are all allowed
- No. An FVCI can hold only equity :: Debt instruments of a startup are covered.
- Yes, but only if it can turn into shares :: Plain debt instruments are covered too.
- No. Debt must come through the FPI route :: The FVCI route covers a startup's debt instruments.
W For startups the rule names equity, equity-linked and debt instruments.
%=FVC/UNT/154
@2|1|T|Units of a Category I fund
F Investor = FVCI ; Wants = Units of a Category I AIF
Q Can it hold these as an FVCI?
+ Yes. Category I AIF units are allowed
- No. An FVCI must invest in companies directly :: It can also go through funds.
- Yes. An FVCI can buy units of any AIF :: Right outcome, wrong reason. Only Category I is named.
- No. Units are only for the investment vehicle route :: The FVCI route covers these units too.
W An FVCI can buy units of a venture capital fund or a Category I AIF.
@3|1|T|Units of a Category II fund
F Investor = FVCI ; Wants = Units of a Category II private equity AIF ; Argues = "AIF units are allowed"
Q Does the FVCI route cover these units?
+ No. It names Category I AIFs, not Category II
- Yes. All AIF units are covered :: Only Category I is named.
- Yes, up to 25 per cent of its money :: No such allowance is given.
- No. FVCIs can't buy units of any fund :: They can buy Category I AIF and venture capital fund units.
W The FVCI route lists venture capital funds and Category I AIFs. Category II units would need the route for investment vehicles.
%=RTE/LLP/009
@2|0|T|An overseas company joins an LLP
F Investor = Overseas company, not an FPI or FVCI ; Target = Indian LLP ; Sector = 100 per cent automatic, no conditions
Q Can it put capital into the LLP?
+ Yes. This investor and this sector are allowed
- No. LLPs can't take foreign money :: They can, in open sectors.
- Yes, whatever the sector is :: Right outcome, wrong reason. The sector must be fully open.
- No. Only individuals abroad can join an LLP :: Overseas companies can too.
W A foreign investor other than an FPI or FVCI can contribute to an LLP whose sector allows 100 per cent foreign money automatically with no performance conditions.
@3|2|T|An LLP in a capped sector
F Investor = Overseas company, not an FPI or FVCI ; Target = Indian LLP ; Sector = Foreign money allowed up to 74 per cent ; Plan = Put in 20 per cent
Q Can it put capital into the LLP?
+ No. The sector must allow 100 per cent
- Yes. 20 per cent is well under the cap :: The LLP rule asks for a fully open sector, not a small stake.
- Yes, with government approval :: The route needs an automatic, fully open sector.
- No. The investor should be an FPI :: FPIs are kept out of LLPs altogether.
W For LLPs the sector itself must be open to 100 per cent on the automatic route. A small stake doesn't cure that.
@3|0|T|A venture investor and an LLP
F Investor = FVCI ; Target = Biotech business run as an LLP ; Sector = 100 per cent automatic, no conditions
Q Can it put capital into the LLP?
+ No. FVCIs are kept out of LLPs, like FPIs
- Yes. Biotechnology is on the FVCI list :: That list covers companies, not LLP capital.
- Yes. Only FPIs are kept out of LLPs :: FVCIs are named too.
- No. Biotech LLPs can't take foreign money :: They can, from other foreign investors.
W The LLP route leaves out both FPIs and FVCIs, even when the sector is open.
%=RTE/IND/006
@2|0|C|An engineer in Germany
F Investor = German citizen living in Berlin, no Indian link ; Wants = 1 per cent of a listed Indian company, on the exchange
Q Which route fits a purchase made in December 2026?
+ The route for individuals living abroad
- The NRI route, as a guest investor :: They aren't an NRI, and the route no longer needs that.
- None. Individuals without Indian roots are barred :: That changed in June 2026.
- FDI, as it is a direct personal purchase :: 1 per cent of a listed company isn't FDI.
W Since the June 2026 change, any individual living outside India can buy listed shares on the exchange under this route.
@3|0|T|The engineer's company
F Investor = A private company in Berlin, owned by one engineer ; Wants = 1 per cent of a listed Indian company, on the exchange
Q Can the company use the route for individuals abroad?
+ No. That route is only for individual persons
- Yes. The owner is an individual :: The investor is the company, not its owner.
- Yes, if it holds under 5 per cent :: Size doesn't turn a company into an individual.
- No. It must use the FDI route :: Right to refuse, wrong route. It has no control and wants 1 per cent.
W The route covers "an individual person resident outside India". A company would look at registering as an FPI.
%=FDI/NRI/160
@3|1|N|Everyone abroad, added up
F Company = Listed ; All individuals abroad now hold = 23.5 per cent ; New buyer = NRI wanting 0.8 per cent
Q What stops this order?
+ Together they would pass 24 per cent
- The buyer would pass 10 per cent :: This buyer has under 1 per cent.
- Nothing. The buyer is under 10 per cent :: Both the single and the total limits apply.
- Together they would pass 20 per cent :: The total limit is 24 per cent, and they are already above 20.
W Each individual must stay under 10 per cent and all of them together can't pass 24 per cent. 23.5 plus 0.8 is 24.3.
@3|1|T|A little less room needed
F Company = Listed ; All individuals abroad now hold = 23.5 per cent ; New buyer = OCI wanting 0.5 per cent
Q Can the order go through?
+ Yes. The total reaches 24 per cent, not more
- No. The total must stay under 24 per cent :: It must not exceed 24. Exactly 24 is allowed.
- No. OCIs have their own 5 per cent limit :: No such limit is in this rule.
- Yes. OCIs are left out of the total :: All individuals abroad are counted.
W The total "shall not exceed" 24 per cent, so exactly 24 is fine. The single-investor test is stricter: it must be less than 10.
%=RTE/IND/008
@3|1|C|Two ways for one NRI
F Investor = NRI in London ; Money = Will stay in India for good ; Target = 30 per cent of an unlisted company
Q If it is on a non-repatriation basis, how is it treated?
+ As domestic investment, like a resident's
- As FDI, as the company is unlisted :: On this basis it is treated like a resident's money.
- As portfolio investment under the NRI limit :: Those limits are for money that can leave.
- As FDI, but free of any reporting :: It isn't treated as FDI at all.
W NRI money that can't be taken out again is treated as domestic investment.
@3|1|T|The same NRI, money that can leave
F Investor = NRI in London ; Money = Must be free to leave India later ; Target = 30 per cent of an unlisted company
Q How is it treated now?
+ As FDI, as repatriable money in an unlisted company
- As domestic investment, as the investor is an NRI :: That needs a non-repatriation basis.
- As portfolio investment, as NRIs have a 10 per cent limit :: The company isn't listed.
- As a loan, as the money will leave :: It is an equity purchase.
W Only the basis changed. Repatriable money in an unlisted company is foreign direct investment, NRI or not.
%fimd Annex 4 para 1.1 :: Any capital instrument issued by a company without any limit either on the stock exchange or outside it.
@3|1|N|Eighteen per cent and still counting
F Investor = OCI ; Basis = Non-repatriation ; Holds = 18 per cent of a listed company ; Dealer's note = "Stop at 10 per cent"
Q Is the dealer right?
+ No. On this basis there is no limit
- Yes. No individual abroad can reach 10 per cent :: That is for holdings on a repatriation basis.
- No. The limit on this basis is 24 per cent :: No limit is set for this basis.
- Yes, but only for shares bought off the exchange :: On or off the exchange, there is no limit.
W On a non-repatriation basis an NRI or OCI can buy without limit, on or off the exchange.
@2|0|C|A family trust abroad
F Investor = Trust set up abroad, owned and controlled by NRIs ; Basis = Non-repatriation ; Buying = Shares of an Indian company
Q Can the trust use the NRI non-repatriation route?
+ Yes. NRI-owned and controlled trusts are covered
- No. Only individuals are covered :: Companies, trusts and firms owned and controlled by NRIs are covered too.
- Yes. Any overseas trust is covered :: Right outcome, wrong reason. NRI or OCI ownership and control is needed.
- No. Trusts must register as FPIs :: Not for this route.
W The route extends to a company, trust or partnership firm set up abroad and owned and controlled by NRIs or OCIs.
%=RTE/AIF/005
@2|1|T|Units of a property trust
F Investor = Overseas insurer ; Buying = Units of a REIT
Q Which route covers units like these?
+ Investment in an investment vehicle
- FDI, as property is a direct asset :: Units of a REIT aren't company shares.
- None. Foreign money can't enter real estate :: REITs are carved out of that bar.
- The FVCI route, as it is a fund :: The FVCI route names venture funds and Category I AIFs.
W REITs, InvITs and AIFs are investment vehicles, and foreigners can buy their units under that route.
@3|0|C|Two buyers for the same units
F Buyer 1 = Company set up in Sri Lanka ; Buyer 2 = Company set up in Bangladesh ; Buying = Units of an AIF
Q Who does this route let in?
+ Only the Sri Lankan company
- Both, as units aren't shares :: Entities from Pakistan and Bangladesh are left out.
- Neither, as neighbours need approval :: That isn't the rule for this route.
- Only the Bangladeshi company :: Bangladesh is one of the two countries left out.
W The investment vehicle route is open to foreign persons other than citizens of, or entities set up in, Pakistan or Bangladesh.
%=FDI/DEF/106
@3|1|C|An old venture capital fund
F Fund = Registered under the 1996 Venture Capital Funds rules ; Investor = Overseas company ; Plan = Buy units as an "investment vehicle"
Q Is the old fund an investment vehicle?
+ No. Funds under the 1996 rules are left out
- Yes. AIFs and VCFs are treated alike :: AIFs are in, but these older funds aren't.
- Yes, once its units are in demat form :: Demat form isn't the test.
- No. Only REITs are investment vehicles :: InvITs and AIFs are too.
W A venture capital fund registered under the 1996 regulations isn't an investment vehicle for these rules.
%=RTE/DBT/012
@2|1|T|Must convert
F Instrument = Debenture, fully paid ; Term = Must convert into shares in year five, all of it ; Buyer = Overseas company
Q Is this equity or borrowing under the foreign investment rules?
+ Equity, as it must convert in full
- Borrowing, as it is called a debenture :: The name doesn't decide it. The terms do.
- Borrowing until year five, equity after that :: It counts as equity from the start.
- Equity, as all debentures are :: Right outcome, wrong reason. Only fully and compulsorily convertible ones are.
W Debentures that aren't fully and compulsorily convertible are treated as debt. This one is, so it is equity.
@3|1|T|Mostly converts
F Instrument = Debenture, fully paid ; Term = 90 per cent must convert, 10 per cent is repaid in cash ; Buyer = Overseas company
Q How is it treated?
+ As debt, as it converts only in part
- As equity, as most of it converts :: Partial conversion isn't enough.
- 90 per cent equity and 10 per cent debt :: The rule doesn't split the instrument.
- As equity, once the cash part is repaid :: Partly convertible debentures are debt.
W Partially convertible debentures are treated as debt and follow the external borrowing rules.
%=FDI/INS/118
@2|1|C|A preference share with a choice
F Instrument = Preference shares ; Term = Holder may convert or take the cash ; Buyer = Overseas company
Q Which rules cover the issue?
+ Borrowing rules, as conversion isn't compulsory
- Foreign investment rules, as these are shares :: Only fully and compulsorily convertible ones count.
- Foreign investment rules, if the holder converts :: The terms at issue decide it.
- Either, at the company's choice :: The terms decide, not the company.
W Preference shares that aren't fully and compulsorily convertible are debt instruments.
%=FDI/NOT/025
@2|1|N|Twenty-five lakh, in two parts
F Investor = Overseas individual ; Instrument = Startup convertible note ; Payments = ₹15 lakh in January and ₹10 lakh in March
Q Does this meet the convertible note route?
+ No. ₹25 lakh must come in a single tranche
- Yes. The total is ₹25 lakh :: The total must arrive in one tranche.
- No. The minimum is ₹50 lakh :: It is ₹25 lakh.
- Yes. Notes have no minimum for individuals :: The minimum applies to individuals too.
W A startup convertible note needs at least ₹25 lakh in a single tranche.
@2|0|C|Is it a startup?
F Issuer = Unlisted company, not a startup ; Instrument = Convertible note ; Amount = ₹2 crore in one tranche from abroad
Q Can it use the convertible note route?
+ No. Only a startup company can issue these
- Yes. The amount is above ₹25 lakh :: The amount is fine, but the issuer isn't.
- Yes. Any unlisted company can :: The route is for startups.
- No. The amount is above the maximum :: The rule sets a minimum, not a maximum.
W The route lets foreigners buy convertible notes "issued by an Indian startup company".
%=RTE/FDI/010
@3|2|T|Eight per cent and no control
F Investor = Overseas company, not registered with SEBI ; Holds = 8 per cent of a listed company ; Control = None ; Wants = 2 per cent more on the exchange
Q Can it buy on the exchange under the FDI route?
+ No. It needs control under the takeover rules first
- Yes. The purchase takes it to 10 per cent :: Reaching 10 per cent isn't the test for buying on the exchange.
- Yes. Any existing foreign holder can :: The holder needs control, acquired under the takeover rules.
- No. The FDI route never allows exchange purchases :: It does, for an investor with control.
W Under the FDI route, exchange purchases are for an investor who already has control acquired under the takeover rules and keeps it.
@3|2|C|Control that was given up
F Investor = Overseas company ; History = Took control under the takeover rules in 2022 ; Now = Sold control in 2025, still holds 6 per cent ; Wants = To buy more on the exchange
Q Can it use the FDI route for this?
+ No. It must still hold that control
- Yes. It acquired control properly in 2022 :: It must also continue to hold it.
- Yes. Its holding is still FDI :: The class of the holding isn't enough to buy on the exchange.
- No. It must hold at least 10 per cent :: The test is control, not 10 per cent.
W The investor must have acquired control and "continues to hold such control".
%=FDI/LBC/007
@3|1|T|Small stake, wrong side of the border
F Investor = Company set up in a country that shares a land border with India ; Target = Unlisted software company ; Sector = Fully open, automatic ; Stake = 1 per cent
Q Which entry route applies?
+ Government route, whatever the size
- Automatic route, as the sector is open :: The investor's country overrides the open sector.
- Automatic route, as the stake is tiny :: No size exception is given for such an entity.
- None. Such investors are barred :: They can invest, with approval.
W An entity from a country with a land border can invest under the FDI schedule only with government approval.
@3|1|T|One layer up
F Investor = Company set up in Singapore ; Beneficial owner = Citizen of a country that shares a land border with India ; Target = Unlisted software company, open sector
Q Which entry route applies?
+ Government route, because of the beneficial owner
- Automatic route, as Singapore has no border with India :: The rule looks through to the beneficial owner.
- Automatic route, with a report to RBI later :: Beneficial ownership at the set level needs approval first.
- Government route, as all of Singapore needs approval :: Right outcome, wrong reason. Singapore isn't the trigger.
W The rule covers an investor whose beneficial owner is a citizen of a land-border country, even if the investor sits elsewhere.
%fimd para 3.2.1 :: where such investment does not require government approval under the provisions of para 3.2, shall be subject to reporting requirements specified by the Reserve Bank.
@3|1|C|A small holder upstairs
F Investor = Company set up in the Netherlands ; Owner from a land-border country = Holds a small stake, below the beneficial owner tests, no control ; Target = Open sector
Q What does the small holder mean for the deal?
+ No approval, but RBI's reporting applies
- Government approval, as any such owner triggers it :: Approval is tied to beneficial ownership.
- Nothing at all, as the holder is small :: Reporting still applies.
- The deal is barred :: It isn't.
W Where there is some land-border ownership but not enough to need approval, the investment is still subject to reporting.
%fimd para 5.1.4 :: The aggregate limit of foreign portfolio investment by FPIs under schedule II to the FEM (NDI) Rules,2019 with respect to an Indian company engaged in a prohibited sector for FDI shall be 24 per cent.
@3|1|C|A cigarette maker on the exchange
F Company = Listed maker of cigarettes ; FDI = Prohibited in this business ; FPIs together hold = 11 per cent
Q Can an FPI buy a few more shares on the exchange?
+ Yes. FPIs together can hold up to 24 per cent
- No. FDI is barred, so all foreign money is :: The FPI limit for such companies is 24 per cent, not zero.
- No. FPIs are capped at 10 per cent in total here :: 10 per cent is the limit for one FPI group.
- Yes. FPIs can go up to 49 per cent :: 49 per cent isn't the figure for a prohibited sector.
W In a sector closed to FDI, FPIs as a whole can still hold up to 24 per cent.
@3|2|T|The same company, a founder's friend
F Company = Unlisted maker of cigarettes ; Investor = Overseas company ; Plan = 5 per cent stake, new shares
Q Can the deal go ahead?
+ No. This would be FDI in a prohibited sector
- Yes. It is under the 24 per cent limit :: That limit is for FPIs in listed companies.
- Yes, with government approval :: A prohibited sector can't be approved open.
- No. The stake must be at least 10 per cent :: Size isn't the issue.
W The company is unlisted, so any foreign stake is FDI, and FDI in cigarette making is prohibited. The 24 per cent room is for FPIs.
%fimd para 5.1.1 :: Automatic Route is the entry route in which investment by a person resident outside India does not require the prior approval from the Central Government .
@2|0|C|Automatic, but not free of paperwork
F Route = Automatic ; Client says = "Automatic means no approval and no filing"
Q Which part is right?
+ Only the first. No prior approval, but filings remain
- Both parts are right :: The filings to RBI still have to be made.
- Only the second. Approval is still needed :: The automatic route needs no prior government approval.
- Neither part is right :: The first part is right.
W The automatic route removes prior government approval. It doesn't remove the reports.
%=FDI/RTE/126
@3|1|C|A holding company, unregistered
F Target = Indian company that only holds shares of other companies ; RBI registration = None as an NBFC ; Foreign stake = 30 per cent
Q Which entry route applies?
+ Government route
- Automatic, as holding shares isn't a listed sector :: This activity has its own rule.
- Automatic, as the stake is under 49 per cent :: No such threshold helps here.
- None, as foreign money is barred :: It is allowed with approval.
W Foreign investment in an investing company that isn't registered as an NBFC needs prior government approval.
%fimd para 5.2.6.3 :: Foreign investment in investing companies registered as Non-Banking Financial Companies (NBFCs) with the RBI , will be under 100% automatic route.
@3|1|T|A holding company, registered
F Target = Indian company that only holds shares of other companies ; RBI registration = Registered as an NBFC ; Foreign stake = 30 per cent
Q Which entry route applies?
+ Automatic route, up to 100 per cent
- Government route, as in the twin file :: Registration as an NBFC changes the answer.
- Automatic route, but only up to 49 per cent :: It is 100 per cent.
- Government route above 26 per cent :: No such line applies.
W Once the investing company is an RBI-registered NBFC, foreign investment is automatic up to 100 per cent.
%=FDI/DWN/023
@3|0|T|One step removed, foreign owned
F Investor = Indian company, 70 per cent owned by foreigners ; Target = Another Indian company ; Buying = 40 per cent
Q How is the target's new shareholder treated?
+ As indirect foreign investment
- As domestic money, as the buyer is Indian :: A buyer owned by foreigners passes that status down.
- As FDI made by the foreign owners directly :: They aren't the direct holder.
- As indirect foreign investment, but only 28 per cent :: The whole downstream stake is counted, not 70 per cent of 40.
W Money from an Indian company owned or controlled by foreigners is indirect foreign investment in the company it buys into.
@3|0|T|One step removed, Indian owned
F Investor = Indian company, 40 per cent foreign, owned and controlled by resident Indians ; Target = Another Indian company ; Buying = 40 per cent
Q How is the target's new shareholder treated?
+ As domestic money. No indirect foreign investment
- As indirect foreign investment, in full :: The buyer is owned and controlled by residents.
- As indirect foreign investment of 16 per cent :: The rule doesn't multiply the stakes.
- As FDI, as foreigners hold over 10 per cent :: That test is for a listed company's own holders.
W Foreign holders in the buyer don't matter here, because residents own and control it.
%=FDI/REP/012
@2|1|R|New shares, new form
F Event = Unlisted company issues new shares to an overseas parent ; Date = 1 June
Q Which form goes in, and by when?
+ FC-GPR, within 30 days of the issue
- FC-TRS, within 60 days of the money :: That is for transfers of existing shares.
- FC-GPR, within 60 days of the money :: The clock is 30 days from the issue.
- LEC (FII), the same day :: That covers FPI trades on the exchange.
W An FDI issue of new shares is reported in Form FC-GPR within 30 days.
%=FDI/REP/014
@2|0|R|Old shares, new owner
F Event = Resident sells existing shares of an unlisted company to a foreign buyer ; Money received = 1 June ; Shares moved = 20 June
Q Which form, and which date starts the clock?
+ FC-TRS, from 1 June
- FC-TRS, from 20 June :: The earlier of the two dates counts.
- FC-GPR, from 20 June :: That is for new shares.
- FC-GPR, from 1 June :: Right date, wrong form.
W Transfers go in FC-TRS within 60 days of the transfer or the money, whichever is earlier.
%f395 Regulation 4(8)(i) :: The Authorised Dealer Category I banks shall report to the Reserve Bank in Form LEC (FII) the purchase / transfer of equity instruments by FPIs on the stock exchanges in India.
@2|1|R|Who reports the FPI's trades?
F Event = FPI buys listed shares on the exchange ; Its custodian asks = "Do we file FC-TRS for the client?"
Q How do these trades reach RBI?
+ The bank reports them in LEC (FII)
- The FPI files FC-TRS for each trade :: FC-TRS isn't used for FPI portfolio trades.
- The company files FC-GPR :: No new shares were issued.
- Nobody reports them, as they are on the exchange :: The bank has to report them.
W Exchange trades by FPIs are reported by the authorised dealer bank in Form LEC (FII).
%f395 Regulation 4(9) :: the purchase / transfer of equity instruments by an individual person resident outside India including Non-Resident Indians or Overseas Citizens of India on stock exchanges in India.
@2|0|T|Who reports the individual's trades?
F Event = An individual living in Canada buys listed shares on the exchange ; Route = Individuals living abroad
Q Which report covers the trade?
+ LEC (IFI), filed by the designated bank
- LEC (FII), filed by the designated bank :: That is for FPIs.
- FC-TRS, filed by the individual :: Exchange trades under this route go through the bank's report.
- LEC (IFI), filed by the individual :: Right form, wrong filer.
W Trades by individuals abroad go into Form LEC (IFI), filed by the designated bank.
%=FDI/REP/176
@2|0|R|Units go abroad
F Event = AIF issues units to an overseas investor ; Date = 5 August ; Fund's draft = "File FC-GPR by 4 September"
Q What should the fund change?
+ The form. It should be InVI
- The date. It should be 60 days :: 30 days is right.
- Nothing. The draft is right :: FC-GPR is for company shares.
- The filer. The investor should file :: The investment vehicle files it.
W An investment vehicle reports units issued abroad in Form InVI within 30 days.
%=FDI/LLP/155
@2|0|R|Capital into an LLP
F Event = LLP receives capital from an overseas partner ; Money in = 1 July ; Agreement signed = 20 July
Q Which form, and from which date?
+ LLP (I), within 30 days of 1 July
- LLP (II), within 60 days of 1 July :: That one is for transfers between partners.
- LLP (I), within 30 days of 20 July :: The clock runs from receipt of the money.
- FC-GPR, within 30 days of 20 July :: That is for companies.
W An LLP reports capital received in Form LLP (I) within 30 days of receiving the money.
%=FDI/REP/017
@2|0|R|Receipts listed overseas
F Event = Depository receipts issued abroad against Indian shares ; Close of issue = 10 May
Q Who reports it, and in which form?
+ The domestic custodian, in DRR
- The foreign depository, in DRR :: Right form, wrong filer.
- The company, in FC-GPR :: The receipts have their own form.
- The domestic custodian, in LEC (FII) :: That form is for FPI exchange trades.
W The domestic custodian files Form DRR within 30 days of the close of the issue.
%=FDI/CON/139
@2|0|R|A note, not shares
F Event = Startup issues a convertible note to an overseas angel ; Its draft = FC-GPR
Q Which form should it file?
+ CN, within 30 days of the issue
- FC-GPR, within 30 days of the issue :: No shares were issued yet.
- CN, once the note converts :: It is due when the note is issued.
- ECB form, as a note is debt :: Startup notes have their own form.
W A startup files Form CN within 30 days of issuing a convertible note to a foreigner.
%=FDI/DWN/170
@3|1|C|Two notices, not one
F Event = Foreign-owned Indian company buys into another Indian company ; Filed so far = Form DI with RBI
Q What else is due within 30 days?
+ A notice to DPIIT
- A notice to SEBI :: SEBI isn't the one named here.
- FC-GPR by the target :: That is for issues to foreigners.
- Nothing. Form DI is enough :: DPIIT must be told as well.
W Indirect foreign investment has two reports: a notice to DPIIT, and Form DI to RBI.
%fimd Annex 6 para 2.1 :: out of funds held in a foreign currency account and/ or a Special Non-Resident Rupee (SNRR) account maintained in accordance with the Foreign Exchange Management (Deposit) Regulations, 2016 .
@2|1|R|Which account pays?
F Investor = FVCI ; Paying for = Shares of an unlisted biotech company ; Offered accounts = NRO, SNRR
Q Which account can fund the purchase?
+ SNRR, as the FVCI route names it
- NRO, as it is a rupee account :: NRO accounts aren't named for this route.
- Either of them :: Only the SNRR of these two is named.
- Neither. The money must come from abroad each time :: It can also come from an SNRR or foreign currency account.
W An FVCI can pay from abroad, or from its foreign currency or SNRR account.
%=FDI/NRI/157
@3|1|T|Paid from NRE, sold for cash
F Investor = NRI, non-repatriation basis ; Paid from = NRE account ; Now = Sells the shares
Q Where must the sale money go?
+ To the NRO account only
- Back to the NRE account it came from :: The paying account doesn't matter.
- Abroad, after tax :: This money can't leave India.
- To any account the NRI picks :: Only the NRO account is allowed.
W On a non-repatriation basis the proceeds go only to the NRO account, whatever account paid for the shares.
%f395 Schedule II B :: may be remitted outside India or credited to the foreign currency account or a SNRR account of the FPI.
@2|1|T|The FPI sells
F Investor = FPI ; Now = Sells listed shares ; Asks for = Payment into its SNRR account
Q Is that allowed?
+ Yes. SNRR, foreign currency account or abroad
- No. It must be sent abroad first :: Credit to the SNRR account is allowed.
- No. It must go to an NRO account :: NRO isn't named for FPIs.
- Yes, but only for dividends :: Sale proceeds are covered.
W FPI sale proceeds can go abroad, or to its foreign currency or SNRR account.
%=FDI/PRC/152
@3|1|T|Free to agree a price
F Buyer = NRI ; Basis = Non-repatriation ; Target = Unlisted company's shares ; Price = Below fair value
Q Do the pricing rules stop this?
+ No. They don't apply on this basis
- Yes. No foreigner can buy below fair value :: This basis is let off.
- No. NRIs are let off on every basis :: Right outcome, wrong reason. The basis is what matters.
- Yes, unless a valuer signs it off :: No valuation is needed on this basis.
W The pricing guidelines don't apply to investment on a non-repatriation basis.
%=FDI/PRI/018
@3|0|T|The same price, a different buyer
F Buyer = Overseas company, FDI ; Target = New shares of an unlisted company ; Fair value = ₹100 ; Offer = ₹92
Q Can the company issue at ₹92?
+ No. It can't issue below ₹100
- Yes. The two sides agreed the price :: Agreement doesn't override the floor.
- Yes, within 10 per cent of fair value :: There is no such margin.
- No. It can't issue above ₹92 :: The rule sets a floor for new shares, not a cap.
W New shares can't go to a foreign investor below the fair value. Only certain routes, such as FVCI, let the parties agree a price.
%=RTE/FVC/013
@3|0|T|The venture investor's price
F Buyer = FVCI ; Target = Unlisted biotech company ; Fair value = ₹100 ; Agreed price = ₹92
Q Can this price stand?
+ Yes. An FVCI can agree any price with the seller
- No. The floor is ₹100 for every foreign buyer :: The FVCI route lets the parties agree the price.
- Yes, as the gap is under 10 per cent :: Right outcome, wrong reason. No margin test applies.
- No, unless SEBI approves the price :: No approval is asked for.
W The FVCI route allows a price "mutually acceptable to the buyer and the seller/ issuer".
%=FDI/RGT/030
@3|0|C|Rights on an FPI holding
F Holder = FPI with 6 per cent of a listed company ; Event = Takes up its rights shares ; Desk asks = "Are the rights shares FDI, as the company issued them?"
Q How are the new shares classed?
+ As portfolio investment, like the original holding
- As FDI, as they came from the company :: Rights shares take the class of the original holding.
- As FDI until they are listed :: Listing doesn't change their class.
- As whichever the FPI chooses :: There is no choice to make.
W Rights and bonus shares keep the nature of the original investment, FDI or FPI.
%fimd Annex 9 para 2.1 :: An FPI or an NRI or an OCI may purchase, hold or sell IDRs
@2|0|R|A foreign company's rupee receipts
F Instrument = Indian Depository Receipts of a foreign company ; Buyers = An FPI and an NRI
Q Who can buy them?
+ Both the FPI and the NRI
- Only the FPI :: NRIs and OCIs are named too.
- Only the NRI :: FPIs are named too.
- Neither. They are for residents only :: The rule names foreign buyers as well.
W FPIs, NRIs and OCIs can all buy, hold and sell IDRs.
%fimd Annex 7 para 1.4 :: The portfolio investment by an AIF (Cat III) which has foreign investment is restricted to the securities/ instruments permitted for FPIs under NDI Rules .
@3|0|C|Foreign money changes the menu
F Fund = Category III AIF ; Investors = Mostly Indian, some foreign ; Manager's view = "We are an Indian fund, so FPI rules don't touch us"
Q Is the manager right?
+ No. Its portfolio is held to what FPIs can buy
- Yes. An AIF is an Indian fund :: Foreign money in a Category III fund brings the FPI list in.
- No. The fund must register as an FPI :: No registration is needed. Only the list applies.
- Yes, as most investors are Indian :: The rule isn't about the majority.
W A Category III AIF with foreign investment can make portfolio investments only in what FPIs are allowed to buy.
%=RTE/FPI/011
@2|1|C|A listed bank, no control
F Investor = Overseas insurer, not registered with SEBI ; Wants = 3 per cent of a listed company, on the exchange ; Lawyer suggests = "Use FDI, as you aren't an FPI"
Q What is wrong with the advice?
+ FDI buying on the exchange needs control first
- Nothing. FDI is open to everyone :: Not for buying on the exchange without control.
- Insurers can't invest in India :: They can.
- FDI needs a stake of at least 26 per cent :: 26 per cent isn't the test.
W Without control, the FDI route doesn't allow exchange purchases. Registering as an FPI is the way in.
%fimd Annex 2 para 1.6 :: An FPI is permitted to purchase equity instruments of an Indian company through public offer/ private placement, subject to the individual and aggregate limits
@2|1|C|Must an FPI buy on the exchange?
F Investor = FPI ; Offer = Shares in a listed company's private placement ; Desk's view = "FPIs can buy only on the exchange"
Q Is the desk right?
+ No. Public offers and placements are open too
- Yes. The FPI route is exchange only :: Public offers and private placements are allowed.
- No. FPIs can buy in any off-market deal :: Too wide. Only named ways are allowed.
- Yes, unless RBI approves :: No approval is needed.
W An FPI can also buy through a public offer or private placement, inside its limits.
%fimd para 1.3 :: Such investment will be held by such person on a non-repatriable basis.
@3|0|C|Inherited shares
F Holder = Lives in Australia ; Shares = Inherited from a parent who lived in India ; Asks = "Can I hold them on a repatriable basis?"
Q How are they held?
+ On a non-repatriable basis
- On a repatriable basis, as the holder lives abroad :: Inherited shares from a resident don't get that.
- As FDI, reported within 30 days :: Such a transfer needs no report.
- They must be sold within a year :: There is no such rule.
W Shares inherited from a person resident in India are held on a non-repatriable basis.
@3|1|T|She moved, the shares didn't
F Holder = Bought Indian shares while living in Pune ; Event = Moved to Canada for good ; Shares = Still held
Q What is the basis of the holding now?
+ Non-repatriation
- Repatriation, from the day of the move :: A change of residence doesn't make the shares repatriable.
- She has to sell before leaving :: She can go on holding them.
- Repatriation, once the bank is told :: Telling the bank doesn't change the basis.
W Shares bought while resident can be kept after moving abroad, on a non-repatriation basis.
"""
A = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards2.py"))["parse"]
CASES = A(FOREIGN, "RTE", "RTE/CLS", 101)
