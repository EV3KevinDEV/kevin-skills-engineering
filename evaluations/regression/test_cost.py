"""Run with python -B evaluations/regression/test_cost.py from the library root."""

import json
import subprocess
import sys
import unittest
from pathlib import Path


CLI = Path(__file__).resolve().parents[2] / "skills/engineering-economics/scripts/cost.py"
HEADER = "item,currency,per_unit,spares,pack,moq,pack_price\n"
MODULE = "module,USD,1,0,1,250,8\n"


class CostTests(unittest.TestCase):
    def run_cost(self, rows=MODULE, *, qty="200", landed="90", extra=(), error=None):
        result = subprocess.run(
            [sys.executable, "-B", str(CLI), "-", "--currency", "USD", "--qty", qty,
             "--landed", landed, *extra],
            input=HEADER + rows, text=True, capture_output=True, check=False,
        )
        if error is not None:
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn(error, result.stderr)
            self.assertEqual(result.stdout, "")
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_make_below_buy_but_both_over_cap(self):
        r = self.run_cost(extra=("--setup", "900", "--per-start", "5", "--yield-rate", "0.90",
                                 "--cap", "1900"))
        self.assertEqual(r["buy"]["total"], "2090")
        self.assertEqual(r["buy"]["lines"][0]["surplus"], 50)
        self.assertEqual(r["make"]["starts"], 223)
        self.assertEqual(r["make"]["total"], "2015")
        self.assertEqual(r["make"]["headroom"], "-115")
        self.assertEqual(r["buy_minus_make"], "75")
        self.assertEqual([r[k]["cap_status"] for k in ("buy", "make")], ["over", "over"])

    def test_spares_once_and_moq_in_pieces_before_pack_rounding(self):
        r = self.run_cost("insert,USD,2,4,25,50,20\nclip,USD,1,0,10,41,2\n",
                          qty="40", landed="12")
        insert, clip = r["buy"]["lines"]
        self.assertEqual((insert["needed"], insert["ordered"], insert["surplus"]), (84, 100, 16))
        self.assertEqual((clip["packs"], clip["ordered"]), (5, 50))
        self.assertEqual(r["buy"]["total"], "102")
        self.assertEqual(r["buy"]["cap_status"], "no_cap")
        self.assertIsNone(r["make"])

    def test_exact_decimal_cap_and_integer_start_boundary(self):
        r = self.run_cost("case,USD,1,0,1,1,0.10\n", qty="3", landed="0",
                          extra=("--cap", "0.30", "--setup", "0", "--per-start", "0.07",
                                 "--yield-rate", "0.60"))
        self.assertEqual(r["buy"]["cap_status"], "within")
        self.assertEqual(r["buy"]["headroom"], "0.00")
        self.assertEqual(r["make"]["starts"], 5)
        self.assertEqual(r["make"]["per_good"], "0.116667")
        self.assertEqual(r["buy_minus_make"], "-0.05")

    def test_missing_is_distinct_from_free(self):
        rows = "a,USD,1,0,1,0,\nb,USD,1,0,1,0,?\nc,USD,1,0,1,0,0\n"
        r = self.run_cost(rows, landed="?", extra=("--cap", "0", "--setup", "?",
                                                  "--per-start", "1", "--yield-rate", "1"))
        self.assertEqual(r["buy"]["missing"], ["landed_charges", "pack_price/a", "pack_price/b"])
        self.assertEqual(r["buy"]["cap_status"], "unknown")
        self.assertIsNone(r["buy"]["total"])
        self.assertIsNone(r["buy"]["per_good"])
        self.assertEqual(r["make"]["known_subtotal"], "200")
        self.assertEqual(r["make"]["cap_status"], "over")
        self.assertIsNone(r["make"]["headroom"])
        self.assertIsNone(r["buy_minus_make"])

    def test_spare_scope_can_reverse_ranking(self):
        flags = ("--setup", "0", "--per-start", "1.05", "--yield-rate", "1", "--cap", "107")
        r = self.run_cost("unit,USD,1,10,1,0,1", qty="100", landed="0", extra=flags)
        self.assertIn("scope_warning", r)
        self.assertEqual(r["buy"]["lines"][0]["buy_only_spares"], 10)
        r = self.run_cost("unit,USD,1,0,1,0,1", qty="110", landed="0", extra=flags)
        self.assertEqual(r["buy_minus_make"], "-5.50")
        self.assertEqual([r[k]["cap_status"] for k in ("buy", "make")], ["over", "over"])

    def test_bad_boms_fail_before_reporting(self):
        for rows, error in [
            ("", "at least one item"), (MODULE * 2, "unique"),
            ("a,EUR,1,0,1,1,1", "currency"), ("a,USD,1,0,1,1", "fields"),
            ("a,USD,1,0,0,1,1", "pack"), ("a,USD,1,0,1,1,NaN", "pack_price"),
        ]:
            with self.subTest(rows=rows):
                self.run_cost(rows, error=error)

    def test_bad_assumptions_fail_before_reporting(self):
        self.run_cost(qty="0", error="positive")
        self.run_cost(landed="-1", error="nonnegative")
        self.run_cost(extra=("--setup", "1"), error="together")
        for rate in ("0", "1.01", "90", "Infinity"):
            with self.subTest(rate=rate):
                self.run_cost(extra=("--setup", "1", "--per-start", "1", "--yield-rate", rate),
                              error="error: --yield-rate")


if __name__ == "__main__":
    unittest.main()
