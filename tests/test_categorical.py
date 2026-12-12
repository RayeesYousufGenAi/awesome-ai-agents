import unittest

from agent_runtime.categorical import analyze


class CategoricalTests(unittest.TestCase):
    def test_modes(self):
        expected={"row-count":4,"blank-count":1,"unique-count":2,"frequency-table":{"A":2,"b":1},"most-common":["A"],"least-common":["b"],"singleton-values":["b"],"duplicate-count":1,"duplicate-values":["A"],"concentration":5/9,"top-three-share":1,"case-collisions":[],"whitespace-issues":[2],"longest-label":["A","b"],"shortest-label":["A","b"],"transitions":2,"run-lengths":[{"label":"A","length":2},{"label":"b","length":1},{"label":"","length":1}],"first-occurrence":{"A":1,"b":3},"last-occurrence":{"A":2,"b":3}}
        for mode,value in expected.items():
            with self.subTest(mode=mode):
                result=analyze({"mode":mode},"A\n A\nb\n")["result"]
                if isinstance(value,float): self.assertAlmostEqual(result,value)
                else: self.assertEqual(result,value)
        self.assertAlmostEqual(analyze({"mode":"entropy"},"A\nb")["result"],1)
    def test_empty(self):
        for mode in ("most-common","least-common","longest-label","shortest-label"):
            self.assertEqual(analyze({"mode":mode},"")["result"],[])
    def test_case(self):
        self.assertEqual(analyze({"mode":"case-collisions"},"A\na")["result"],[["A","a"]])
    def test_limit(self):
        with self.assertRaises(ValueError): analyze({"mode":"row-count"},"x\n"*2001)
