import unittest

from agent_runtime.business import calculate


class BusinessTests(unittest.TestCase):
    def test_examples(self):
        for mode,text,key,value in [
            ("break_even","1000,50,30","break_even_units","50"),
            ("margin","1000,600","gross_margin_percent","40.00"),
            ("reorder","20,5,30","reorder_point","130"),
            ("capacity","80,100","utilization_percent","80.00"),
            ("returns","5,100","return_rate_percent","5.00"),
            ("funnel","1000,100,20","order_rate_percent","2.00")]:
            with self.subTest(mode=mode):
                self.assertEqual(calculate(mode,text)[key],value)
    def test_invalid(self):
        for mode,text in [("margin","0,5"),("returns","11,10"),("break_even","10,2,3"),("capacity","NaN,10")]:
            with self.subTest(mode=mode),self.assertRaises(ValueError):
                calculate(mode,text)
