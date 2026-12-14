"""Compare elapsed hours to one milestone, including fixed start or pickup slots."""

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation, localcontext
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if not key.strip() or key in obj:
            raise ValueError(f"empty or duplicate key {key!r}")
        obj[key] = value
    return obj


def hours(value, label):
    if (not isinstance(value, Decimal) or not value.is_finite()
            or not 0 <= value < 10**12 or value.as_tuple().exponent < -12):
        raise ValueError(f"{label} requires nonnegative hours (up to 12 digits per part)")


def validate(plan):
    fields = {"unit", "deadline", "milestone", "tasks", "alternatives"}
    if not isinstance(plan, dict) or plan.keys() - fields:
        raise ValueError("expected a plan with only " + ", ".join(sorted(fields)))
    if plan.get("unit") != "hours":
        raise ValueError('unit must be "hours"')
    hours(plan.get("deadline"), "deadline")
    tasks = plan.get("tasks")
    if not isinstance(tasks, dict) or not tasks:
        raise ValueError("tasks must be a nonempty object")
    if not isinstance(plan.get("milestone"), str) or plan["milestone"] not in tasks:
        raise ValueError("milestone must name a task")

    graph = {}
    for name, task in tasks.items():
        if not isinstance(task, dict) or task.keys() - {"after", "duration", "slots", "resource"}:
            raise ValueError(f"{name} accepts only duration, after, slots and resource")
        if "resource" in task:
            resource = task["resource"]
            if not isinstance(resource, str) or not resource.strip() or resource.strip() != resource:
                raise ValueError(f"{name} resource requires a nonempty name without outer spaces")
        hours(task.get("duration"), f"{name} duration")
        deps = task.get("after", [])
        if (not isinstance(deps, list) or any(not isinstance(d, str) or d not in tasks for d in deps)
                or len(set(deps)) != len(deps)):
            raise ValueError(f"{name} after must list distinct known tasks")
        graph[name] = deps
        if "slots" in task:
            if not isinstance(task["slots"], list):
                raise ValueError(f"{name} slots must be a list")
            for slot in task["slots"]:
                hours(slot, f"{name} slot")

    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as error:
        raise ValueError("dependency cycle: " + " -> ".join(error.args[1])) from error
    terminals = set(tasks) - {dep for deps in graph.values() for dep in deps}
    if terminals != {plan["milestone"]}:
        raise ValueError("all tasks must feed the final milestone")

    alternatives = plan.get("alternatives", {})
    if not isinstance(alternatives, dict) or "baseline" in alternatives:
        raise ValueError("alternatives must be an object without the reserved name baseline")
    for label, changes in alternatives.items():
        if not isinstance(changes, dict) or not changes or changes.keys() - tasks.keys():
            raise ValueError(f"{label} must set durations for one or more known tasks")
        for name, value in changes.items():
            hours(value, f"{label} {name} duration")
    return order


def simulate(plan, order, changes):
    rows = {}
    missing_slots = []
    for name in order:
        task = plan["tasks"][name]
        duration = changes.get(name, task["duration"])
        ends = {d: rows[d]["finish"] for d in task.get("after", [])}
        if None in ends.values():
            rows[name] = {"finish": None, "blocked_by": [d for d, t in ends.items() if t is None]}
            continue
        ready = max(ends.values(), default=Decimal(0))
        start = ready
        if "slots" in task:
            start = min((s for s in task["slots"] if s >= ready), default=None)
            if start is None:
                missing_slots.append(name)
        rows[name] = {
            "duration": duration, "ready": ready,
            "latest_predecessors": [d for d, t in ends.items() if t == ready],
            "start": start, "wait": None if start is None else start - ready,
            "finish": None if start is None else start + duration,
        }
    finish = rows[plan["milestone"]]["finish"]
    margin = None if finish is None else plan["deadline"] - finish
    return {
        "status": "unresolved" if margin is None else ("met" if margin >= 0 else "late"),
        "finish": finish, "margin": margin, "missing_slots": missing_slots, "tasks": rows,
    }


def check_capacity(plan, label, rows):
    """Reject overlaps rather than assume an ordering for an exclusive resource."""
    usage = {}
    for name, row in rows.items():
        resource = plan["tasks"][name].get("resource")
        if resource and row["finish"] is not None and row["duration"] > 0:
            usage.setdefault(resource, []).append((row["start"], row["finish"], name))
    for resource, intervals in usage.items():
        intervals.sort()
        for left, right in zip(intervals, intervals[1:]):
            if right[0] < left[1]:
                raise ValueError(f"{label}: overlap on {resource} between {left[2]} and {right[2]}. "
                                 "Set explicit task order with after, then compare feasible plans.")


def compare(plan):
    order = validate(plan)
    cases = {"baseline": {}, **plan.get("alternatives", {})}
    results = {key: simulate(plan, order, changes) for key, changes in cases.items()}
    baseline = results["baseline"]["finish"]
    for key, result in results.items():
        check_capacity(plan, key, result["tasks"])
        finish = result["finish"]
        result["hours_saved"] = None if None in (baseline, finish) else baseline - finish
        result["tied_with"] = [other for other, r in results.items()
                               if other != key and finish is not None and r["finish"] == finish]
    return {"unit": "hours", "deadline": plan["deadline"], "milestone": plan["milestone"],
            "scenarios": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="UTF-8 JSON plan or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read() if args.plan == Path("-") else args.plan.read_bytes()
        plan = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_object,
                          parse_int=Decimal, parse_float=Decimal, parse_constant=Decimal)
        with localcontext() as context:
            context.prec = 80
            result = compare(plan)
    except (OSError, ValueError, InvalidOperation, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=lambda n: format(n, "f")))


if __name__ == "__main__":
    main()
