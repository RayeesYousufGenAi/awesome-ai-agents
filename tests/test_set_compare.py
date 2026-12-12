import unittest

from agent_runtime.set_compare import analyze


class SetCompareTests(unittest.TestCase):
    def test_modes(self):
        expected={"intersection":["b"],"union":["a","b","c"],"left-only":["a"],"right-only":["c"],"symmetric-difference":["a","c"],"jaccard":1/3,"dice":0.5,"overlap-coefficient":0.5,"left-coverage":0.5,"right-coverage":0.5,"subset":False,"superset":False,"equality":False,"disjoint":False,"left-duplicates":{"a":2},"right-duplicates":{},"left-size":2,"right-size":2,"shared-count":1,"union-count":3}
        for mode,value in expected.items():
            with self.subTest(mode=mode):
                self.assertEqual(analyze({"mode":mode},'{"left":["a","a","b"],"right":["b","c"]}')["result"],value)
    def test_empty(self):
        self.assertIsNone(analyze({"mode":"jaccard"},'{"left":[],"right":[]}')["result"])
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze({"mode":"union"},'{"left":[1],"right":[]}')
