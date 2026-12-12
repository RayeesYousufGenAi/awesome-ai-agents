import json
import subprocess
import sys
import unittest
from pathlib import Path

CASES=json.loads("[[\"astral-agent-473\",{\"minutes\":[10,20,30],\"window\":2},[15,25]],[\"astral-analyzer-535\",{\"routes\":[{\"id\":\"a\",\"segments\":[{\"km\":10,\"factor\":2}]},{\"id\":\"b\",\"segments\":[{\"km\":5,\"factor\":1}]}]},[{\"id\":\"b\",\"emissions\":5},{\"id\":\"a\",\"emissions\":20}]],[\"astral-analyzer-877\",{\"clips\":[{\"seconds\":8,\"mbps\":10}]},10],[\"astral-architect-303\",{\"counts\":[10,30]},{\"mean\":20,\"max_ratio\":1.5}],[\"astral-architect-dj-575\",{\"samples\":[-1,1]},{\"peak\":1,\"rms\":1}],[\"astral-bot-dj-338\",{\"frames\":3},[[1,0],[0.5,0.5],[0,1]]],[\"astral-copilot-155\",{\"deals\":[{\"stage\":\"open\",\"value\":100,\"probability\":0.5}]},{\"open\":50}],[\"astral-copilot-610\",{\"required\":[\"search\"],\"agents\":[{\"id\":\"a\",\"capabilities\":[\"search\"],\"available\":true}]},[\"a\"]],[\"astral-engine-223\",{\"walls\":[{\"width\":5,\"height\":3,\"openings\":2}]},13],[\"astral-engine-477\",{\"entries\":[{\"tags\":[\"sleep\",\"sleep\"]},{\"tags\":[\"sleep\",\"work\"]}]},{\"sleep\":2,\"work\":1}],[\"astral-forge-803\",{\"room\":[5,3],\"tile\":[2,2]},6],[\"astral-hub-267\",{\"attempts\":4,\"base\":2,\"cap\":5},[2,4,5,5]],[\"astral-hub-575\",{\"text\":\"Hello world\",\"terms\":[\"hello\",\"goodbye\"]},[\"goodbye\"]],[\"astral-hub-773\",{\"points\":[[0,0],[3,4],[3,8]]},9],[\"astral-node-353\",{\"room_area\":20,\"footprints\":[[2,2],[1,1]]},0.25],[\"astral-optimizer-dj-434\",{\"source_rate\":48000,\"target_rate\":24000,\"samples\":100},50],[\"astral-optimizer-sec-681\",{\"allowed_roles\":[\"reader\"],\"accounts\":[{\"id\":\"a\",\"active\":true,\"roles\":[\"admin\"]},{\"id\":\"b\",\"active\":true,\"roles\":[\"reader\"]}]},[\"a\"]],[\"astral-pilot-889\",{\"stock\":5,\"weights\":{\"S\":1,\"M\":2}},{\"S\":2,\"M\":3}]]")
class LegacyBatch(unittest.TestCase):
    def test_examples(self):
        root=Path(__file__).resolve().parents[1]
        for slug,data,expected in CASES:
            with self.subTest(slug=slug):
                result=subprocess.check_output([sys.executable,str(root/"agents"/slug/"app.py"),json.dumps(data)],timeout=10,text=True)
                self.assertEqual(json.loads(result),expected)
