import unittest

from agent_runtime.interval import analyze


class IntervalTests(unittest.TestCase):
    def test_modes(self):
        expected={"count":3,"total-duration":10,"mean-duration":10/3,"median-duration":4,"max-duration":4,"min-duration":2,"overlap-pairs":1,"merged-intervals":[[0,6],[8,10]],"covered-duration":8,"gap-intervals":[[6,8]],"gap-duration":2,"peak-concurrency":2,"first-start":0,"last-end":10,"span":10,"utilization":0.8,"zero-duration":0,"duplicate-intervals":0,"contained-intervals":0,"touching-pairs":0}
        for mode,value in expected.items():
            with self.subTest(mode=mode):
                self.assertEqual(analyze({"mode":mode},"0,4\n2,6\n8,10")["result"],value)
    def test_invalid(self):
        for value in ("nan,1","2,1","","1,2,3"):
            with self.assertRaises(ValueError): analyze({"mode":"count"},value)
