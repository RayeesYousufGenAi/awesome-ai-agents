import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"auto-engine\",{\"posts\":[{\"date\":\"2027-01-01\",\"channel\":\"blog\"},{\"date\":\"2027-01-01\",\"channel\":\"blog\"}]},[[\"2027-01-01\",\"blog\"]]],[\"auto-flow\",{\"courses\":[\"a\",\"b\"],\"staff\":[{\"id\":\"A\",\"completed\":[\"a\"]}]},{\"A\":0.5}],[\"auto-forge\",{\"documents\":[{\"id\":\"a\",\"version\":2},{\"id\":\"a\",\"version\":1}]},{\"a\":2}],[\"auto-guardian\",{\"topics\":[\"math\",\"art\"],\"questions\":[{\"topic\":\"math\"}]},{\"math\":1,\"art\":0}],[\"auto-link-fx\",{\"as_of\":\"2027-02-01\",\"invoices\":[{\"due\":\"2027-01-20\",\"balance\":\"12.50\"}]},{\"current\":\"0\",\"1-30\":\"12.50\",\"31-60\":\"0\",\"61+\":\"0\"}],[\"auto-node-dev\",{\"current\":{\"a\":15,\"b\":10},\"baseline\":{\"a\":10,\"b\":10},\"threshold\":0.2},[\"a\"]],[\"auto-oracle\",{\"items\":[{\"quantity\":2,\"grams\":100}],\"packaging_grams\":30},230],[\"auto-sync\",{\"references\":[\"A\",\"B\"],\"exhibits\":[\"A\"]},[\"B\"]],[\"auto-weaver\",{\"assets\":[{\"id\":\"A\",\"last_service\":\"2027-01-01\",\"interval_days\":30}]},{\"A\":\"2027-01-31\"}],[\"auto-wrangler-fx\",{\"budget\":{\"rent\":100,\"other\":0},\"actual\":{\"rent\":80}},{\"rent\":0.8,\"other\":null}],[\"core-agent\",{\"text\":\"one two three\",\"words_per_minute\":2},2],[\"core-agent-239\",{\"rest_wavelengths\":[400,600],\"redshift\":0.5},[600,900]],[\"core-agent-674\",{\"windows\":[[1,5],[3,8]]},[3,5]],[\"core-analyzer-dj-866\",{\"samples\":[0,1,-1,0.5]},2],[\"core-architect\",{\"matters\":[{\"id\":\"b\",\"deadline\":\"2027-02-01\"},{\"id\":\"a\",\"deadline\":\"2027-01-01\"}]},[\"a\",\"b\"]]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                path=Path(__file__).resolve().parents[1]/"agents"/slug/"app.py"
                result=subprocess.check_output([sys.executable,str(path),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
