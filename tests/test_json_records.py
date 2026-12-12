import unittest

from agent_runtime.json_records import analyze


class JsonRecordsTests(unittest.TestCase):
    def test_modes(self):
        data='[{"id":"a","value":null},{"id":"a","value":null},{"id":" ","extra":1},{}]'
        def run(mode):
            return analyze({"fields":["id","value"],"mode":mode},data)
        self.assertEqual(run("required-keys")["rows"][0]["index"],2)
        self.assertEqual(run("null-values")["counts"]["value"],2)
        self.assertEqual(run("duplicate-ids")["duplicates"],{"a":2})
        self.assertEqual(run("field-types")["types"]["value"],{"NoneType":2})
        self.assertEqual(run("unknown-keys")["keys"],["extra"])
        self.assertEqual(run("empty-strings")["rows"][0]["index"],2)
        self.assertEqual(run("identifier-format")["invalid_indices"],[2,3])
        self.assertEqual(run("field-coverage")["present"]["id"],3)
        self.assertEqual(run("exact-duplicates")["duplicate_groups"],[[0,1]])
        self.assertEqual(run("field-cardinality")["distinct"]["id"],2)
    def test_invalid(self):
        for data in ['[{"id":1,"id":2}]','[{"id":NaN}]','{}','[1]']:
            with self.subTest(data=data),self.assertRaises(ValueError):
                analyze({"fields":["id"],"mode":"required-keys"},data)
