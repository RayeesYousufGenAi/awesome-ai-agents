import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"astral-scout-897\",{\"sites\":[{\"site\":\"A\",\"kwh\":100,\"output\":20}]},{\"A\":5}],[\"astral-sync-536\",{\"budget\":100,\"monthly\":[20,30]},{\"actual\":50,\"remaining\":50}],[\"astral-sync-821\",{\"timestamps\":[\"2026-01-01T09:00:00\",\"2026-01-01T09:30:00\"]},{\"9\":2}],[\"astral-tracker-996\",{\"claims\":[{\"id\":1,\"sources\":[]},{\"id\":2,\"sources\":[\"https://example.org\"]}]},[1]],[\"astral-weaver-922\",{\"adjacent\":[[\"A\",\"B\"]],\"required\":[[\"B\",\"A\"],[\"A\",\"C\"]]},[[\"A\",\"C\"]]],[\"astral-wrangler-494\",{\"items\":[{\"item\":\"paint\",\"actual\":120,\"budget\":100}]},[{\"item\":\"paint\",\"variance\":20}]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                path=Path(__file__).resolve().parents[1]/"agents"/slug/"app.py"
                result=subprocess.check_output([sys.executable,str(path),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
