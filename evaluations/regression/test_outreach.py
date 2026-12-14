"""Fictional, offline workflow checks for the private outreach ledger."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / "skills/investor-outreach/scripts"
sys.path.insert(0, str(SCRIPTS))
import outreach


class Outreach(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "fund list #1.sqlite3"
        self.today = "2026-12-14"
        self.a = dict(firm="one.example", email="Pitch@One.example", source="founder")
        self.b = dict(firm="two.example", email="two@two.example", source="founder")
        self.event("init")

    def event(self, action, *rows):
        return outreach.run(self.db, action, list(rows), self.today)

    def test_no_erasure_or_silent_reinitialization(self):
        self.event("add", self.a)
        with self.assertRaises(FileExistsError):
            self.event("init")
        with self.assertRaises(sqlite3.Error):
            outreach.run(self.db.with_name("typo.db"), "list", [], self.today)
        self.assertEqual(len(self.event("list")), 1)

    def test_idempotent_and_atomic_add(self):
        self.event("add", self.a, dict(self.a, email="pitch@one.example"))
        for conflict in (dict(self.a, email="partner@one.example"), dict(self.a, firm="alias.example")):
            with self.assertRaises(sqlite3.IntegrityError):
                self.event("add", self.b, conflict)
        self.assertEqual(len(self.event("list")), 1)

    def test_prior_opt_out_covers_either_field(self):
        self.event("stop", dict(self.a, reason="opt-out"))
        self.assertEqual(self.event("blocked"), [dict(firm="one.example", email="pitch@one.example", reason="opt-out")])
        for alias in (dict(self.a, email="new@one.example"), dict(self.a, firm="alias.example")):
            with self.assertRaises(ValueError):
                self.event("add", alias)

    def test_source_date(self):
        with self.assertRaises(ValueError):
            self.event("add", dict(self.a, checked="2031-01-01"))
        self.event("add", dict(self.a, checked=self.today))
        self.assertEqual(self.event("list")[0]["checked"], self.today)

    def test_hold_on_ambiguous_result(self):
        self.event("add", self.a)
        self.event("reserve", self.a)
        self.event("add", self.a)
        with self.assertRaises(ValueError):
            self.event("reserve", self.a)
        with self.assertRaises(ValueError):
            self.event("confirm", self.a)
        self.assertEqual(self.event("list")[0]["state"], "pending")
        self.assertEqual(self.event("due"), [])

    def test_exact_single_recipient(self):
        self.event("add", self.a, self.b)
        for items in ([self.a, self.b], [dict(self.a, email=self.b["email"])], []):
            with self.assertRaises(ValueError):
                self.event("reserve", *items)
        with self.assertRaises(ValueError):
            self.event("confirm", dict(self.a, message_id="unreserved"))

    def test_one_follow_up_on_due_date(self):
        self.event("add", self.a)
        self.event("reserve", self.a)
        self.event("confirm", dict(self.a, message_id="first", due="2026-12-21"))
        self.assertEqual(self.event("due"), [])
        with self.assertRaises(ValueError):
            self.event("reserve", self.a)
        self.today = "2026-12-21"
        self.assertEqual(len(self.event("due")), 1)
        self.event("reserve", self.a)
        self.assertEqual(self.event("due"), [])
        with self.assertRaises(ValueError):
            self.event("confirm", dict(self.a, message_id="second", due="2026-12-28"))
        self.event("confirm", dict(self.a, message_id="second"))
        with self.assertRaises(ValueError):
            self.event("reserve", self.a)
        self.assertEqual(self.event("list")[0]["state"], "complete")

    def test_replies_stop_reminders(self):
        self.event("add", self.a)
        self.event("reserve", self.a)
        self.event("confirm", dict(self.a, message_id="first", due="2026-12-21"))
        self.event("stop", dict(self.a, email="partner@one.example", reason="replied"))
        self.today = "2026-12-30"
        self.assertEqual(self.event("due"), [])
        with self.assertRaises(ValueError):
            self.event("reserve", self.a)

    def test_no_follow_up_by_default_and_unique_receipts(self):
        self.event("add", self.a, self.b)
        self.event("reserve", self.a)
        self.event("confirm", dict(self.a, message_id="receipt"))
        self.today = "2027-02-28"
        self.assertEqual(self.event("due"), [])
        with self.assertRaises(ValueError):
            self.event("reserve", self.a)
        self.event("reserve", self.b)
        with self.assertRaises(sqlite3.IntegrityError):
            self.event("confirm", dict(self.b, message_id="receipt"))

    def test_invalid_date_keeps_pending(self):
        self.event("add", self.a)
        self.event("reserve", self.a)
        for day in ("2027-02-30", self.today, "2026-12-3"):
            with self.assertRaises(ValueError):
                self.event("confirm", dict(self.a, message_id="m", due=day))
        self.assertEqual(self.event("list")[0]["state"], "pending")

    def test_cli_rejects_multiple_addresses_and_supports_bom(self):
        command = [sys.executable, "-B", str(SCRIPTS / "outreach.py"), str(self.db), "add"]
        for address, code in (("a@one.example, b@two.example", 2), ("pitch@one.example", 0)):
            data = json.dumps([dict(self.a, email=address)]).encode("utf-8-sig")
            result = subprocess.run(command, input=data, capture_output=True)
            self.assertEqual(result.returncode, code, result.stderr)
        self.assertEqual(len(self.event("list")), 1)
