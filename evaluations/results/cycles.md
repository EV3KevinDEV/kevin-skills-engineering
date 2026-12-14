# Improvement log

All runs use synthetic civilian decisions. The original baseline and 16 development tasks were committed before editing. The numerical checks in the test suite recompute fixture expectations. They never rate a model answer. Separate fresh-context subagents handled the forward batches and review. Each worker answered a whole batch with a short answer budget, so tasks within a batch can influence one another.

## Round 1 · Coverage and correctness

**Evidence and specification.** Start at f85f18e. Use the [organization comparisons](../../research/organizations.md) to resolve quick experiments versus acceptance, concurrency versus change control and integration versus supplier ownership. Use the [supplier findings](../../research/sourcing.md) to separate identity, geometry, rights and fit. Require one useful route per decision and maintain original service and leadership coverage. Preserve normal management intensity choices while applying the new default requested during development.

**Implementation and criticism.** Candidate 55224d9 added 13 specialties to the revised original. The [independent review](critic1.md) found a deposit error carried over from the incumbent, a spares convention able to reverse a decision, inherited reviewer context, risky reproduction language and open-ended delegation. The [description-only review](routing1.md) selected 15 of 16 designated routes. B16 went to economics, a defensible alternative for the deposit problem that can omit the service pilot. No routing change was justified from that one ambiguous case.

**Comparison and revision.** Compare the [baseline](baseline.md), [first batch](trial1.md) and [paired assessment](grade12.md). The original skill answered all requests, including specialties it lacked. The first specialist trial improved concrete migration, procurement, fit and experiment decisions. Its high-level release judgments were often similar to baseline. Revise to 501c1cc with one dispatch owner, disclosure of inherited context, safe evidence alternatives, a prepaid cost distinction and explicit spares scope. All 14 packages passed validation. Tests increased from 10 to 12 with the two added arithmetic regressions.

## Round 2 · Claims and handoffs

**Evidence and specification.** The [methods review](../../research/methods.md) distinguishes population inference from validation in use and occurrence from escape. Require a short answer to retain those distinctions, record version identity and say who actually reviewed the claim. Test purchasing quantities using an offset minimum and common spares.

**Test and criticism.** Use [batch two](trial2.md), the [six adversarial cases](../regression/adversarial.json), [worker answers and criticism](regress2.md) and [actual two-worker decision](swarm.md). The six responses correctly separated $9,000 cost from $4,000 cash, held both spares options, identified key exposure, declined recursive dispatch, limited production replay and derived an order of 32. The worker pointed out that the quantity rules looked relevant only to online work. The second forward worker also flagged overlap between the cost example and B10, and between a legacy dialogue and B15.

**Revision and regression.** At 191df8c, changed the calculator walkthrough to a different pack and yield example, checked $930 versus $840 with the CLI, directed offline arithmetic to the supplier notes and made verification, detection, reviewer status and version boundaries explicit. Preserved the original public voice examples. Added installation preview, backup and drift tests. All 14 packages and 15 tests passed. See [the next comparison](grade23.md).

## Round 3 · Deployment integrity and instruction cost

**Evidence and specification.** Revisit [the management evidence](../../research/people.md) and [progressive loading](https://developers.openai.com/codex/skills/). Keep an actionable parallel brief everywhere, ensure a decision survives compression, protect external tone and reject an incomplete package before changing an installation.

**Test and criticism.** [Batch three](trial3.md) exercised all packages. The [four-level exercise](style.md) preserved the distinction between a tactile claim and a photo. Level 2 left the decision implicit. [Independent package review](critic3.md) demonstrated an apparently successful install with a missing calculator, a cache problem and a confusing parallel throughput example. A new missing-resource test failed on the old installer and passed after sharing the local-link checks. A separate test covers cache and temporary file contamination.

**Revision and regression.** e96cb98 condensed the shared instructions, clarified reviewer status and worker handoffs, corrected the parallel-worker example and added installer preflight. All 14 packages and 17 tests passed. The optional-resource total stayed constant while summed entry cost fell from 8,448 to 8,076 tokens. Each package remains self-contained. Final batch and holdout dispositions are in [the report](report.md).

## What these trials can establish

These are engineering development observations from one session. Graders had the criteria and could see candidate identity. The [prompt list](../benchmarks/prompts.json) was not hidden during authoring. The original cost example overlaps B16, the voice example overlaps B15 and the earlier calculator example overlaps B10. R02 is close to a development example. They assess regression and instruction following. They provide little evidence of unseen transfer. No task was scored by comparing its words against a template. A manual discovery exercise does not measure the host's automatic skill selector. Nothing here establishes the causal benefit of anger, any specific brand's methods or adding agents.
