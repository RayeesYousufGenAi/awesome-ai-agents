import unittest

from agent_runtime.series import analyze


class SeriesTests(unittest.TestCase):
    def test_modes(self):
        expected={"median":2,"quartiles":[0.5,2,3],"range":5,"mean-absolute-deviation":1.75,"population-variance":3.6875,"zero-count":1,"negative-count":1,"positive-count":2,"distinct-count":4,"consecutive-deltas":[1,2,2]}
        # Use a simple independently calculated sequence.
        expected.update(median=1,quartiles=[-0.25,1,2.5])
        expected["mean-absolute-deviation"]=1.75
        expected["population-variance"]=3.6875
        for mode,value in expected.items():
            with self.subTest(mode=mode):
                self.assertEqual(analyze({"mode":mode},"-1,0,2,4")["result"],value)
    def test_invalid(self):
        for value in ("nan","inf","","1,,2","1e20"):
            with self.assertRaises(ValueError): analyze({"mode":"median"},value)
