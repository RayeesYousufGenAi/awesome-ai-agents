import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"apex-sync-452\",{\"source\":{\"a\":\"open\",\"b\":\"closed\"},\"target\":{\"a\":\"closed\",\"c\":\"open\"}},{\"missing\":[\"b\"],\"extra\":[\"c\"],\"changed\":[\"a\"]}],[\"apex-sync-812\",{\"profits\":[5,-2,0,3]},{\"net\":6,\"wins\":2,\"losses\":1,\"break_even\":1}],[\"apex-sync-894\",{\"donations\":[{\"id\":\"a\",\"cents\":100},{\"id\":\"b\",\"cents\":200}],\"receipts\":[{\"id\":\"a\",\"cents\":100}]},{\"unreceipted\":[[\"b\",200]],\"unmatched\":[]}],[\"apex-tracker\",{\"transactions\":[{\"asset\":\"BTC\",\"delta\":\"0.3\"},{\"asset\":\"BTC\",\"delta\":\"-0.1\"}]},{\"BTC\":\"0.2\"}],[\"apex-weaver-715\",{\"grid\":[[0,1],[0,0]],\"start\":[0,0],\"goal\":[1,1]},[[0,0],[0,1],[1,1]]],[\"apex-wrangler\",{\"answers\":[[1,0],[1,1]]},[1,0.5]],[\"astral-agent-204\",{\"initial\":\"idle\",\"events\":[\"see\",\"lose\"],\"transitions\":{\"idle\":{\"see\":\"alert\"},\"alert\":{\"lose\":\"idle\"}}},[\"idle\",\"alert\",\"idle\"]],[\"astral-agent-375\",{\"contacts\":[{\"id\":1,\"email\":\" A@x.test \"},{\"id\":2,\"email\":\"a@x.test\"}]},{\"a@x.test\":[1,2]}]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                result=subprocess.check_output([sys.executable,str(root/"agents"/slug/"app.py"),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
