import unittest

from agent_runtime.reconcile import analyze


class ReconcileTests(unittest.TestCase):
    def test_modes(self):
        data="id,value\na,10\nb,20\nd,\n---\nid,value\na,12\nc,30\nd,"
        def run(mode):
            return analyze({"fields":["id","value"],"mode":mode},data)
        self.assertEqual(run("left-only")["ids"],["b"])
        self.assertEqual(run("right-only")["ids"],["c"])
        self.assertEqual(run("matched-ids")["ids"],["a","d"])
        self.assertEqual(run("changed-values")["changes"][0]["id"],"a")
        self.assertEqual(run("unchanged-values")["ids"],["d"])
        self.assertEqual(run("numeric-delta")["changes"][0]["delta"],"2")
        self.assertEqual(run("missing-values")["left"],["d"])
        self.assertEqual(run("coverage-summary")["matched"],2)
        self.assertEqual(run("value-frequency")["right"]["30"],1)
        self.assertEqual(run("numeric-total-delta")["delta"],"12")
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            analyze({"fields":["id","value"],"mode":"matched-ids"},"id,value\na,1\na,2\n---\nid,value\na,3")
