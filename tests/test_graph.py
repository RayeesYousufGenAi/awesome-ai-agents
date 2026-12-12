import json
import unittest

from agent_runtime.graph import analyze


class GraphTests(unittest.TestCase):
    def test_modes(self):
        rows=[{"id":"a","depends":[],"duration":2,"done":True},{"id":"b","depends":["a"],"duration":3},{"id":"c","depends":["b"],"duration":1}]
        expected={"topological-order":{"order":["a","b","c"]},"cycle-detection":{"has_cycle":False,"cycle_or_downstream":[]},"blocked-tasks":{"ids":["c"]},"ready-tasks":{"ids":["b"]},"root-tasks":{"ids":["a"]},"leaf-tasks":{"ids":["c"]},"dependency-depth":{"depth":{"a":1,"b":2,"c":3}},"critical-path":{"duration":6,"path":["a","b","c"]},"total-effort":{"duration":6},"parallel-levels":{"levels":[["a"],["b"],["c"]]}}
        for mode,value in expected.items():
            with self.subTest(mode=mode):
                self.assertEqual(analyze({"mode":mode},json.dumps(rows)),value)
    def test_cycle(self):
        rows=[{"id":"a","depends":["a"],"duration":1}]
        self.assertTrue(analyze({"mode":"cycle-detection"},json.dumps(rows))["has_cycle"])
        with self.assertRaises(ValueError): analyze({"mode":"critical-path"},json.dumps(rows))
    def test_unknown_dependency(self):
        with self.assertRaises(ValueError): analyze({"mode":"root-tasks"},'[{"id":"a","depends":["b"],"duration":1}]')
