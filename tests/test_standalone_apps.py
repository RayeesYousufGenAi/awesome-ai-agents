"""Offline behavioral unit tests for standalone apps and catalog search CLI."""
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(rel_path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class StandaloneAppsTests(unittest.TestCase):
    def test_chatbot_provider_options(self):
        provider = load_module("agents/chatbot/provider.py", "chatbot_provider")
        local = provider.model_options("Local Ollama", "smollm2:135m", "")
        self.assertEqual(local["base_url"], "http://127.0.0.1:11434/v1")
        self.assertEqual(local["api_key"], "ollama")
        cloud = provider.model_options("OpenAI", "gpt-4o", "sk-test-only")
        self.assertEqual(cloud["model"], "gpt-4o")
        with self.assertRaises(ValueError):
            provider.model_options("OpenAI", "gpt-4o", "")
        with self.assertRaises(ValueError):
            provider.model_options("Unknown", "m", "k")

    def test_rag_lexical_retriever(self):
        retrieval = load_module("agents/rag-assistant/retrieval.py", "rag_retrieval")
        pages = [
            (1, "Python workflow automation and local Ollama inference."),
            (2, "Unrelated gardening notes."),
        ]
        hits = retrieval.retrieve(pages, "Ollama workflow", limit=2)
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0][0], 1)

    def test_search_catalog_cli(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "search_catalog.py"), "chatbot", "--limit", "5", "--json"],
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )
        items = json.loads(res.stdout)
        self.assertTrue(len(items) >= 1)
        self.assertTrue(any(x["slug"] == "chatbot" for x in items))
