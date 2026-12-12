import unittest

from agent_runtime.developer import analyze


class DeveloperTests(unittest.TestCase):
    def test_imports(self):
        self.assertEqual(analyze("imports","import os\nfrom pathlib import Path")["imports"],["os","pathlib"])
    def test_functions(self):
        self.assertEqual(analyze("functions","def f(x):\n    return x")["functions"][0]["parameters"],1)
    def test_structure(self):
        self.assertEqual(analyze("structure",'{"a":[1]}')["max_depth"],2)
    def test_diff(self):
        self.assertEqual(analyze("diff",'[{"a":1},{"a":2,"b":3}]')["changed"],["a"])
    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            analyze("structure",'{"a":1,"a":2}')
