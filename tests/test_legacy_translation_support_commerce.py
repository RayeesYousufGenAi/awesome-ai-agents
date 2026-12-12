import importlib.util
import unittest
from pathlib import Path


def load(slug):
    spec = importlib.util.spec_from_file_location(slug, Path(__file__).resolve().parents[1] / "agents" / slug / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.analyze

class LegacyTests(unittest.TestCase):
    def test_placeholder_count(self):
        self.assertEqual(load("apex-bot-317")("{x} {x}", "{x}")["missing"], {"{x}":1})
    def test_placeholder_reorder(self):
        self.assertTrue(load("apex-bot-317")("{x} %s", "%s {x}")["valid"])
    def test_sla(self):
        self.assertEqual(load("apex-bot-344")([{"id":"A","opened":0,"due":10}],12)["overdue"], ["A"])
    def test_sla_boundary(self):
        self.assertEqual(load("apex-bot-344")([{"id":"A","opened":0,"due":10}],10)["pending"], ["A"])
    def test_margin(self):
        self.assertEqual(load("apex-copilot")("100","40","10","5","5")["contribution"], "40")
    def test_zero_revenue(self):
        self.assertIsNone(load("apex-copilot")(0,1,0,0,0)["margin_percent"])
