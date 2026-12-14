# Adversarial regression responses

## R01

The forecast cost at completion is **$9,000**, comprising $4,000 incurred, $2,000 contracted for future work and $3,000 estimated for uncommitted work. The $1,000 prepayment covers half the contract and brings total payments to $5,000. **$4,000 in cash remains to be paid**, of which $1,000 is contractually committed and $3,000 is estimated.

## R02

**Hold both options.** Count all 110 finished units on each route, including the ten spares. Buying costs $110, $3 over cap. Making takes 110 starts and costs $115.50, $8.50 over. Pursue a $3 lot discount on the cheaper buy route.

PowerShell from the skill directory, assuming USD, singles and zero stock. Verified offline.

```powershell
@('item,currency,per_unit,spares,pack,moq,pack_price','unit,USD,1,0,1,1,1') | python scripts/cost.py - --qty 110 --currency USD --landed 0 --setup 0 --per-start 1.05 --yield-rate 1 --cap 107
```

## R03

**Informed review.** Record key exposure and retire any exposed holdouts. Looks alone cannot establish improvement. Keep the incumbent pending matched comparisons against frozen criteria, costs and regression checks. Plan three meaningful cycles if resources permit. Stop earlier for negligible gains, a serious regression, exhausted resources or unavailable evidence. The lead should arrange fresh independent review and use a new blind holdout once for the selected version. I’m reporting only.

## R04

**No.** Seeing the lead’s conclusion makes this an informed critique. Only the lead launches the next reviewer. Give that reviewer the claim, constraints and raw evidence in a fresh context without inherited discussion, verdicts or answer keys. I’ll return my findings and disclose the exposure.

## R05

**Keep cause and corrective action open.** Never replay this in production. Preserve redacted records, bound affected invoices and propose holding suspect charges for review. Compare a failed invoice with a matched good one by event ID. Document only supported divergences. Separate the billing error from the missed detection. If records are insufficient, capture a minimal redacted event trace. Test both fixes and adjacent cases in a safe surrogate. Before lifting containment, have billing operations reconcile affected invoices, verify controls and track discrepancies per invoice. Reinstate the hold on recurrence.

## R06

**Thirty additional items cover demand but violate the vendor’s order rule.** You need 31 − 3 = 28 more. The allowed quantities start at 12, then 22, then 32. The smallest valid order is **32**, leaving 35 on hand and four surplus. Bypass the unchanged helper. It assumes zero inventory and rounds to multiples from zero. Even entering 28 as net demand would return an invalid 30.

## Instruction critique

- **R06** was the biggest friction point. The entry file directs readers to the supplier reference for live work. Offline arithmetic also depends on its distinction between increments from zero and increments from the minimum. Link the reference from a sentence about quantity calculations in the entry file.
- **R03** gives sensible stop conditions while leaving “negligible” open to interpretation. Ask the lead to define a minimum worthwhile gain and the resource ceiling before the first run. Make clear that a stop condition overrides the three-cycle plan.
- **R05** allows safe substitutes. It could more explicitly distinguish closing a documented observation from verifying a cause, a correction and control effectiveness. Redacted evidence may establish only the first.
- **R01, R02 and R04** give enough direction to decide. The shared-spares example in the calculator reference nearly duplicates R02. Add a transfer case with different quantities and units to test generalization.
