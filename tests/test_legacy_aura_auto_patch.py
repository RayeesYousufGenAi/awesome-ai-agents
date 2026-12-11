import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"aura-sync-med\",{\"supplies\":[{\"id\":\"gloves\",\"target\":100,\"stock\":20,\"incoming\":30}]},{\"gloves\":50}],[\"aura-tracker-med\",{\"appointments\":[{\"status\":\"attended\"},{\"status\":\"cancelled\"},{\"status\":\"attended\"}]},{\"attended\":2,\"cancelled\":1}],[\"aura-weaver\",{\"limit\":5,\"articles\":[{\"id\":1,\"headline\":\"Hello world\"}]},[{\"id\":1,\"length\":11}]],[\"auto-agent\",{\"required\":[\"contract\",\"orientation\"],\"employees\":[{\"id\":\"A\",\"completed\":[\"contract\"]}]},{\"A\":[\"orientation\"]}],[\"auto-analyzer\",{\"units\":[{\"building\":\"A\",\"occupied\":true},{\"building\":\"A\",\"occupied\":false}]},{\"A\":0.5}],[\"auto-bot\",{\"expected\":[\"a\",\"b\"],\"observed\":[\"b\",\"c\"]},{\"missing\":[\"a\"],\"unexpected\":[\"c\"]}],[\"auto-bot-dev\",{\"expected\":{\"a\":\"1\",\"b\":\"2\"},\"actual\":{\"a\":\"3\",\"c\":\"4\"}},{\"missing\":[\"b\"],\"added\":[\"c\"],\"changed\":[\"a\"]}],[\"auto-bot-med\",{\"visits\":[{\"id\":\"A\",\"arrived\":\"2027-01-01T09:00\",\"served\":\"2027-01-01T09:15\"}]},{\"A\":15}]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                path=Path(__file__).resolve().parents[1]/"agents"/slug/"app.py"
                result=subprocess.check_output([sys.executable,str(path),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
