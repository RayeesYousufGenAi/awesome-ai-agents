import json
from pathlib import Path
import subprocess
import sys
import unittest

CASES = json.loads("[[\"apex-engine-168\",{\"rows\":[{\"id\":\"1\"}],\"schema\":{\"id\":\"integer\"}},{\"errors\":[[0,\"id\",\"type\"]],\"valid\":false}],[\"apex-engine-med\",{\"rows\":[{\"code\":\"\",\"age\":0},{}],\"required\":[\"code\",\"age\"]},{\"row_count\":2,\"missing\":{\"code\":2,\"age\":1}}],[\"apex-forge-882\",{\"area_m2\":100,\"target_mm\":5,\"rainfall_mm\":1,\"efficiency\":0.8},{\"net_liters\":400,\"gross_liters\":500}],[\"apex-forge-903\",{\"deliveries\":[{\"promised\":10,\"actual\":12},{\"promised\":10,\"actual\":9}]},{\"count\":2,\"late\":1,\"on_time_rate\":0.5,\"mean_delay\":1}],[\"apex-forge-967\",{\"tasks\":[{\"id\":\"B\",\"duration\":3,\"deadline\":4},{\"id\":\"A\",\"duration\":2,\"deadline\":2}]},{\"schedule\":[{\"id\":\"A\",\"finish\":2,\"late\":false},{\"id\":\"B\",\"finish\":5,\"late\":true}],\"feasible\":false}]]")
class LegacyBatchFour(unittest.TestCase):
    def test_cli_examples(self):
        for slug, sample, expected in CASES:
            with self.subTest(slug=slug):
                path = Path(__file__).resolve().parents[1] / "agents" / slug / "app.py"
                result = subprocess.run([sys.executable,str(path)],input=json.dumps(sample),text=True,capture_output=True,check=True,timeout=10)
                self.assertEqual(json.loads(result.stdout),expected)
