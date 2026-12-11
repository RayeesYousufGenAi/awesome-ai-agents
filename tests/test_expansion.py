import ast
import unittest
from pathlib import Path
from unittest.mock import patch
from agent_runtime.core import messages, run

class ExpansionTests(unittest.TestCase):
    def test_specs(self):
        specs=[]
        for p in Path("agents").glob("*/app.py"):
            tree=ast.parse(p.read_text(encoding="utf-8"))
            for node in tree.body:
                if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="SPEC" for t in node.targets):
                    spec=ast.literal_eval(node.value)
                    specs.append(spec)
                    self.assertEqual(messages(spec,"example")[1]["content"],"example")
        self.assertGreaterEqual(len(specs),12)
        self.assertEqual(len({s["task"] for s in specs}),len(specs))
    def test_invalid_provider(self):
        with self.assertRaises(ValueError):
            run({"task":"review"},"example","other","model")
    def test_empty_input(self):
        with self.assertRaises(ValueError):
            messages({"task":"review"},"")
    def test_no_key(self):
        with patch.dict("os.environ",{"OPENAI_API_KEY":""}):
            with self.assertRaises(ValueError):
                run({"task":"review"},"example","OpenAI","model")
