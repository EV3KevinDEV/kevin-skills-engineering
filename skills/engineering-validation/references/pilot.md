# Ask what the build actually proved

Build labels vary. Use the team's vocabulary and map each decision to the available evidence. Reuse existing tests only on compatible revisions and conditions. These are maturity questions, not mandatory meetings or fixed lot sizes.

| Question | Evidence that moves the decision | Still open |
|---|---|---|
| Does the mechanism work? | Controlled comparison with the disputed geometry or workload | Integration and production spread |
| Does the integrated design work? Often called EVT | Representative assembly, actual interfaces and logged failure modes | Final configuration, supplier and process changes |
| Does this production design meet its claims? Often called DVT | A controlled configuration with production materials, tools and approved exceptions. Functional, reliability and user checks at relevant limits. | Repeatable output at planned rate |
| Can the line deliver? Often called PVT | Intended operators, stations, process, inspection, first-pass yield, rework load and sustained accepted throughput | Other lines, later lots and field performance |

A passed stage label cannot release a different configuration. For each deviation, name which claims survive, what needs retest and who can accept the remaining risk. Keep useful exploratory work going while holding only the unsupported commitment.

## Prove the test can detect a bad unit

Where feasible use a known good and a known bad reference with a documented defect. Verify the station distinguishes them and records the right serial, setup and result. Repeat after fixture, software or limit changes. If a control fails, segregate output and invalidate affected results since the last verified check. Restore the correct fixture, program and limits, repeat the controls and retest affected units before release.

## When the field disagrees

Track the same serial at the bench, after packing, after representative transport and after normal setup. Hold configuration, measurement method and datum constant. Preserve as-received evidence before adjustment. Compare the proposed packaging with the previous version and an unexposed control where informative. A convenient delivery that bypasses the suspected exposure cannot validate the route.

Write a useful acceptance line in plain language. For example, “On each identified unit, record the alignment reading using fixture G before packing and before adjustment after transit. Hold units outside the released drawing limits. Treat readings overlapping a limit under the agreed uncertainty rule as unresolved. Verify the user's first task after setup.” A plan still needs actual limits, sampling, representative exposure and an acceptance owner.
