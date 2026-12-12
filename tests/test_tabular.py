import unittest

from agent_runtime.tabular import analyze


class TabularTests(unittest.TestCase):
    def test_nulls(self):
        self.assertEqual(analyze("id,value\na,\nb,2","nulls")["missing"],{"id":0,"value":1})
    def test_duplicates(self):
        self.assertEqual(analyze("id,v\na,1\na,2\nb,3","duplicates")["duplicate_keys"],{"a":2})
    def test_numeric(self):
        self.assertEqual(analyze("x\n2\n4\nnan","numeric")["x"]["mean"],3)
    def test_bad_width(self):
        with self.assertRaises(ValueError):
            analyze("a,b\n1","nulls")
