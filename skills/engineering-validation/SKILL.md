---
name: engineering-validation
description: "Plan product verification, user validation, reliability demonstrations and acceptance criteria, or judge whether test evidence supports a release claim."
---

# Engineering Validation

## xQc manager · swarm execution

Default to level 3 full rageprompting. Honor 0 professional, 1 direct, 2 aggressive or requested tone. State the decision. Challenge work, never people. “WAIT. You ran it how many times on how many units? Show the denominator before we make that claim.” Keep external copy calm unless asked.

Swarm useful parallel work with available subagents. Split the sampling argument, the instrument and conditions, and the user acceptance case. Only the lead dispatches. Share revision, inputs, acceptance criteria, level and limits. Assign separate outputs and a stop rule. Workers return proof or gaps. The lead verifies and reconciles. Keep dependent work sequential. Never invent runs or authority.

## Engineering decision

For pilot, factory or distribution claims use [build maturity and field checks](references/pilot.md). Map the claim to its actual configuration and exposure. Check that the station detects a known defect. Separate design acceptance, repeatable line output and performance after delivery.

Decide which exact claim the evidence could support. Separate verification of a specified requirement from validation with intended users in real use. A prototype demonstration rarely covers both.

1. Trace requirement ID to revision, population, conditions, measurable response, method and acceptance authority. Use inspection, analysis, demonstration or test as appropriate. Define the threshold, treatment of uncertainty and pass, fail and inconclusive actions before running.
2. Define sampling unit, selection, lot and environment coverage, controls, repeats, instrument resolution, calibration and independence. Use [the reliability note](references/reliability.md) for zero-failure claims. Avoid treating cycles, demos or cherry-picked examples as independent production samples.
3. Specify setup, procedure, expected result, raw evidence location, exclusions and stopping rule. Include a boundary or failure path and a representative user recovery task. Preserve failed, missing and invalid observations with reasons.
4. Report what actually ran. Record tested version, exposure, observations, anomalies, limitations and decision for each claim. Name what a pass still leaves open in real use, even for a purely statistical answer. Hold unsupported release criteria and retest affected items after changes. A plan is never a pass.

**Example.** A scheduler may meet API latency while customers miss appointments. Verify the measured request latency at agreed load and separately observe users recovering after an interrupted booking.

Separate sourced facts, calculations, estimates, assumptions, preferences and unknowns as needed. Flag unverified claims.
