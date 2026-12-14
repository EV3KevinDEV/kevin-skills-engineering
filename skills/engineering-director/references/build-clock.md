# Put the next build on a clock

Use only what changes the decision. For parallel tasks identify the actual operator, bench and constrained equipment. Mark shared exclusive resources in the calculator and model their order. Start with the part, file or customer task that must work, who accepts it, where and by when. Translate dates to one time basis. Keep the shop's original cutoff and time zone visible.

## Walk the actual path

1. Trace one unit from current state to acceptance. Distinguish design approval, material allocation, kitting, machine or review queue, setup, run, outside finish, inspection, pack, carrier cutoff, transit and receiving test. Cross out steps that do not apply. Check which event starts each quoted interval, working days, shutdowns and whether the required slot is confirmed.
2. A join waits for the **latest** prerequisite. One operator, machine or fixture shared by two tasks can serialize them. Define who takes the next decision while the shop is open. Missing time or capacity stays unknown. Give an earliest conditional finish and a fallback, not a fictitious date.
3. Work backward too. Subtract transit and acceptance time, take the last usable departure, then subtract pack, inspection and remaining work. That gives the latest intervention time. Allow for a repeat if failure is plausible. Identify the first irreversible commitment before that point.
4. Recalculate the accepted finish under each proposed rush, including changed risks, fees and lost slots. Check for tied constraints. Prefer the lowest-cost change that actually meets the need. For several alternatives use [the offline schedule calculator](schedule.md).

## Spend the waiting time

- **Build owner** — arrange one representative article, the required quantity and a backup route. Confirm that the fallback uses a genuinely different dependency.
- **Interface owner** — freeze only the datum, connector, protocol or envelope needed for parallel work. Lend the shop a mating part or a controlled surrogate where allowed. Identify the revision and any limits on use.
- **Test owner** — prepare the fixture, benchmark input, reference unit and failure criterion while the article is made. Try the check against a known failure before the courier arrives.
- **Lead** — reconcile the three answers on the same revision. Collapse roles for small jobs. When remote, agree a time for the shop to show the part ID, setup and reading together. Record the disposition and confirm the shop received it.

## A shift handoff someone can use

Fictional example. The front panel must arrive at the bench by 18:00 local. The carrier leaves at 15:00, transit takes two hours and receiving inspection takes 30 minutes. Packing and first-piece inspection require 45 minutes before pickup. The part must be ready for inspection by 14:15. Reserve 15 minutes each for measurement, disposition and packing. Confirm the carrier accepts a handoff at departure. The next carrier is tomorrow. Faster cutting helps only if finishing can also meet 14:15.

> Rev D panel, first piece only. Shop reports binding at the coated lip. Show the finished opening from datum A and the plug insertion with the actual collar. Design owns the disposition. Shop needs the part by 14:15, the reading by 14:30 and written disposition by 14:45. On a miss, hold the lot and notify the packing lead. Use the locally printed corner for today's reach study and keep coated fit open.

For software, replace a supplier slot with a review window or integration environment. Exercise a contract stub while waiting, preserve the rollback and repeat the same case against the live dependency when authorized. A stub establishes behavior only for its programmed responses.
