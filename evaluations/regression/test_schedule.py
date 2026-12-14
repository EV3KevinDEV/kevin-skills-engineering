"""Run with python -B evaluations/regression/test_schedule.py from the library root."""

import json
import subprocess
import sys
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[2] / "skills/engineering-director"
CLI = SKILL / "scripts/schedule.py"
EXAMPLE = (SKILL / "references/schedule.md").read_text(encoding="utf-8").split("```json")[1].split("```")[0]


class ScheduleTests(unittest.TestCase):
    def run_schedule(self, plan, error=None):
        result = subprocess.run(
            [sys.executable, "-B", str(CLI), "-"], capture_output=True, text=True,
            input=plan if isinstance(plan, str) else json.dumps(plan),
        )
        if error:
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(error, result.stderr)
            self.assertEqual(result.stdout, "")
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)["scenarios"]

    def test_documented_cutoff_and_ties(self):
        cases = self.run_schedule(EXAMPLE)
        base, slow, fast = (cases[name] for name in ("baseline", "standard rush", "priority rush"))
        self.assertEqual((base["finish"], base["margin"], base["status"]), ("14", "-2", "late"))
        self.assertEqual(base["tied_with"], ["standard rush"])
        self.assertEqual((slow["finish"], slow["hours_saved"]), ("14", "0"))
        self.assertEqual([r["tasks"]["ship"]["wait"] for r in (base, slow, fast)], ["3", "5", "0"])
        self.assertEqual(fast["tasks"]["ship"]["latest_predecessors"], ["build", "paperwork"])
        self.assertEqual((fast["finish"], fast["hours_saved"], fast["margin"]), ("8", "6", "4"))

    def test_decimal_boundary_unordered_tasks_and_negative_savings(self):
        cases = self.run_schedule({
            "unit": "hours", "deadline": 0.3, "milestone": "gate",
            "tasks": {
                "gate": {"duration": 0, "after": ["b"], "slots": [1, 0.3]},
                "b": {"duration": 0.2, "after": ["a"]}, "a": {"duration": 0.1},
            },
            "alternatives": {"delay": {"a": 0.2, "b": 0.3}},
        })
        self.assertEqual(cases["baseline"]["status"], "met")
        self.assertEqual(cases["baseline"]["margin"], "0.0")
        self.assertEqual(cases["delay"]["hours_saved"], "-0.7")

    def test_missing_slot_propagates_without_inventing_savings(self):
        plan = json.loads(EXAMPLE)
        plan["tasks"]["ship"]["slots"] = [4]
        cases = self.run_schedule(plan)
        base = cases["baseline"]
        self.assertEqual(base["status"], "unresolved")
        self.assertEqual(base["missing_slots"], ["ship"])
        self.assertEqual(base["tasks"]["accepted"]["blocked_by"], ["ship"])
        self.assertIsNone(base["finish"])
        self.assertIsNone(base["margin"])
        self.assertEqual(base["tied_with"], [])
        self.assertEqual(cases["priority rush"]["finish"], "8")
        self.assertIsNone(cases["priority rush"]["hours_saved"])
        plan["tasks"]["ship"]["slots"] = []
        self.assertEqual(self.run_schedule(plan)["priority rush"]["status"], "unresolved")

    def test_invalid_plan_rejected_before_reporting(self):
        for change, error in [
            ({"unit": "days"}, "unit"), ({"deadline": None}, "deadline"),
            ({"tasks": {}}, "tasks"), ({"milestone": "absent"}, "milestone"),
            ({"alternatives": {"x": {"typo": 0}}}, "known tasks"),
            ({"alternatives": {"x": {"build": -1}}}, "duration"),
        ]:
            with self.subTest(change=change):
                self.run_schedule(json.loads(EXAMPLE) | change, error)
        self.run_schedule(EXAMPLE.replace('"unit"', '"unit": "hours", "unit"'), "duplicate")

    def test_invalid_task_rejected_before_reporting(self):
        for task, error in [
            ({}, "duration"), ({"duration": -1}, "duration"), ({"duration": True}, "duration"),
            ({"duration": "3h"}, "duration"), ({"duration": float("nan")}, "duration"),
            ({"duration": 1, "slots": [-1]}, "slot"), ({"duration": 1, "slot": [2]}, "slots"),
            ({"duration": 1, "after": ["absent"]}, "known tasks"),
            ({"duration": 1, "after": ["ship"]}, "cycle"),
        ]:
            with self.subTest(task=task):
                plan = json.loads(EXAMPLE)
                plan["tasks"]["build"] = task
                self.run_schedule(plan, error)


if __name__ == "__main__":
    unittest.main()
