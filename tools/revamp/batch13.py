import sys; sys.path.insert(0, "revamp")
from batch import *
K = lambda a, b=None: ext('CIRC', a, b)
DEC24 = 'SEBI circular 17 Dec 2024 (ODIs), SEBI/HO/AFD/AFD-POD-3/P/CIR/2024/176'
def O(ref, d, title, facts, q, ok, wrong, whyn, why, para, q1):
    add(ref, 'V', d, title, facts, q, ok, wrong, whyn, why, f'{DEC24}, Part D para 4({para})', f'{DEC24}, Part D para 4({para})', q1)
O('INV/ODS/490', 3, 'University endowment as ODI subscriber', [['Subscriber', 'University endowment eligible as Category I FPI'], ['Indian equity ODI positions', '20% of global AUM'], ['Global AUM', 'Above INR 10,000 crore equivalent'], ['Question', 'Is it exempt from the additional disclosure?']],
 'Is it exempt?', 'Yes, if it also files returns evidencing non-profit tax-exempt status in its home jurisdiction', ['No, universities are never exempt', 'Yes with no conditions', 'Only if global AUM is under INR 10,000 crore'], ['Conditions exist.', 'Conditions apply.', 'The AUM must be above INR 10,000 crore.'],
 'University funds and endowments registered or eligible as Category I FPIs are exempt if Indian equity ODI positions are under 25% of global AUM, global AUM exceeds INR 10,000 crore equivalent, and returns evidence non-profit tax-exempt status.', 'iii)(f',
 K('f) University Funds and University related Endowments, registered or eligible to be registered as Category I FPI, subject to them fulfilling the following additional conditions:', 'exempt from tax.'))
O('INV/ODS/491', 3, 'Frozen ODI positions', [['Subscriber', 'Cannot liquidate excess positions'], ['Reason', 'Regulatory freeze order'], ['Question', 'Must it disclose?'], ['Rule', 'Para 4(iii)(e)']],
 'Must it disclose now?', 'No. It is exempt while the restriction exists', ['Yes at once', 'Yes in 10 days', 'Yes in 90 days'], ['Exempt during the restriction.', 'Not 10 days.', 'Not 90 days.'],
 'ODI subscribers unable to liquidate excess positions due to statutory restrictions such as freezes by regulatory orders are exempt till the restrictions exist.', 'iii)(e',
 K('e) ODI subscribers that are unable to liquidate their excess ODI positions due to statutory restrictions'))
O('INV/ODS/492', 3, 'ODI pooled funds and the 25% test', [['Subscriber', 'Regulated pooled vehicle'], ['Equity ODIs on one corporate group', '20% of global AUM at scheme level'], ['Question', 'Does it avoid the concentration disclosure?'], ['Rule', 'Para 4(iii)(d)']],
 'Does it avoid it?', 'Yes. Pooled vehicles with under 25% of global AUM in equity ODIs on a single group are exempt, subject to validation by the issuing FPI', ['No', 'Only if under 10%', 'Only if listed'], ['They are exempt.', '25% is the test.', 'Listing is not the test.'],
 'Regulated pooled vehicles are exempt from the concentration limb if their positions in equity ODIs on one Indian corporate group are below 25% of overall global AUM at scheme level, subject to independent validation by the ODI issuing FPI.', 'iii)(d',
 K('I. their positions in equity ODIs referenced to securities of a single Indian corporate group is below 25% of their overall global AUM at a scheme level'))
O('INV/ODS/493', 2, 'Daily tracking of the 3% pool', [['Who', 'ODI issuing FPIs and depositories'], ['Question', 'How often is the 3% pool tracked?'], ['Rule', 'Para 4(vii)'], ['Date', 'Today']],
 'How often?', 'At the end of each day', ['Weekly', 'Monthly', 'Quarterly'], ['Daily.', 'Daily.', 'Daily.'],
 'ODI issuing FPIs and depositories track utilisation of the 3% limit for apex companies without identified promoters at the end of each day.', 'vii',
 K('ODI issuing FPIs and Depositories shall track the utilisation of this 3% limit for apex companies, without an identified promoter, at the end of each day.'))
O('INV/ODS/494', 3, 'ODI subscriber crosses 50% in one group', [['Subscriber', '55% of its equity ODI positions on one corporate group'], ['Question', 'How long to realign, and what is barred meanwhile?'], ['Rule', 'Para 4(ix)(a)'], ['Date', 'Today']],
 'What are the timeline and the bar?', '10 trading days; no fresh equity ODI positions on that group for the next 30 calendar days', ['90 days; none', '30 days; none', '10 days; all ODIs barred'], ['That is the size limb.', 'Too long.', 'Only that group is barred.'],
 'ODI subscribers above the concentration trigger have 10 trading days to realign and may not take fresh positions in equity ODIs on that group for the next 30 calendar days from the breach.', 'ix)(a',
 K('a) ODI subscribers meeting criteria specified at Para (i) (a): 10 trading days from the date of breach of specified threshold.', 'exceeded the threshold.'))
O('INV/ODS/495', 3, 'ODI size trigger timeline', [['Subscriber', 'Exceeds the equity position size criterion'], ['Question', 'How long to realign?'], ['Rule', 'Para 4(ix)(b)'], ['Date', 'Today']],
 'How long?', '90 calendar days from the date of breach', ['10 trading days', '30 calendar days', '180 days'], ['That is the concentration limb.', 'Not 30.', 'Not 180.'],
 'ODI subscribers meeting the size criterion get 90 calendar days from the date of breach to realign.', 'ix)(b',
 K('b) ODI subscribers meeting criteria specified at Para (i) (b): 90 calendar days from the date of breach of specified threshold.'))
O('INV/ODS/496', 3, 'Re-breach', [['Subscriber', 'Realigned within the window'], ['Later', 'Positions exceed the threshold again'], ['Question', 'What happens to the timeline?'], ['Rule', 'Para 4(x)']],
 'What happens to it?', 'It restarts from the subsequent date', ['It continues', 'It halves', 'There is none'], ['Restarts.', 'Restarts.', 'A fresh timeline applies.'],
 'After realignment, if positions exceed the threshold on a subsequent date, the timeline for realignment restarts from that date.', 'x',
 K('After realignment, in case the ODI subscriber’s positions exceed the specified threshold on a subsequent date, the timeline for realignment shall restart from such subsequent date.'))
O('INV/ODS/497', 3, 'Collecting late disclosures', [['Subscriber', 'Still above the threshold after the window'], ['Question', 'By when must the issuer collect disclosures?'], ['Rule', 'Para 4(xi)'], ['Date', 'Today']],
 'By when?', 'Within 30 trading days from the expiry of the timelines', ['10 trading days', '90 calendar days', '180 days'], ['Too short.', 'Wrong unit.', 'That is the redemption window.'],
 'ODI issuing FPIs collect disclosures from subscribers still above the threshold within 30 trading days from expiry of the timelines.', 'xi',
 K('ODI issuing FPIs shall collect the details/disclosures as specified in Para (i) from the ODI subscribers whose equity ODI positions continue to exceed the specified threshold post expiry of timelines mentioned in Para (ix) within 30 trading days from the expiry of such timelines.'))
O('INV/ODS/498', 3, 'Passing disclosures to depositories', [['ODI issuer', 'Received a subscriber’s disclosure'], ['Question', 'By when must it send it to depositories?'], ['Rule', 'Para 4(xi)'], ['Date', 'Today']],
 'By when?', 'Within 5 trading days of the disclosure', ['Within 30 days', 'Within the month', 'At the end of the quarter'], ['It is 5 trading days.', 'It is 5 trading days.', 'It is 5 trading days.'],
 'ODI issuing FPIs submit disclosures made by subscribers to depositories within 5 trading days from the date of the disclosure.', 'xi',
 K('ODI issuing FPIs shall submit the disclosures made by ODI subscribers to Depositories within 5 trading days from the date of such disclosure made by such ODI subscribers.'))
O('INV/ODS/499', 3, 'Subscriber refuses to disclose', [['Subscriber', 'Refuses the required disclosure'], ['Effect', 'Ineligible to hold any ODI'], ['Question', 'What must the issuers do?'], ['Rule', 'Para 4(xi)']],
 'What must they do?', 'Redeem all its ODI positions within 180 calendar days of the ineligibility', ['Redeem within 30 days', 'Let it hold', 'Transfer to another issuer'], ['180 days is allowed.', 'Holding is barred.', 'No transfer route.'],
 'Non-disclosure renders the subscriber ineligible to subscribe or hold ODI positions through any issuer; issuers redeem all positions within 180 calendar days from the date of ineligibility.', 'xi',
 K('Non-disclosure by ODI subscriber in this regard shall render the ODI subscriber ineligible to subscribe/hold any ODI positions through any ODI issuing FPI. ODI issuing FPIs shall redeem all ODI positions held by such ODI subscriber(s) within 180 calendar days from the date of such ineligibility.'))
O('INV/ODS/500', 3, 'Keeping subscriber details fresh', [['ODI subscriber', 'Changes its ownership'], ['Question', 'By when must the issuer inform depositories?'], ['Rule', 'Para 4(xii)'], ['Date', 'Today']],
 'By when?', 'Within 30 days of the change', ['Within 5 days', 'Within a quarter', 'At continuance'], ['That is a different step.', 'Too long.', 'Not at continuance.'],
 'ODI issuing FPIs ensure details collected from subscribers are updated and informed to depositories within 30 days of any change.', 'xii',
 K('ODI issuing FPI shall ensure that the details collected from ODI subscribers as specified in Para (i) are updated and informed to the Depositories within 30 days of any change in such details.'))
O('INV/ODS/501', 2, 'No double counting', [['Subscriber', 'ODI positions and the issuer’s hedge holdings relate to the same shares'], ['Question', 'How are they counted?'], ['Rule', 'Para 4(i) Notes'], ['Date', 'Today']],
 'How are they counted?', 'Only once, to avoid double counting', ['Twice', 'Neither', 'Only the ODI'], ['Counted once.', 'Counted once.', 'Counted once.'],
 'ODI positions of subscribers and holdings of issuing FPIs corresponding to the same underlying shares may be counted only once to avoid double counting.', 'i)',
 K('ODI positions of ODI subscribers and holdings of ODI issuing FPIs corresponding to the same underlying/reference shares may be counted only once so as to avoid double counting.'))
O('INV/ODS/502', 3, 'Who is told of a breach', [['Depositories', 'Monitor ODI subscriber positions'], ['Event', 'A subscriber breaches the thresholds'], ['Question', 'Who do they notify?'], ['Rule', 'Para 4(xiv)']],
 'Who?', 'The ODI issuing FPI(s) of that subscriber', ['The subscriber only', 'SEBI only', 'The exchange'], ['Issuers are notified.', 'Not only SEBI.', 'Not the exchange.'],
 'Depositories monitor ODI subscriber positions and notify the ODI issuing FPIs with respect to subscribers in breach of the thresholds.', 'xiv',
 K('The Depositories shall monitor the positions taken by ODI subscribers and notify the ODI issuing FPI(s) with respect to their ODI subscribers that are in breach of the thresholds specified in Para (i).'))
O('INV/ODS/503', 3, 'Counting a subscriber’s FPI holdings together with ODIs', [['Entity', 'Holds equity as an FPI and ODI positions as a subscriber'], ['Question', 'Are both counted for the size test?'], ['Rule', 'Para 2.3 of the circular'], ['Date', 'Today']],
 'Are both counted?', 'Yes. Holdings include equity holdings as FPI and equity ODI positions taken as an ODI subscriber', ['No, FPI only', 'No, ODI only', 'No, neither'], ['Both are counted.', 'Both are counted.', 'Both are counted.'],
 'For the size criterion, holdings include the FPI’s equity holdings, its investor-group FPIs’ holdings, its equity ODI positions as subscriber, and ODI positions of subscribers with common ownership or control.', '',
 K('Explanation: For the purpose of this clause, holdings shall include: I. Equity holdings of the FPI II. Equity holdings of the FPIs that are part of the investor group of the FPI', 'through one or more ODI issuing FPIs'))
finish()
