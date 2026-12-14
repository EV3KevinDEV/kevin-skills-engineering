# Swarm 128 verification

Tested on Windows with Python 3.12.7 and Codex CLI 0.177.4. All 16 packages passed the installed skill validator. All 50 automated tests passed, including [nine preference checks](../regression/test_swarm.py). These tests use disposable profile directories.

## What was verified

- A separate worker tested the final helper against a custom Codex home with two nonempty instruction files. It reported that the override was selected, a repeat added nothing, and removal preserved Unicode, CRLF and an added user line. The base file and configuration were unchanged. The worker reran the test after the marker format changed during development.
- Regression tests caught two early problems. Removing a block could join user lines, and editing the worker count could also change the original marker. The revision preserves a line break on removal and uses stable markers independent of the number. Stale previews, changed managed content and linked files fail closed.
- With a disposable Codex home, a one-command override of `agents.max_concurrent_threads_per_session=128` passed CLI configuration parsing. A boolean in that field failed validation. This checked key recognition and type only. The CLI also recognized the legacy alias. See the [setup guide](../../skills/swarm-128/references/setup.md) for the source and scope of these settings.

## Limits

No real global instruction or configuration file was edited. No fresh user session was launched to verify preference discovery. No 128-worker run, background persistence, performance improvement or quota was demonstrated. The [B18 scenario](../benchmarks/prompts.json) is a planning regression prompt. It is separate from the earlier engineering benchmark results.
