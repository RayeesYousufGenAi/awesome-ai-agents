import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("provider", Path(__file__).resolve().parents[1] / "agents/chatbot/provider.py")
provider = importlib.util.module_from_spec(spec)
spec.loader.exec_module(provider)

class ProviderTests(unittest.TestCase):
    def test_local_never_uses_cloud_key(self):
        options = provider.model_options("Local Ollama", "llama3.2", "secret")
        self.assertEqual(options["base_url"], "http://127.0.0.1:11434/v1")
        self.assertEqual(options["api_key"], "ollama")
    def test_cloud_requires_key(self):
        with self.assertRaises(ValueError):
            provider.model_options("OpenAI", "gpt-4o", "")
    def test_cloud_has_no_local_endpoint(self):
        self.assertNotIn("base_url", provider.model_options("OpenAI", "gpt-4o", "test"))
    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            provider.model_options("unknown", "model", "test")
