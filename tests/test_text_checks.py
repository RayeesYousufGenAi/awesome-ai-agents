import unittest

from agent_runtime.text_checks import analyze


class TextChecksTests(unittest.TestCase):
    def test_modes(self):
        text="# Heading\nTODO: owner\nowner\nowner\n2026-02-30\n2026-01-01\n123\n"+"x"*121
        def run(mode):
            return analyze({"mode":mode,"keywords":["owner"]},text)
        self.assertEqual(run("word-count")["nonempty_lines"],8)
        self.assertEqual(run("keyword-coverage")["counts"]["owner"],3)
        self.assertEqual(run("duplicate-lines")["duplicate_groups"],[[3,4]])
        self.assertEqual(run("long-lines")["lines"][0]["line"],8)
        self.assertEqual(run("heading-inventory")["headings"][0]["title"],"Heading")
        self.assertEqual(run("placeholder-screen")["matches"][0]["marker"],"TODO")
        self.assertEqual(run("date-inventory")["invalid"],["2026-02-30"])
        self.assertIn("123",run("number-inventory")["tokens"])
        self.assertEqual(run("term-frequency")["terms"]["owner"],3)
        self.assertEqual(run("line-length-summary")["max"],121)
