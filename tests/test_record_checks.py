import unittest

from agent_runtime.record_checks import analyze


class RecordChecksTests(unittest.TestCase):
    def run_mode(self,mode):
        return analyze({"fields":["id","amount","day"],"mode":mode},"id,amount,day\na,10,2026-01-01\na,-2,2026-01-02\nb,0,invalid\nc,bad,2026-02-01\n,3,2026-02-02")
    def test_modes(self):
        self.assertEqual(self.run_mode("missing-fields")["missing"]["id"],1)
        self.assertEqual(self.run_mode("duplicate-identifiers")["counts"],{"a":2})
        self.assertEqual(self.run_mode("numeric-summary")["sum"],"11")
        self.assertEqual(self.run_mode("invalid-numbers")["invalid_rows"],[5])
        self.assertEqual(self.run_mode("date-validation")["invalid_rows"],[4])
        self.assertEqual(self.run_mode("monthly-totals")["totals"],{"2026-01":"8","2026-02":"3"})
        self.assertEqual(self.run_mode("negative-values")["rows"],[3])
        self.assertEqual(self.run_mode("zero-values")["rows"],[4])
        self.assertEqual(self.run_mode("identifier-frequency")["counts"]["b"],1)
        self.assertEqual(self.run_mode("date-range")["latest"],"2026-02-02")
    def test_invalid_header(self):
        with self.assertRaises(ValueError):
            analyze({"fields":["id","amount","day"],"mode":"missing-fields"},"id,id\na,b")
