import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"apex-analyzer-330\",{\"jobs\":[{\"id\":\"A\",\"minutes\":8},{\"id\":\"B\",\"minutes\":3}]},[{\"id\":\"B\",\"wait\":0},{\"id\":\"A\",\"wait\":3}]],[\"apex-optimizer\",{\"required\":[2,2,1],\"shifts\":[[0,2],[1,3]]},[1,0,0]],[\"apex-optimizer-299\",{\"activities\":[{\"scope\":\"1\",\"quantity\":10,\"factor\":2},{\"scope\":\"2\",\"quantity\":4,\"factor\":0.5}]},{\"1\":20,\"2\":2}],[\"apex-oracle-515\",{\"dependencies\":{\"extract\":[],\"transform\":[\"extract\"],\"load\":[\"transform\"]}},[\"extract\",\"transform\",\"load\"]],[\"apex-oracle-719\",{\"sessions\":[{\"id\":\"A\",\"day\":1,\"start\":60,\"end\":100},{\"id\":\"B\",\"day\":1,\"start\":90,\"end\":120}]},[[\"A\",\"B\"]]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                result=subprocess.check_output([sys.executable,str(root/"agents"/slug/"app.py"),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
