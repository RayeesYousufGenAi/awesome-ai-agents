import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("retrieval", Path(__file__).resolve().parents[1] / "agents/rag-assistant/retrieval.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
class RetrievalTests(unittest.TestCase):
    def test_match(self):
        self.assertEqual(module.retrieve([(1,"cats"),(2,"dogs")],"dogs"),[(2,"dogs")])
    def test_no_match(self):
        self.assertEqual(module.retrieve([(1,"cats")],"dogs"),[])
