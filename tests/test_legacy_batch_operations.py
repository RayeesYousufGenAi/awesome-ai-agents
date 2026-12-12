import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"apex-pilot-884\",{\"readings\":[2,4,6],\"limit\":10},{\"rate\":2,\"steps\":2}],[\"apex-pilot-med\",{\"capacity\":{\"Mon\":10,\"Tue\":4},\"booked\":{\"Mon\":8,\"Tue\":6}},{\"Mon\":{\"free\":2,\"overflow\":0},\"Tue\":{\"free\":0,\"overflow\":2}}],[\"apex-scout-721\",{\"rows\":[{\"x\":1},{\"x\":1},{\"x\":null}]},{\"x\":{\"missing\":1,\"distinct\":1}}],[\"apex-scout-852\",{\"activities\":[{\"type\":\"walk\",\"minutes\":20},{\"type\":\"walk\",\"minutes\":10},{\"type\":\"cycle\",\"minutes\":15}]},{\"by_type\":{\"walk\":30,\"cycle\":15},\"total\":45}],[\"apex-scout-sec-654\",{\"config\":{\"mfa\":true,\"public_admin\":false,\"audit_logging\":false,\"default_password\":false}},[{\"setting\":\"audit_logging\",\"expected\":true,\"actual\":false}]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                result=subprocess.check_output([sys.executable,str(root/"agents"/slug/"app.py"),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
