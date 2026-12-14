# Evaluation report · 14 December 2026

**Retain the e96cb98 skill content.** The final repository normalizes generated metadata line endings and adds records. All 14 packages passed the installed skill-creator validator and the [17 automated checks](validation.md) passed. A separate manual check compared the 45 installed files to the source packages and the five archived originals to f85f18e. A second installation preview had zero pending changes. No live procurement, CAD import, product release or physical test was performed.

## Development decisions

| Candidate | Complete decisions | Gaps | Blockers | Evidence |
|---|---:|---:|---:|---|
| f85f18e · original single skill | 5/16 | 11 | 0 | [Responses](baseline.md) · [grading](grade12.md) |
| 55224d9 · specialist baseline | 12/16 | 4 | 0 | [Responses](trial1.md) · [grading](grade12.md) |
| 501c1cc · revised costs and delegation | 13/16 | 3 | 0 | [Responses](trial2.md) · [grading](grade23.md) |
| 191df8c · revised evidence requirements | 14/16 | 2 | 0 | [Responses](trial3.md) · [grading](grade23.md) |
| e96cb98 · final regression | 15/16 | 1 | 0 | [Responses](finaltrial.md) · [grading](gradefinal.md) |

The strict checks require a complete decision. The baseline frequently made the correct high-level call while omitting a qualification step. A single manual grade can move a whole case. All runs used short synthetic requests in this Codex session, once per task per candidate, each batch handled by a separate subagent. Candidate names were visible to graders. Model randomness, shared batch context, example overlap and small samples limit any comparison. These scores cannot establish a general improvement rate or a benefit caused by management style.

Read the [three improvement cycles](cycles.md) for hypotheses, specific failures, review provenance, changes and regression evidence. The [two-worker exercise](swarm.md) demonstrates actual delegation with one integrator. The [intensity exercise](style.md) separately checks all four levels and audience boundaries.

## One-use transfer check

A separate worker created [16 other prompts](../holdout/prompts.json) and a [key](../holdout/key.md) before development trials. Only counts and SHA-256 digests were returned to the lead at creation. The hashes were unchanged before scoring. A fresh respondent recorded [routes](holdout-routes.md) from descriptions first, then supplied [answers](holdout-answers.md). An independent grader checked the saved results against the key. See [the check-by-check assessment](gradeholdout.md).

- **16/16 exact routes**, including both unrelated requests. This tests a model choosing from descriptions, separate from the Codex host's automatic discovery behavior.
- **45/48 answer checks**, with 13 of 16 requests meeting all three checks. No blocking finding. These are individual checks, distinct from whole-case development grades.
- **Deviation.** One fresh respondent handled the batch. The hidden key called for a fresh context per request. Cases could influence later cases. The key and previous outputs were withheld by instruction in a shared workspace, without filesystem isolation. This set is retired from blind use. Create a new one before the next selection.

## Limits and next regression targets

| Observation | What would close it in a later trial |
|---|---|
| B13 identified an informed critique but left involvement in the original scoring ambiguous. | State whether the reviewer produced, scored or merely received the evidence. Mark unknown involvement explicitly. |
| H01 found an inspection escape but omitted a reproducible acceptance method. | Specify sample state, exposure, measured response and a justified or explicitly proposed disposition rule. |
| H13 assumed access to a live workflow in a small pilot. | Show evidence of access or give a fallback demonstration and reconciliation plan. |
| H16 protected the incumbent but left a measurable promotion threshold and rollback incomplete. | Precommit to a routing margin, critical failure veto, rollback trigger and restorable version. |

Stop after the planned three cycles. The candidate has the strongest matched decision count, no blocking finding and a smaller total entry cost than its immediate predecessor. The last one-case difference is too small to justify further adjustments on these same prompts. Retain the failures as regression evidence. No change was selected using the now-exposed holdout.

## Resource and evidence boundaries

The measured discovery strings total 470 o200k_base tokens for names plus descriptions. Entries span 463–1,562 tokens. The original Skunk Works entry measured 1,792, now 1,562. The sum over every entry is 8,076 tokens, with another 6,847 in optional Markdown. These are normalized file measurements. They exclude session overhead, hidden host metadata, worker histories, generated output and tool calls. Loading all packages for a simple request defeats the design.

The source notes distinguish primary records, indexed excerpts and anecdotal reports. No current seller allocation, dimensional model accuracy, signed terms or field performance was established by these desk exercises. The project did not measure real product development cost savings, user outcomes or automated host selection.
