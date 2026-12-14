# Will expediting change delivery?

Save the example as `plan.json`. From the skill directory, run
`python -B scripts/schedule.py plan.json` or use `-` for standard input.
The [calculator](../scripts/schedule.py) runs offline on Python 3.10+.

```json
{
  "unit": "hours",
  "deadline": 12,
  "milestone": "accepted",
  "tasks": {
    "build": {"duration": 7},
    "paperwork": {"duration": 4},
    "ship": {"after": ["build", "paperwork"], "slots": [4, 10], "duration": 3},
    "accepted": {"after": ["ship"], "duration": 1}
  },
  "alternatives": {
    "standard rush": {"build": 5},
    "priority rush": {"build": 4}
  }
}
```

| Option | Ready | Pickup | Wait | Accepted | Hours saved | Deadline margin |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 7 | 10 | 3 | 14 | 0 | −2 |
| Standard rush | 5 | 10 | 5 | 14 | 0 | −2 |
| Priority rush | 4 | 4 | 0 | 8 | 6 | +4 |

Standard rush spends both hours saved waiting for pickup. Only priority rush meets the deadline. Build and paperwork both finish exactly at pickup, so verify the carrier accepts a handoff at that instant. Add any required staging time as a task and rerun before committing.

## Can the work actually run in parallel?

If one operator must do both jobs, add `"resource": "operator"` to both build and paperwork. The calculator rejects the overlap. To run paperwork first, also add `"after": ["paperwork"]` to build. Even the priority option now finishes building at hour 8, ships at 10 and reaches acceptance at **14**, two hours late. Standard rush also reaches acceptance at 14, so the priority upgrade buys zero additional hours. The baseline misses every listed pickup, so its arrival and any savings against it stay unknown.

A resource names one exclusive person, fixture or machine for the whole task. Names are case-sensitive. Matching intervals may touch but cannot overlap in any scenario. Resolve conflicts by stating a feasible order. The calculator does not choose a queue. Split operations that only partly occupy the resource. Verify unmodeled staff, multiple resources, capacity and handoffs separately. Compare different routes, calendars and pickup schedules as separate plans.

## Model and output

- Use nonnegative JSON numbers in elapsed hours from one origin, with up to 12 digits on each side of the decimal point. Each task needs a duration. Omit `after` for independent work. All tasks must feed one final milestone. Use a zero-duration task to join branches.
- A task starts when all predecessors finish or at the earliest listed slot at or after readiness. Omit `slots` for continuous availability. Empty or exhausted slots yield `unresolved`. Supply confirmed slots explicitly, including any weekend or holiday effects. Unless marked exclusive, resources are assumed available in parallel. Durations are fixed. It cannot confirm bookings or price the rush.
- Each optional alternative replaces one or more baseline durations independently. Compare `scenarios` by finish. `hours_saved` is baseline finish minus scenario finish. Margin is deadline minus finish, with zero on time. Decimal results are strings. Unknown times and savings are `null`. Check `missing_slots` and `blocked_by` before relying on an unresolved result.
- `tied_with` lists equal milestone finishes. Per-task `latest_predecessors` shows all branches setting readiness, even when slot wait absorbs their changes. Invalid input exits with code 2. A valid report exits with 0, including late and unresolved schedules.
