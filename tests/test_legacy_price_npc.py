import importlib.util
import unittest
from pathlib import Path


def load(slug):
    spec = importlib.util.spec_from_file_location(slug, Path(__file__).resolve().parents[1] / "agents" / slug / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class LegacyTests(unittest.TestCase):
    def test_drawdown(self):
        self.assertAlmostEqual(load("apex-analyzer").analyze([100,120,90])["max_drawdown"], .25)
    def test_constant(self):
        self.assertEqual(load("apex-analyzer").analyze([100,100])["period_volatility"], 0)
    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            load("apex-analyzer").analyze([100,0])
    def test_graph(self):
        result = load("apex-architect-623").analyze({"idle":["walk","missing"],"walk":["idle"],"unused":[]}, "idle")
        self.assertEqual(result["unreachable"], ["unused"])
        self.assertEqual(result["dangling"], [("idle","missing")])
    def test_terminal(self):
        self.assertEqual(load("apex-architect-623").analyze({"a":["b"],"b":[]}, "a")["terminal"], ["b"])
    def test_invalid_start(self):
        with self.assertRaises(ValueError):
            load("apex-architect-623").analyze({"a":[]}, "b")
