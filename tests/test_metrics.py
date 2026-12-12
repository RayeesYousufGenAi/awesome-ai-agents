import unittest

from agent_runtime.metrics import calculate


class MetricsTests(unittest.TestCase):
    def test_examples(self):
        cases=[["average-order-value","1000,20","50.00"],["customer-acquisition-cost","500,10","50.00"],["return-on-ad-spend","2000,500","4.00"],["inventory-days-on-hand","300,10","30.00"],["cost-per-ticket","1000,200","5.00"],["revenue-per-employee","100000,20","5000.00"],["average-handle-time","120,30","4.00"],["cost-per-hire","2000,5","400.00"],["inventory-turnover-ratio","12000,3000","4.00"],["working-capital-calculator","5000,3000","2000.00"],["current-ratio-calculator","5000,2500","2.00"],["quick-ratio-calculator","1000,2000,1500","2.00"],["net-profit-margin-calculator","1000,800","20.00"],["revenue-growth-calculator","1000,1200","20.00"],["budget-utilization-calculator","800,1000","80.00"],["on-time-delivery-rate","90,100","90.00"],["order-fill-rate","90,100","90.00"],["manufacturing-yield-rate","95,100","95.00"],["scrap-rate-calculator","5,100","5.00"],["service-availability-calculator","990,1000","99.00"],["mean-time-to-repair","120,4","30.00"],["mean-time-between-failures","1000,5","200.00"],["email-click-rate","20,1000","2.00"],["subscription-churn-rate","5,100","5.00"]]
        for mode,example,expected in cases:
            with self.subTest(mode=mode):
                self.assertEqual(calculate(mode,example)["value"],expected)
    def test_invalid(self):
        for mode,value in [("average-order-value","1,0"),("order-fill-rate","2,1"),("average-order-value","NaN,1"),("average-order-value","1,1e-999")]:
            with self.subTest(mode=mode),self.assertRaises(ValueError):
                calculate(mode,value)
