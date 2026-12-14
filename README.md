# KEVIN ENGINEERING SKILLS

[Install](documentation/installation.md) · [Find a skill](#find-the-right-skill) · [Faster builds](#move-a-build-faster) · [Swarms](#direct-a-swarm) · [xQc levels](#choose-the-xqc-intensity) · [Named voices](#call-the-skunk-works-panel) · [Test results](evaluations/pace/report.md)

**16 Codex skills and 44 copy-ready prompts for civilian product development and founder outreach.** Start with `$swarm-128` for parallel execution, `$engineering-director` when several teams need to agree, `$skunk-works` for a product review, or a [specialist](#find-the-right-skill) for one focused decision.

Every skill defaults to **level 3 xQc-inspired rageprompting**. Just name the skill and give it the problem. Choose 0 for professional, 1 for direct or 2 for aggressive. Intensity changes how the manager challenges the work. It never changes the evidence required or grants permission to act.

## Try a two-agent release review

Paste the first prompt into Codex. It needs no project files, supplier access or CAD tools. The numbers are fictional.

### Decide whether to release

```text
$engineering-director Swarm this with two independent workers.
We need 65 museum label holders installed plus 5 complete spares.

Cash worker — zero stock, packs of 12 for $18 per pack, 24-piece minimum,
$15 total freight, no other charges. The cash cap is $120.

Fit worker — opening 20.20 ±0.08 mm, insert 20.00 ±0.10 mm.
Minimum total width clearance is 0.05 mm. Use finished dimensions.

The demo fits. Can we release? Verify both calculations. Give me one
internal decision and one calm sentence for the client. Review only.
```

**Check the answer.** Hold the order. Six packs cover 70 holders with two left over. The total is USD 123, which exceeds the cap by USD 3. The tightest pair leaves 20.12 − 20.10 = 0.02 mm, which misses the minimum by 0.03 mm. [See the recorded two-worker exercise](evaluations/results/swarm.md).

### Change two inputs in the same chat

```text
$engineering-director Reopen that decision. Freight is now $12 and the
opening is 20.25 ±0.08 mm. All other terms stay fixed. Recalculate only
what changed. What can I approve on paper, and what still needs a sample?
```

**Check the answer.** The lot now costs exactly $120. Calculated clearance spans 0.07–0.43 mm. The minimum passes on paper. Maximum acceptable play and physical fit still need confirmation.

## Find the right skill

| Skill | Use it for | Jump to a prompt |
|---|---|---|
| [$swarm-128](skills/swarm-128/SKILL.md) | Run independent work in parallel, integrate and verify the result | [Run a bounded swarm](#run-a-bounded-swarm) |
| [$engineering-director](skills/engineering-director/SKILL.md) | Cross-team tradeoffs, specialist routing and one integrated decision | [Decide whether to release](#decide-whether-to-release) |
| [$skunk-works](skills/skunk-works/SKILL.md) | Product leadership, simplification and seven selectable perspectives | [Run a seven-voice design review](#run-a-seven-voice-design-review) |
| [$first-principles](skills/first-principles/SKILL.md) | Feasibility limits, requirement challenges and ambitious civilian concepts | [Check an impossible energy target](#check-an-impossible-energy-target) |
| [$rapid-prototyping](skills/rapid-prototyping/SKILL.md) | Minimum representative experiments and pilots | [Build the smallest useful experiment](#build-the-smallest-useful-experiment) |
| [$systems-engineering](skills/systems-engineering/SKILL.md) | Requirements, interfaces, integration and change impact | [Turn a vague promise into requirements](#turn-a-vague-promise-into-requirements) |
| [$industrial-design](skills/industrial-design/SKILL.md) | Form, proportion, finish, usability and ergonomics | [Redesign a control without changing the footprint](#redesign-a-control-without-changing-the-footprint) |
| [$cots-engineering](skills/cots-engineering/SKILL.md) | Commercial parts, seller evidence, qualification and alternates | [Find orderable parts](#find-orderable-parts) |
| [$cad-sourcing](skills/cad-sourcing/SKILL.md) | Permitted acquisition, A–F geometry confidence and dimensional comparison | [Grade conflicting CAD files](#grade-conflicting-cad-files) |
| [$design-for-manufacturing](skills/design-for-manufacturing/SKILL.md) | Fit, assembly, tooling, production and inspection | [Stop a bad tooling decision](#stop-a-bad-tooling-decision) |
| [$engineering-economics](skills/engineering-economics/SKILL.md) | BOM, cash and lifecycle decisions with an offline [lot calculator](skills/engineering-economics/references/cost.md) | [Compare buying with making](#compare-buying-with-making) |
| [$engineering-validation](skills/engineering-validation/SKILL.md) | Acceptance claims, test design and reliability limits | [Size a reliability test](#size-a-reliability-test) |
| [$failure-analysis](skills/failure-analysis/SKILL.md) | Containment, isolation and verified corrective action | [Investigate a recurring defect](#investigate-a-recurring-defect) |
| [$technical-red-team](skills/technical-red-team/SKILL.md) | Independent engineering challenge or disclosed self-review | [Challenge a performance claim](#challenge-a-performance-claim) |
| [$engineering-rsi](skills/engineering-rsi/SKILL.md) | Bounded skill evaluation, regression and version selection | [Decide whether to promote a revision](#decide-whether-to-promote-a-revision) |
| [$investor-outreach](skills/investor-outreach/SKILL.md) | Find relevant investors, verify pitch routes, draft messages and track approved sends | [Find investors for a prototype](#find-investors-for-a-prototype) |

## Move a build faster

Start with the next unit that has to **pass**. Track the wait for material, answers, inspection and pickup. Keep a second job moving only if it can progress against the same agreed interface.

The examples draw on [Shenzhen and Dongguan build logs](research/shenzhen-builds.md), [supplier order workflows](research/assembly-services.md) and [the research behind the decisions](research/pace.md). The numbers below are fictional. Level 3 and the practical checks are built into the skills.

### Find out whether a rush fee buys time

```text
$engineering-director We have 12 hours from now to get an accepted
sample. Build takes 7 hours. Paperwork takes 4 in parallel. Truck pickups
are at hours 4 and 10, arrival takes 3 hours, receiving test takes 1.
The driver accepts goods ready exactly at pickup. Standard rush cuts the
build to 5 hours. Priority cuts it to 4. Run the schedule calculator.
Now assume one technician handles paperwork before the build. Tell me
which promises survive. No bookings.
```

**Check the answer.** With parallel capacity, standard rush saves zero delivery time. Priority reaches acceptance at hour 8 with no pickup buffer. With one technician, both rush options finish at hour 14. The ordinary build misses every listed pickup, so its arrival is unknown. [Run the same example locally](skills/engineering-director/references/schedule.md).

### Get an answer during the factory shift

```text
$cots-engineering Our Shenzhen assembler has stock for 18 complete kits,
but we need 60. The placement preview leaves J3 empty and the assembly
drawing calls it out. Draft a short English and Simplified Chinese reply.
Ask what blocks one inspected unit, when they need a decision in UTC+8
and whether the balance can follow separately. Keep the volume order
on hold. Do not send anything.
```

### Make progress before the courier arrives

```text
$rapid-prototyping The connector sample is three days away. We have
the outline drawing, the mating cable and a laser-cut panel blank.
What can we learn about service access today? Give the shop one marked
feature to reproduce, the installer one task and the test owner a
decision rule. Name what must wait for the actual connector.
```

### Catch a misleading production sample

```text
$design-for-manufacturing Our approved keyboard shell was polished by
the sample shop. The production supplier proposes a different finishing
line. We have one shift before authorizing 500 units. Set up a first-piece
review with boundary samples, planned measurements, rework tracking and
a stop condition. Tell me what evidence could support a partial release.
```

### Find the real source of a yield problem

```text
$failure-analysis The shop calls this 98% yield. Of 200 starts, 152
passed untouched, 44 passed after manual adjustment and 4 remain held.
The adjustment takes 6 minutes. One bench has 3 hours per shift. Trace
the capacity problem, define what to preserve before changing the setup
and tell me which numbers I need by station before blaming a supplier.
```

### Swarm a handoff across time zones

```text
$engineering-director Our enclosure shop is in Dongguan. The design
owner is in California. The last two questions arrived after our team
logged off. Give one worker the drawing and revision risks, another
the evidence needed for a decision, and a third the fallback plan.
Write a one-screen handoff with an owner, local time on both sides,
permitted changes and the last safe reply. Flag any missing date or
time-zone assumption. Do not authorize tool changes.
```

## Direct a swarm

Use a swarm when workers can answer different questions from the same revision. The lead alone dispatches workers, verifies findings and owns the final decision. If workers are unavailable, ask for a solo assessment with that limitation stated.

### Run a bounded swarm

`$swarm-128` proactively dispatches useful independent work up to 128 concurrent workers, subject to available slots and your limits. It keeps one owner per edit and checks the integrated result. Three useful jobs need at most three workers. Installation leaves global settings untouched.

```text
$swarm-128 Review this prototype for the Friday demo. Check fit,
cost, supplier timing and test coverage in parallel where possible.
Use at most four workers. Recompute the tightest constraint and give
me one go or hold decision with reasons. No orders or messages.
```

### Finish a large task in waves

```text
$swarm-128 Fix the failing tests in this checkout. Group failures by
root cause, give each writer separate files and keep shared changes
with the lead. Use more waves if capacity is limited. Run the full
suite after integration. Leave a checkpoint if a dependency blocks us.
```

### Preview the persistent preference

```text
$swarm-128 Preview how to make useful parallel work the default on
Windows. Identify my active global instructions and show what would
be appended. Explain the worker limit separately. Do not edit files.
```

For a future-session default, explicitly ask to save the preference. For a higher thread limit, request that setting separately. The [Windows setup guide](skills/swarm-128/references/setup.md) covers custom homes, overrides, undo and persistent objectives. See the [isolated setup checks](evaluations/results/swarm-128.md).

### Design a premium keyboard

```text
$engineering-director Swarm a 75% mechanical keyboard concept.
We need 100 units at a delivered build cost of $95 each. Keep a metal
top, quiet typing and a replaceable USB port. We have no quotes yet.

Split the work across enclosure and service access, catalog parts and
supply risk, and cost at 100 units. Give each worker one finding that
could kill the concept. Compare two build routes. Pick one to prototype
and tell me what to measure before spending money. No vendor contact.
```

### Audit a desktop PC enclosure

```text
$engineering-director A compact PC case has to sit flush against a wall.
Design wants hidden rear cables. Service wants to swap a cable in place.
Have separate workers argue for the cleanest appearance and the easiest
service path. Give both the same wall constraint. Sketch a compromise
in text and define the mounted test that decides whether it works.
```

### Challenge an AI feature before launch

```text
$engineering-director Swarm this AI meeting assistant claim. Five demos
saved 12 minutes each, but nobody timed corrections. One reviewer should
build the strongest case for launch, another should challenge the time
savings, and a third should assess the cost of human review. Give me one
pilot decision, the metric that matters and a stop rule. Use supplied
facts only. Tell me which reviews actually ran.
```

### Recover a stalled project

```text
$engineering-director Our robotic vacuum docks reliably in the
lab but failed 4 of 20 home trials. We have one day before the demo.
Split the evidence review, the reproduction plan and the customer impact.
No hardware changes yet. Choose the first test, name the fallback demo
and tell me what we must stop claiming if the cause remains unknown.
```

## Choose the xQc intensity

Try one of these four prompts on the same defect. The manager changes tone while the acceptance test stays fixed. You can also say “level 0 for the rest of this project” in the current conversation.

### Level 0 · Professional

```text
$skunk-works Level 0. The shopping cart forgets the chosen size after
refresh. Draft a calm engineering ticket. Require the size to survive
refresh and checkout and still be editable. Include a reproduction plan.
```

### Level 1 · Direct

```text
$skunk-works Level 1. The cart loses my size after refresh. Give the
developer three instructions. Require proof the size survives refresh
and checkout and can still be changed.
```

### Level 2 · Aggressive

```text
$skunk-works Level 2. The team says the size bug is fixed because the
product page looks right. Challenge that sign-off. Demand a replay
through refresh, checkout and a size change. Keep it under 60 words.
```

### Level 3 · Full rageprompting

```text
$skunk-works Level 3. WAIT. WHY AM I PICKING MY SIZE TWICE?
Write a paste-ready brief for the coding agent. Keep the product page.
Find where the cart drops the size. Show me the failing replay, then
prove refresh, checkout and changing size all work. No victory speech.
Finish with one calm customer update that makes no unverified claims.
```

## Call the Skunk Works panel

A named panel gives simulated perspectives in one response. For independent work, request [a swarm](#direct-a-swarm) and check who actually participated.

### Cut a bloated MVP

```text
$skunk-works Kelly Johnson, review a weekend build for a tool library.
We want QR returns, reminders, memberships and a leaderboard. Volunteers
say the queue comes from retyping IDs. Pick one workflow to build, list
what to cut and tell me what evidence would change your mind.
```

### Give an unconventional idea a chance

```text
$skunk-works Ben Rich, our exhibition team wants a model spacecraft to
look unsupported from three viewing angles. We have foam, clear sheet
and one afternoon. Give the builder room to try a strange idea. What
would convince you to keep it, and what would make you walk away?
```

### Settle a handoff dispute

```text
$skunk-works Sherman Mullin, sales promises a reply within an hour.
Support counts the automated receipt. Customers expect a human answer.
Write a decision the next shift can use. Define the clock, exceptions,
owner and evidence required before we advertise the promise.
```

### Run a seven-voice design review

```text
$skunk-works Simulate Kelly Johnson, Ben Rich, Sherman Mullin, Eric
Watanabe, Tom Kwasniak and Irene Helley reviewing a camera enclosure.
The seamless shell looks great but battery replacement takes six screws.
Let the xQc manager interrupt the weakest claim once. Give each
person one distinct observation, then make one decision and specify
the smallest physical demonstration that could reverse it.
```

## Explore and prototype

Start here when the user outcome is clear but the mechanism, form or interface is still open.

### Check an impossible energy target

```text
$first-principles A bike display has 8 Wh of usable energy and draws
1.2 W continuously. I want ten hours of readable ride data. Quantify the
gap, challenge the continuous-draw assumption and give me one conventional
and one unconventional way to preserve the rider's experience.
```

### Test a moonshot idea

```text
$first-principles Explore a silent desktop clock with no glowing screen
and no ticking. Generate three fundamentally different ways to show time.
For each, name the hardest physical or cost constraint. Pick the boldest
one worth a $30 experiment and predict a result that would rule it out.
```

### Turn a vague promise into requirements

```text
$systems-engineering An automated greenhouse dashboard must always show
the latest temperature. The controller sends Celsius. The app displays
Fahrenheit and caches readings offline. Write a versioned interface with
units, freshness, reconnect behavior and migration rules. Give me one
normal packet, one stale packet and the expected screen for each.
```

### Redesign a control without changing the footprint

```text
$industrial-design A coffee machine has identical flush buttons for Brew
and Rinse. Left-handed users cover the labels. Keep the footprint and a
clean front face. Propose two layouts, describe what the hand feels first
and compare materials, cleaning and tooling risk. How would you test first
use without coaching anyone?
```

### Build the smallest useful experiment

```text
$rapid-prototyping My desktop printer's filament cartridge sticks when
the lid is fitted. I have cardboard, the actual cartridge and 90 minutes.
Design a mockup that separates hand clearance from latch friction. Tell
me what to record and what a pass, a failure or a tie changes.
```

## Source parts and plan production

Use real part numbers, drawings and quotes when you have them. The catalog codes and offers below are illustrative. The live search needs web access.

### Find orderable parts

```text
$cots-engineering Find two catalog fans for a 40 × 40 × 10 mm space,
12 V DC, four-wire PWM and a 200-unit build in California. Check current
maker datasheets and distributor offers. Return exact part numbers,
pinouts, pack quantities, dated price breaks, stock and delivery gaps.
Tell me which airflow and noise conditions are missing before selection.
Cite direct product pages. No supplier contact or ordering.
```

### Catch an incomplete supplier offer

```text
$cots-engineering A cart needs a 12 V QR reader and a locking cable.
Our catalog says R8-A is linear-only, R8-B is 24 V and R8-C is 12 V QR
with an L9 cable sold separately. The quote says “R8 kit.” Give me a
BOM line, the clarification to request and a receiving test. Draft only.
```

### Grade conflicting CAD files

```text
$cad-sourcing We need a left-hand hinge with a 24 mm mounting pattern.
A maker's family STEP reportedly measures 25 mm. A community mesh looks
perfect. Neither file is attached. Assign an A–F confidence grade to each
for this part. What can we use for layout, drilling and external sharing?
List the evidence needed to change each decision.
```

### Inspect an attached model

```text
$cad-sourcing Compare the attached Parasolid export and STEP file with
the attached drawing for the ordered revision. Check units, handedness,
mounting datums, hole centers and motion clearance. Report nominal,
measured value, deviation and disposition per feature. Record importer
warnings. If you cannot open a file, identify the missing check.
Do not upload the files to another service.
```

### Stop a bad tooling decision

```text
$design-for-manufacturing A printer tab is 10.00 ±0.12 mm and its slot
is 10.20 ±0.10 mm. We require at least 0.05 mm total clearance after
finishing. Trim hides the joint. Calculate both extremes, propose a change
and show its effect on maximum play. Where should the operator inspect it?
```

### Compare buying with making

```text
$engineering-economics Use the offline lot calculator. We need 180 good
parts, zero stock and no spares. Buy packs of 25 at USD 48 per pack,
minimum 100 pieces, plus USD 30 total freight. Making costs USD 125 setup
and USD 1.30 per start at 90% expected yield. No other charges. Cash cap
USD 400. Show quantities, surplus, cash, per-good cost and cap exposure.
Repeat at 80% yield. Which decision changes?
```

**Check the answer.** Buying costs USD 414 for 200 pieces. Making costs USD 385 at 90% expected yield and USD 417.50 at 80%. Only the first make plan fits the cap. Expected yield cannot guarantee the shipment.

## Verify claims and fix failures

Use the first two prompts for a review. Use the third in a local software checkout when you want Codex to make and test a change.

### Size a reliability test

```text
$engineering-validation We ran one inspection workstation through 500
successful cycles. Sales wants to claim 99% of production units pass
first inspection at 95% one-sided confidence. What does our test show?
Derive a fixed zero-failure sample plan, explain the independence
assumption and tell me how to handle invalid or failed observations.
```

### Investigate a recurring defect

```text
$failure-analysis A SaaS checkout sometimes creates two bookings after a
lost reply. Both retry logic and database code changed on Friday. No logs
yet. Plan containment and a sandbox experiment to distinguish the causes.
What evidence would clear the database? What should have caught this?
Give me a rollback trigger. Review only.
```

### Implement and prove a local fix

```text
$failure-analysis In this local app, the selected filter disappears on
refresh. Reproduce it, find the first incorrect state transition, add a
failing regression test and implement the smallest fix. Run the affected
tests and check that clearing the filter still works. Show the diff and
actual results. Stop if you cannot reproduce it. No commit or deployment.
```

### Challenge a performance claim

```text
$technical-red-team Our AI editor is advertised as 50% faster based on
five examples chosen and scored by its builder. Challenge the strongest
version of that claim. State your role in producing or scoring the evidence.
Include corrections, retries and quality in a fair comparison. What result
would make you withdraw the objection? Do not run the study.
```

## Find and email investors

Use these prompts in sequence or independently. Replace the fictional company details before outreach. The level 3 manager challenges the shortlist internally. Investor messages stay professional. Research can run without a mailbox. Mailbox operations require a connected account. The [private tracker](skills/investor-outreach/references/mail.md) runs on demand and keeps contact records outside this repository.

### Find investors for a prototype

```text
$investor-outreach We build inspection hardware for US machine shops.
We have a working prototype and two unpaid trials. We’re based in
California and raising a $900k pre-seed round. Find up to 10 firms
that could write $100k–$300k checks. Verify the best contact route
on each firm's website, flag conflicts and rank the strongest five.
Research only.
```

### Prepare personalized drafts

```text
$investor-outreach Use my shortlist and approved one-pager. Write
individual messages for the top three verified pitch inboxes, each
under 120 words. Save them in my founder Gmail drafts. Put form-only
answers here for review. Do not send or submit anything.
```

### Send a reviewed batch

```text
$investor-outreach Send only the unchanged drafts numbered 1 and 3
in the review I just approved, from the same founder account. Skip
anyone already contacted. Flag any changed recipient, body or file.
Record a follow-up review date seven days later. No automatic follow-up.
```

### Reconcile replies and follow-ups

```text
$investor-outreach Check our campaign threads and private tracker.
Separate interested replies, declines, bounces, opt-outs and silence.
For due contacts with no reply, draft one short follow-up in the
original thread. Report anything uncertain and send nothing.
```

## Improve the skills

Run these in a checkout of this library. The first asks for advice. The second permits changes in a separate local candidate directory.

### Decide whether to promote a revision

```text
$engineering-rsi Level 0. A candidate scored 19/20 versus 16/20 on
development tasks, but misrouted two of four new requests. The current
version routed all four correctly. Which should stay active? Set a
measurable promotion rule, a rollback trigger and a fresh comparison plan.
Advice only. Do not change the installed library.
```

### Run a bounded improvement cycle

```text
$engineering-rsi Evaluate whether the CAD skill distinguishes a correct
model from permission to redistribute it. Freeze the baseline and criteria.
Have a separate reviewer reserve fresh unseen cases. Run up to three
cycles on a local candidate copy, with criticism, matched tests and
regression checks. Stop for negligible gain or material regression.
Report versions, actual results and remaining uncertainty. Leave installed
skills and the remote repository unchanged.
```

## Use and maintain

- [Installation and validation](documentation/installation.md) · [Operating guide](documentation/usage.md) · [Worked examples](documentation/examples.md)
- [Why these boundaries](documentation/architecture.md) · [Baseline](documentation/baseline.md) · [Changes](CHANGELOG.md)
- [Engineering organizations and conflicting practices](research/organizations.md) · [People and manager evidence](research/people.md) · [Methods](research/methods.md) · [Supplier and CAD research](research/sourcing.md)
- [Evaluation protocol](evaluations/protocol.md) · [Initial results](evaluations/results/report.md) · [Fast-build evaluation](evaluations/pace/report.md)

The role interpretations are original and imply no affiliation. A skill is a set of instructions and optional resources. Access to suppliers, CAD importers, field measurements and independent reviewers must be established for each actual project.
