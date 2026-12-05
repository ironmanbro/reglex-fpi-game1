# Option-length rewrite: report

Branch `option-length`. Wrong options and their notes were rewritten on the 150 cards where the correct option was most out of line with the others. **Correct answers, explanations and citations were not touched** (checked by script across all 500 live cards).

| Measure | Before | After |
|---|---|---|
| Cards where the correct option is the longest, all 500 | 70.6% | 45.4% |
| Same, on the 150 rewritten cards | 100.0% | 16.0% |
| Correct option length vs the average wrong option, 150 cards | 5.2x | 1.0x |

Cards changed: 150. Chance level is 25%. The other 350 cards are unchanged, so the whole bank is still above chance (45%). A second batch would be needed to get close to 25%.

## Accuracy check

A separate reviewer read every new wrong option and its note against the rule text and the official explanation. It flagged 15 items. 14 were fixed (wrong notes that overstated the rule, two options that were arguably also right, two garbled options). One flag was on an existing card, not on my rewrite: `INV/APX/391` says the group share is 45% after disregarding the apex holding; the reviewer reads the arithmetic as possibly 60%. I left that card as it was. **Someone should check that card against the circular.**

The reviewer used only the rule text stored in the bank, not the full circulars. Treat it as a screen, not a legal sign-off.

## Ten random cards, before and after

**INV/WRO/447**: What may Cygnus do with the stuck securities?

- Correct (unchanged): Write off the securities, only if its registration is not valid or it intends to surrender
- Wrong, before: Write off at will
  - after: Write off the securities at will, whether or not its registration is valid or it intends to surrender
- Wrong, before: Donate them
  - after: Donate the securities to an investor protection fund, once its registration is not valid
- Wrong, before: Sell them off-market always
  - after: Sell the securities off-market to any buyer, since a write-off is never allowed for an FPI

**INV/SHT/424**: Is Mica's short selling allowed?

- Correct (unchanged): No. Short selling is allowed only under SLB or another framework specified by SEBI
- Wrong, before: Yes freely
  - after: Yes. FPIs may short sell freely in the Indian market if the broker offers the facility
- Wrong, before: Yes with a bank guarantee
  - after: Yes. Short selling is allowed against a bank guarantee given to the broker or the exchange
- Wrong, before: Yes in index stocks
  - after: Yes. Short selling is allowed in index stocks, outside any SLB framework

**ONB/LEI/266**: Can Quartz be registered without its LEI?

- Correct (unchanged): No. Fresh registrations are carried out only on receipt of the LEI details
- Wrong, before: Yes, LEI can follow
  - after: Yes. The LEI details may follow after registration, once the CAF is otherwise complete
- Wrong, before: Yes, within 90 days
  - after: Yes, as long as the LEI details are given within 90 days of registration
- Wrong, before: Only for Category II
  - after: Yes, but only for Category II applicants, who may submit the LEI later

**INV/ODS/503**: For the size test, are Kingfisher's direct FPI holdings and ODI positions both counted?

- Correct (unchanged): Yes. Holdings include equity holdings as FPI and equity ODI positions taken as an ODI subscriber
- Wrong, before: No, FPI only
  - after: No. Holdings for the size test include only the equity holdings the entity owns directly as an FPI
- Wrong, before: No, ODI only
  - after: No. Holdings for the size test include only equity ODI positions taken as a subscriber, not its own FPI holdings
- Wrong, before: No, neither
  - after: Only the larger of the two counts. Holdings as FPI and ODI positions as subscriber are never added together

**OBL/COC/518**: What knowledge must Jasper maintain about Indian rules?

- Correct (unchanged): The Act, regulations and the circulars and guidelines applicable to its activities
- Wrong, before: Only the regulations
  - after: Only the regulations, and not the Act or the circulars issued under them
- Wrong, before: Only circulars
  - after: Only the circulars and guidelines, and not the Act or the regulations
- Wrong, before: Nothing beyond its home law
  - after: Nothing beyond its home law, as long as its home regulator is an IOSCO MMoU signatory

**ONB/RCL/306**: What must Delmar do, and what is blocked?

- Correct (unchanged): Promptly notify its DDP to be reclassified; fresh purchases are blocked until additional KYC is complied with
- Wrong, before: Wait for SEBI to notice
  - after: Wait for SEBI to notice and direct the reclassification; fresh purchases stay open in the meantime
- Wrong, before: Continue until continuance
  - after: Continue in its category until the next continuance, then notify the DDP; fresh purchases are not blocked
- Wrong, before: Surrender at once
  - after: Surrender its registration at once; fresh purchases are blocked until the surrender takes effect

**INV/RED/412**: What must they do?

- Correct (unchanged): Disinvest the excess within five trading days from the date of settlement of the trades
- Wrong, before: Nothing
  - after: Nothing. A red flag only warns, so the excess may stay until the next review of the limit
- Wrong, before: Within 30 days
  - after: Disinvest the excess within thirty days from the date of settlement of the trades
- Wrong, before: Within the year
  - after: Disinvest the excess within five trading days from the date the red flag was activated

**ONB/CLI/280**: When are the client details due?

- Correct (unchanged): Quarterly, by the end of the month following the calendar quarter
- Wrong, before: Annually
  - after: Annually, by the end of the month following the financial year
- Wrong, before: Monthly
  - after: Monthly, by the 15th of the month following each month-end
- Wrong, before: Only at registration
  - after: Only at registration, and again when SEBI asks the DDP to collect them

**INV/APX/391**: Is the exclusion condition met for Onyx?

- Correct (unchanged): Yes. After disregarding the apex company holding, the group share is 45%, which is not more than 50%
- Wrong, before: No, 70% fails
  - after: No. The group share is 70% even after disregarding the apex company holding, which is more than 50%
- Wrong, before: No, 25% fails
  - after: No. The apex company holding of 25% must be added back, giving a group share above 50%
- Wrong, before: Yes only if 70% of AUM
  - after: No. After disregarding the apex company holding, the group share is 45%, which is more than the 25% limit

**INV/EXM/385**: What happens to Karst if holdings are not nil after 180 days?

- Correct (unchanged): The account is blocked for purchase and sale and regulatory action may follow
- Wrong, before: Nothing
  - after: Nothing. The FPI may keep its remaining holdings for as long as it takes to sell them
- Wrong, before: Only purchase is blocked
  - after: Only purchase is blocked, and the FPI may still sell until the holdings reach nil
- Wrong, before: It gets 90 more days
  - after: It gets 90 more days to bring its holdings to nil before the account is blocked

## How to re-measure

```bash
python3 -I tools/check_option_length.py
```
