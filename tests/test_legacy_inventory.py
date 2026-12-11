import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("inventory_app", Path(__file__).resolve().parents[1] / "agents/apex-agent-474/app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

class InventoryTests(unittest.TestCase):
    def test_shortfall(self):
        self.assertEqual(app.analyze(10, 5, 4, 3)["shortfall_to_reorder_point"], 13)
    def test_pipeline(self):
        self.assertFalse(app.analyze(10, 5, 4, 3, 20, 2)["reorder_required"])
    def test_boundary(self):
        self.assertTrue(app.analyze(23, 5, 4, 3)["reorder_required"])
    def test_zero_demand(self):
        self.assertIsNone(app.analyze(10, 0, 4, 3)["days_of_stock"])
    def test_invalid(self):
        for value in (-1, float("nan"), float("inf"), True):
            with self.assertRaises(ValueError):
                app.analyze(value, 5, 4, 3)

if __name__ == "__main__":
    unittest.main()
