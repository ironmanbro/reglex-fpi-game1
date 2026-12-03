import sys; sys.path.insert(0, "revamp")
from batch import *
M = lambda a, b=None: ext('MC', a, b)
APR25 = 'SEBI circular 9 Apr 2025, SEBI/HO/AFD/AFD-POD-3/P/CIR/2025/52'
def C(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1, q2s='', q2=''):
    add(ref, 'IV', d, title, facts, q, ok, wrong, whyn, why, f'Master Circular (30 May 2024) Part C para {para}', f'{MCN}, Part C para {para}', q1, q2s, q2)
C('INV/APX/390', 3, 'A group with no promoter', [['FPI', '60% of Indian equity AUM in one corporate group'], ['Apex company', 'Has no identified promoter'], ['Question', 'May the 50% test be disregarded?'], ['Rule', 'Part C para 1(xvii)']],
 'Can it avoid the disclosure?', 'Possibly. It is excused if all three conditions are met, the first being that the apex company has no identified promoter', ['No, 50% always triggers', 'Yes, automatically', 'Yes, if it is a Category I FPI'], ['Conditions can excuse it.', 'The conditions must all be met.', 'Category is not the test.'],
 'An FPI with more than 50% of its Indian equity AUM in a corporate group is not required to make the disclosures if, among other conditions, the apex company has no identified promoter.', '1(xvii)',
 M('i. The apex company of such corporate group has no identified promoter.'))
C('INV/APX/391', 3, 'Excluding the apex company', [['FPI', '70% in a corporate group'], ['Apex holding', '25% of its AUM sits in the apex company with no promoter'], ['Question', 'Is the second condition met?'], ['Rule', 'Part C para 1(xvii)(ii)']],
 'Is the condition met?', 'Yes. After disregarding the apex company holding, the group share is 45%, which is not more than 50%', ['No, 70% fails', 'No, 25% fails', 'Yes only if 70% of AUM'], ['The apex holding is disregarded.', 'The apex holding is disregarded, not tested.', 'The test is not more than 50% after disregarding.'],
 'The FPI must hold not more than 50% of its Indian equity AUM in the group after disregarding its holding in the apex company.', '1(xvii)',
 M('ii. The FPI holds not more than 50% of its Indian equity AUM in the corporate group, after disregarding its holding in the apex company (with no identified promoter).'))
C('INV/APX/392', 3, 'The 3% pool', [['Apex company', 'No identified promoter'], ['FPIs', 'Several concentrated FPIs hold 3.4% in aggregate'], ['Question', 'Is the third condition met?'], ['Rule', 'Part C para 1(xvii)(iii)']],
 'Is the condition met?', 'No. The composite holdings must be less than 3% of the equity share capital of the apex company', ['Yes below 5%', 'Yes below 10%', 'Yes at any level'], ['The limit is 3%.', 'The limit is 3%.', 'A limit applies.'],
 'The composite holdings of all such FPIs in the apex company must be less than 3% of its total equity share capital.', '1(xvii)',
 M('iii. The composite holdings of all such FPIs (that meet the 50% concentration criteria excluding FPIs which are either exempted or have disclosed) in the apex company is less than 3% of the total equity share capital of the apex company.'))
C('INV/APX/393', 2, 'Telling the market the pool is full', [['Depositories', 'Track the 3% utilisation daily'], ['Event', '3% limit is met'], ['Question', 'What must they do?'], ['Rule', 'Part C para 1(xviii)']],
 'What must the depositories do?', 'Make the information public before start of trading on the next day', ['Wait for a month-end report', 'Tell SEBI only', 'Do nothing'], ['Public disclosure is next-day.', 'It must be public.', 'Action is required.'],
 'Custodians and depositories track utilisation of the 3% limit at the end of each day; when it is met or breached, depositories make the information public before trading starts next day.', '1(xviii)',
 M('When the 3% limit is met or breached, Depositories shall make this information public before start of trading on the next day.'))
C('INV/APX/394', 3, 'Buying more in the apex company', [['FPI', 'Meets the 50% concentration criteria'], ['Plan', 'Buy more of the apex company after the 3% pool is met'], ['Question', 'What must it do?'], ['Rule', 'Part C para 1(xix)']],
 'What must it do?', 'Realign below the 50% threshold within 10 trading days or make the additional disclosures', ['Nothing', 'Realign within 90 days', 'Surrender registration'], ['The duty applies.', 'The window is 10 trading days.', 'Surrender is not required.'],
 'For prospective investment in the apex company by FPIs meeting the 50% criteria, they must realign below 50% within 10 trading days or make additional disclosures.', '1(xix)',
 M('Thereafter, for any prospective investment in the apex company by FPIs, that meet the 50% concentration criteria in the corporate group'))
C('INV/RLN/395', 2, 'Crossing 50% in one group', [['FPI', 'Crosses 50% of Indian equity AUM in a corporate group'], ['Question', 'How long to realign?'], ['Meanwhile', 'Purchases of that group'], ['Rule', 'Part C para 1(xx)(a)']],
 'How long to realign, and what about purchases?', '10 trading days; no fresh purchases of that group’s shares for the next 30 calendar days', ['90 days; no restriction', '30 trading days; none', '10 days; all purchases barred'], ['The realign window is 10 trading days.', 'The window is shorter, with a restriction.', 'Only the group’s shares are barred.'],
 'FPIs holding more than 50% of Indian equity AUM in a single corporate group have 10 trading days to realign and must not make fresh purchases of the group’s shares for 30 calendar days from the date the threshold was exceeded.', '1(xx)',
 M('a. FPIs holding more than 50% of their Indian Equity AUM in a single Indian corporate group: 10 trading days from the date on which such FPIs exceed the threshold.', 'during the next 30 calendar days from the date on which the FPIs exceeded the threshold.'))
C('INV/RLN/396', 3, 'Size criterion breached', [['FPI', 'Group exceeds the size criterion for equity AUM'], ['Question', 'How long to realign?'], ['If not', 'Accounts are blocked for equity purchases'], ['Rule', 'Part C para 1(xx)(b)']],
 'How long to realign?', '90 calendar days from the date of exceeding the threshold', ['10 trading days', '30 calendar days', '180 calendar days'], ['10 days applies to the concentration test.', '30 days is the purchase bar for the concentration test.', '180 days is the later exit period.'],
 'FPIs including their investor group above the size criterion get 90 calendar days to realign; accounts of all such FPIs are blocked for further equity purchases until holdings are brought below the threshold, now INR 50,000 crore after the 9 Apr 2025 circular.', '1(xx)(b), as amended 9 Apr 2025',
 M('FPIs, including their investor group, holding more than INR 25,000 crore of equity AUM in the Indian markets: 90 calendar days from date on which such FPIs exceed the threshold.'),
 APR25, ext('CIRC', 'it has been decided to increase the threshold under size criteria from INR 25,000 crore to INR 50,000 crore.'))
C('INV/RLN/397', 3, 'Back over the line', [['FPI', 'Realigned within the window'], ['Later', 'Holdings exceed the threshold again'], ['Question', 'What happens to the timeline?'], ['Rule', 'Part C para 1(xx)']],
 'What happens to the timeline?', 'It restarts from the subsequent date', ['It carries on from the first breach', 'No realignment right', 'It halves'], ['It restarts.', 'The right continues.', 'No halving.'],
 'After realignment, if holdings exceed the threshold on a later date, the timeline to realign restarts from that subsequent date.', '1(xx)',
 M('After realignment, in case the FPI’s holdings exceed the prescribed threshold on a subsequent date, the timeline for FPI to realign with the limits shall restart from such subsequent date.'))
C('INV/RLN/398', 3, 'After the window expires', [['FPI', 'Still over the threshold after the realignment window'], ['Question', 'What must it do?'], ['Disclosures', 'Para xiii'], ['Rule', 'Part C para 1(xxi)']],
 'What must it do?', 'Make the disclosures to its DDP within 30 trading days from the expiry of the timeline', ['Within 10 days', 'Within 180 days', 'Nothing'], ['Thirty trading days.', 'A longer window.', 'Action is required.'],
 'FPIs whose investments continue to exceed the threshold after the timelines make the disclosures to their DDPs within 30 trading days from expiry.', '1(xxi)',
 M('FPIs whose investments continue to exceed the prescribed threshold post expiry of timelines mentioned in Para xx shall make the disclosures as specified in Para xiii to their DDPs within 30 trading days from the expiry of such timelines.'))
C('INV/RLN/399', 3, 'Non-disclosure', [['FPI', 'Fails to make the required disclosure'], ['Effect', 'Registration invalid'], ['Question', 'What must it do?'], ['Rule', 'Part C para 1(xxi)']],
 'What must it do?', 'Make no further purchases and liquidate and exit by surrendering the registration within 180 calendar days of invalidity', ['Continue trading', 'Exit within 30 days', 'Wait for SEBI instructions'], ['No further purchases.', 'The exit window is 180 days.', 'No waiting.'],
 'Non-disclosure renders the registration invalid; the FPI makes no further purchases and liquidates and surrenders within 180 calendar days.', '1(xxi)',
 M('shall render the registration of the FPI invalid and the FPI shall not make any further purchases.', 'within 180 calendar days from the day the certificate becomes invalid.'))
C('INV/VOT/400', 3, 'Voting rights during exit', [['FPI', 'Registration invalid; in its 180-day exit period'], ['Question', 'What happens to its votes?'], ['Who acts', 'Investee companies'], ['Rule', 'Part C para 1(xxii)']],
 'What limit applies to its votes?', 'The lower of its actual shareholding and the shareholding corresponding to 50% of its equity AUM at invalidity', ['No limit', 'Zero votes', 'The higher of the two'], ['Voting rights are restricted.', 'Not zero.', 'It is the lower.'],
 'During the 180 days, investee companies restrict the FPI’s voting rights to the lower of its actual shareholding and its shareholding corresponding to 50% of its equity AUM on the date the registration is rendered invalid.', '1(xxii)',
 M('the investee companies shall restrict the FPI’s voting rights to its actual shareholding or its shareholding corresponding to 50% of its equity AUM on the date its FPI registration is rendered invalid, whichever is lower.'))
C('INV/MAT/401', 2, 'Disclosure as material information', [['FPI', 'Made a look-through disclosure'], ['Question', 'How is it treated under Reg 22(1)(c)?'], ['Duration', 'While holdings exceed the thresholds'], ['Rule', 'Part C para 1(xxiii)']],
 'How is it treated?', 'As material information under Reg 22(1)(c) while holdings exceed the thresholds', ['As a routine filing', 'As confidential only', 'Not treated at all'], ['It is material.', 'It is not confidential-only.', 'It has a status.'],
 'Disclosures are considered material information under Regulation 22(1)(c) until holdings are no longer in excess of the thresholds.', '1(xxiii)',
 M('Disclosures made as per Para xiii of this circular shall be considered material information in terms of Regulation 22(1)(c) of the FPI Regulations'))
C('INV/RPT/402', 2, 'Quarterly DDP exemption report', [['DDP', 'Granted exemptions to some FPIs'], ['Question', 'How often does it report them?'], ['Where', 'SEBI Intermediary Portal'], ['Rule', 'Part C para 1(xxvii)']],
 'How often?', 'Quarterly, uploaded within 15 calendar days of quarter-end', ['Monthly', 'Annually', 'On request'], ['It is quarterly.', 'Not annually.', 'Not on request.'],
 'DDPs report details of FPIs granted exemption quarterly to SEBI on the SI Portal, within 15 calendar days from the end of each quarter.', '1(xxvii)',
 M('DDP shall report details of FPIs granted exemption as mentioned above in this section on a quarterly basis to SEBI.'))
C('INV/EXM/403', 3, 'Look-through of an exempt owner', [['FPI', 'Its owner is itself an exempt entity'], ['Question', 'Must the DDP look further?'], ['Rule', 'Part C para 1(xvi)'], ['Date', 'Today']],
 'Must it look further?', 'No. Further identification of owners of such an exempt entity is not required', ['Yes, to natural persons', 'Yes, once more', 'Only for Category I'], ['Not required.', 'Not once more.', 'Category is not the test.'],
 'Where the entity found on look-through falls under an exempt sub-category, no further identification of its owners is required.', '1(xvi)',
 M('further identification of entities having ownership interest, economic interest, or control rights of such an entity on look through basis, shall not be required.'))
C('INV/SYS/404', 1, 'Where limits are monitored', [['System', 'Foreign investment limit monitoring'], ['Question', 'Where is it housed?'], ['Rule', 'Part C para 2(A)'], ['Date', 'Today']],
 'Where is it housed?', 'At the depositories, NSDL and CDSL', ['At the stock exchanges', 'At RBI', 'At each DDP'], ['The depositories house it.', 'Exchanges feed data.', 'DDPs do not house it.'],
 'The system for monitoring foreign investment limits in listed Indian companies is implemented and housed at the depositories (NSDL and CDSL).', '2',
 M('The system for monitoring the foreign investment limits in listed Indian companies shall be implemented and housed at the depositories (NSDL and CDSL).'))
C('INV/SYS/405', 2, 'The designated depository', [['Company', 'Listed Indian company'], ['Question', 'Who appoints the designated depository?'], ['Role', 'Lead depository'], ['Rule', 'Part C para 2(B)–(D)']],
 'Who appoints it?', 'The company appoints any one depository; the other acts as the feed depository', ['SEBI', 'The exchange', 'The FPI'], ['The company chooses.', 'The exchange does not.', 'The FPI does not.'],
 'The company appoints any one depository as its Designated Depository; it acts as lead depository and the other depository acts as feed depository.', '2',
 M('The company shall appoint any one depository as its Designated Depository for the purpose of monitoring the foreign investment limit.'))
C('INV/SYS/406', 2, 'Telling the depository about a changed cap', [['Company', 'Sectoral cap raised by the Government'], ['Question', 'What must the company do?'], ['To', 'Its Designated Depository'], ['Rule', 'Part C para 2(G)']],
 'What must it do?', 'Inform the Designated Depository of the change with supporting documentation', ['Nothing', 'Inform the exchange only', 'Wait for the depository to find out'], ['Reporting is required.', 'The depository is the recipient.', 'It is the company’s duty.'],
 'If the FPI or NRI aggregate limits, the sectoral cap or the sector of the company changes, the company informs its Designated Depository with supporting documentation.', '2',
 M('In the event of any change in any of the details pertaining to the company, such as increase/decrease of the aggregate FPI/NRI limits or the sectoral cap or a change of the sector of the company, etc.', 'to its Designated Depository.'))
C('INV/SYS/407', 2, 'T+1 trade reports', [['Custodians', 'Report confirmed FPI trades'], ['Question', 'When?'], ['Use', 'Basis for FPI holdings data'], ['Rule', 'Part C para 2(H)']],
 'When do they report?', 'On a T+1 basis', ['Same day', 'T+3', 'Monthly'], ['It is T+1.', 'Not T+3.', 'Not monthly.'],
 'Custodians report confirmed trades of FPI clients to depositories on a T+1 basis, and that data is the basis for calculating FPI holdings.', '2',
 M('At present, as per SEBI guidelines, the custodians are reporting confirmed trades of their FPI clients to the depositories on a T+1 basis.'))
C('INV/SYS/408', 2, 'NRI trades', [['Investor', 'An NRI buying on a repatriable basis'], ['Question', 'Who reports the trade to the depositories?'], ['Guide', 'RBI circulars'], ['Rule', 'Part C para 2(I)']],
 'Who reports?', 'Authorised Dealer banks', ['Custodians', 'Exchanges', 'SEBI'], ['AD banks report NRI trades.', 'Custodians report FPI trades.', 'SEBI does not report.'],
 'AD Banks report transactions of their NRI clients to the depositories, guided by RBI circulars.', '2',
 M('With respect to NRI (repatriable) trades, Authorized Dealer (AD) Banks shall continue to report the transactions of their NRI clients to the depositories.'))
C('INV/SYS/409', 2, 'Which capital base', [['System', 'Monitors foreign investment limits'], ['Question', 'Which capital figure is used?'], ['Rule', 'Part C para 2(J)'], ['Date', 'Today']],
 'Which figure is used?', 'Paid-up equity capital on a fully diluted basis', ['Market capitalisation', 'Authorised capital', 'Free float only'], ['It is paid-up capital.', 'Not authorised.', 'Not free float.'],
 'Monitoring is based on paid-up equity capital on a fully diluted basis so all foreign investment complies with the limits.', '2',
 M('The monitoring of the foreign investment limits shall be based on the paid-up equity capital of the company on a fully diluted basis'))
C('INV/RED/410', 2, 'Red flag', [['Company', 'FPI headroom left is 2.5% of the aggregate limit'], ['Question', 'What happens?'], ['Rule', 'Part C para 2(K)'], ['Date', 'Today']],
 'What happens?', 'A red flag is activated, since headroom is 3% or less of the limit', ['Nothing', 'Purchases are halted', 'The company is delisted'], ['The trigger is 3% headroom.', 'Halting is for a breach.', 'No delisting.'],
 'A red flag is activated whenever foreign investment is within 3% or less of the aggregate NRI or FPI limit or the sectoral cap.', '2',
 M('A red flag shall be activated whenever the foreign investment is 3% or less than 3% of the aggregate NRI/FPI limits or the sectoral cap.'))
C('INV/RED/411', 3, 'What the sectoral cap counts', [['System', 'Sectoral cap check'], ['Question', 'What is added to compute total foreign investment?'], ['Rule', 'Part C para 2(i)'], ['Date', 'Today']],
 'What is added?', 'Aggregate NRI investment, aggregate FPI investment and other foreign investment from the company master', ['FPI investment only', 'NRI investment only', 'Only FDI'], ['All three are added.', 'All three are added.', 'All three are added.'],
 'For the sectoral cap the system adds aggregate NRI investment, aggregate FPI investment and other foreign investment as provided by the company in the company master.', '2',
 M('The system shall calculate the total foreign investment in the company by adding the aggregate NRI investment, the aggregate FPI investment and other foreign investment'))
C('INV/RED/412', 3, 'Trading into a red flag', [['Scrip', 'Red flag active'], ['FPI', 'Buys anyway'], ['Later', 'Limit is breached'], ['Question', 'What must the investors do?']],
 'What must they do?', 'Disinvest the excess within five trading days from the date of settlement of the trades', ['Nothing', 'Within 30 days', 'Within the year'], ['They are liable.', 'The window is five trading days.', 'Not a year.'],
 'After a red flag, foreign investors trade consciously knowing they must disinvest the excess within five trading days from settlement if the limit or sectoral cap is breached.', '2(L)',
 M('Once a red flag has been activated for a given scrip, the foreign investors shall take a conscious decision to trade in the shares of the scrip'))
C('INV/BRC/413', 3, 'Who is halted', [['Event', 'The aggregate FPI limit of a company is breached'], ['Question', 'Who is halted from buying?'], ['Rule', 'Part C para 2(M)'], ['Date', 'Today']],
 'Who is halted?', 'FPIs only', ['All foreign investors', 'NRIs only', 'Nobody'], ['That is the sectoral-cap case.', 'NRIs are halted only if the NRI limit is breached.', 'A halt applies.'],
 'Exchanges halt further purchases by FPIs if the aggregate FPI limit is breached, by NRIs if the NRI limit is breached, and by all foreign investors if the sectoral cap is breached.', '2(M)',
 M('a. FPIs, if the aggregate FPI limit is breached b. NRIs, if the aggregate NRI limit is breached c. All foreign investors, if the sectoral cap is breached'))
C('INV/BRC/414', 3, 'To whom may the excess be sold', [['Breach', 'Sectoral cap breached'], ['Foreign investors', 'Must divest the excess'], ['Question', 'To whom may they sell?'], ['Rule', 'Part C para 2(N)']],
 'To whom?', 'Only to domestic investors', ['To other FPIs', 'To NRIs', 'To anyone'], ['Not to other foreign investors.', 'Not to NRIs.', 'There is a restriction.'],
 'Foreign investors divest the excess within 5 trading days from settlement, by selling shares only to domestic investors.', '2(N)',
 M('In the event of a breach of the sectoral cap/aggregate FPI limit/aggregate NRI limit, the foreign investors shall divest their excess holding within 5 trading days from the date of settlement of the trades, by selling shares only to domestic investors.'))
C('INV/BRC/415', 3, 'Who sells how much', [['Breach', '400 shares over the sectoral cap'], ['Buyers', 'Several foreign investors bought that day'], ['Question', 'How is the disinvestment spread?'], ['Rule', 'Part C para 2(O)']],
 'How is it spread?', 'Proportionately across all foreign investors that were net buyers on the day of the breach', ['Only the last buyer sells', 'Only the largest holder sells', 'By lottery'], ['It is proportionate.', 'It is proportionate.', 'It is proportionate.'],
 'The proportionate disinvestment methodology is followed so the breached quantity is uniformly spread across all net-buyer foreign investors on the day of the breach.', '2(O)',
 M('The proportionate disinvestment methodology shall be followed for disinvestment of the excess shares so as to bring the foreign investment in a company within permissible limits.'))
finish()
