import unittest

from agent_runtime.operations import calculate


class OperationsTests(unittest.TestCase):
    def test_funnel(self):
        self.assertEqual(calculate("funnel","100,20,5")["hire_rate"],"5.00")
    def test_variance(self):
        self.assertEqual(calculate("variance","20,25")["variance_days"],"5")
    def test_sprint(self):
        self.assertEqual(calculate("sprint","5,10,8,70")["available_hours"],"280")
    def test_ratio(self):
        self.assertEqual(calculate("ratio","19,20")["rate_percent"],"95.00")
    def test_invalid(self):
        for mode,value in [("ratio","2,1"),("sprint","1,1,25,50"),("funnel","1,2,3"),("variance","0,1")]:
            with self.subTest(mode=mode),self.assertRaises(ValueError):
                calculate(mode,value)
