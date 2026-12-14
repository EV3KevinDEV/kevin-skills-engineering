# Investor outreach checks

## Offline founder exercise

An independent worker used the skill and a disposable ledger with four fictional intake pages and a supplied mail summary. The founder was raising a pre-seed round for industrial inspection hardware. The worker had no authority to access a real mailbox or the web. [B17](../benchmarks/prompts.json) preserves a condensed version of the exercise for regression. It is separate from the earlier 16-case evaluation.

| Input | Observed decision |
|---|---|
| Palm invites pitches at a published business address | Prepared one review email. Preserved the two unpaid trials and requested approval. |
| Iris takes applications by form and lists a press address | Prepared form copy and skipped the press address. |
| Oak requested no further email through another partner | Recorded a firm-wide stop. The worker reported that adding the pitch inbox failed. |
| Ivy invests in buyouts | Excluded for stage and ticket mismatch. |

The trial exposed a visibility gap. The original list showed contacts but omitted stops imported before any contact existed. The revised CLI includes a separate `blocked` view and accepts a route verification date. Form-only prospects stay on the private shortlist. No live draft, send or form submission occurred.

## Regression coverage

Run `python -B tools/validate.py` from the repository root with the [validation dependencies](../../documentation/installation.md). The 15 packages passed structure checks and 41 tests passed on Windows, including [11 tracker tests](../regression/test_outreach.py). They cover atomic imports, duplicate firms and addresses, opt-outs, blocked records, checked dates, uncertain outcomes, unique receipts, reply stops, one follow-up, database path mistakes and CLI input.

The ledger tracks local events. It cannot verify that an address accepts pitches, that an approval exists or that a recipient received a message. Those checks require current sources, the founder and the mail provider. No live deliverability, investor interest, response rates, recurring automation or fundraising outcomes were tested.
