import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"apex-guardian-551\",{\"rectangles\":[[0,0,3,3],[2,2,2,2],[5,5,1,1]]},[[0,1]]],[\"apex-hub-413\",{\"clips\":[[0,4],[6,9],[8,10]]},{\"duration\":10,\"gaps\":[[4,6]]}],[\"apex-link-dj-175\",{\"bpm\":120,\"onsets\":[0.02,0.48,1.01]},[0.02,-0.02,0.01]],[\"apex-node\",{\"sales\":[10,12,14]},16],[\"apex-node-846\",{\"values\":[10,11,99,10],\"threshold\":5},[2]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                result=subprocess.check_output([sys.executable,str(root/"agents"/slug/"app.py"),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
