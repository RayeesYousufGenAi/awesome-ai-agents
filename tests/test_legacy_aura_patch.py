import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"aura-analyzer\",{\"as_of\":\"2026-12-12\",\"vacancies\":[{\"id\":\"a\",\"opened\":\"2026-12-01\",\"status\":\"open\"}]},{\"a\":11}],[\"aura-forge\",{\"contracts\":[{\"id\":\"a\",\"expiry\":\"2027-01-31\",\"notice_days\":30}]},{\"a\":\"2027-01-01\"}],[\"aura-link-med\",{\"supplies\":[{\"sku\":\"gloves\",\"target\":100,\"stock\":30,\"incoming\":20}]},{\"gloves\":50}],[\"aura-node-fx\",{\"flows\":[\"100.25\",\"-20.10\"]},\"80.15\"],[\"aura-optimizer\",{\"transactions\":[{\"chain\":\"x\",\"hash\":\"a\"},{\"chain\":\"x\",\"hash\":\"a\"},{\"chain\":\"y\",\"hash\":\"a\"}]},[[\"x\",\"a\"]]],[\"aura-scout-dev\",{\"expected\":{\"a\":\"abc\",\"b\":\"def\"},\"actual\":{\"a\":\"abc\"}},[\"b\"]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                path=Path(__file__).resolve().parents[1]/"agents"/slug/"app.py"
                result=subprocess.check_output([sys.executable,str(path),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
