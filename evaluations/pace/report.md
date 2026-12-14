# Would a faster shop change the delivery date?

In [case P1](final.md#p1), taking four hours off the board build saves **zero** time at delivery. The keycaps still miss Monday's van. A $45 rush on keycaps saves three hours in the shop and a full day at delivery. Both the previous and revised skills made that call. The measured gains came from handling a production defect and getting a usable answer from the assembler.

## What changed in the decisions

| Saved run | Checks met | Engineering consequence |
|---|---:|---|
| [Previous library](before.md) · 6e40c8b | 14/18 | Left gaps in the supplier reply, defect containment and evidence for restarting production. |
| [First revision](after.md) | 16/18 | Preserved the untrimmed samples and required evidence by cavity and process before promising throughput. Both languages still missed the BOM revision and approval cutoff. |
| [Selected revision](final.md) · 8b0e450 | 18/18 | Asked the shop to reconcile all three files and give the last approval time in both languages. Retained the earlier decisions. |

See the [first comparison](graded.md) and [final grading](final-review.md). The marks measure how many specified checks the saved answers covered. They cannot establish a time saving in a real build.

## Three rounds

1. **Decisions.** Freeze the [tasks](prompts.json) and [criteria](criteria.md) before editing. Compare the old packages against guidance drawn from [firsthand accounts](../../research/shenzhen-builds.md), [assembly workflows](../../research/assembly-services.md) and [local supplier and test practices](../../research/pace.md). Keep the manufacturing gains. Investigate the outstanding supplier misses.
2. **Execution.** A [separate reviewer](criticism.md) reran the pickup example with one operator and found a missed deadline. The [schedule tool](../../skills/engineering-director/references/schedule.md) now rejects overlapping assignments to the same named resource. The caller must supply the feasible order. The review also exposed a recovery problem after partial upgrades. The [installation guide](../../documentation/installation.md) covers restoring to empty paths. The supplier instructions now require matching revisions and an approval cutoff.
3. **Regression and transfer.** Repeat the six tasks on the selected packages and grade all checks again. Run the four new tasks once with the same packages. Stop after this selection check and retire the cases without tuning to them.

## Transfer to new problems

A separate author prepared the four inputs and [grading key](retired/key.md) before the revisions. We checked their hashes before opening them for the run. Each fresh respondent received a single task and its assigned skill material. A separate grader credited **12/12** checks. Read the [evidence and wording caveats](holdout-review.md), including the implied filming time and the approval status of the second source.

| Task | Decision tested | Response |
|---|---|---|
| [H1](retired/H1.json) | Can one retest recover the exact color mix before shift handoff? | [Shift note](retired/H1.md) |
| [H2](retired/H2.json) | Can one technician meet the upload cutoff while tending two machine cycles? | [Minute-by-minute schedule](retired/H2.md) |
| [H3](retired/H3.json) | Which approved source meets the cap and cutoff after inspection loss? | [Purchasing decision](retired/H3.md) |
| [H4](retired/H4.json) | Can a museum publish a smaller group without breaking links? | [Release decision](retired/H4.md) |

## Scope and cost

Each development run used one fresh respondent for the entire six-task batch, with a 150-word target per answer. Graders were separate from respondents and could see version labels. Separation relied on instructions and context, with shared filesystem access. One answer per case per version leaves model variation unresolved. The transfer set has no comparison run. These exercises used assigned skills and synthetic inputs. They cannot measure automatic routing, actual factory performance or repeatability. No supplier was contacted and no hardware was qualified.

All 14 packages passed validation and [30 automated tests passed](validation.md). Summed entry text grew from 8,076 to 8,922 tokens using LF-normalized o200k_base counts. Optional guides account for 10,909 more if loaded together. Actual cost depends on selected packages, references and delegation. The [original library evaluation](../results/report.md) covers the earlier tasks and their remaining limitations.
