import json
import unittest
from pathlib import Path


class CatalogTests(unittest.TestCase):
    def test_inventory(self):
        root = Path(__file__).resolve().parents[1]
        entries = json.loads((root / "docs/catalog.json").read_text())
        folders = {p.name for p in (root / "agents").iterdir() if p.is_dir()}
        self.assertEqual({e["slug"] for e in entries}, folders)
        self.assertEqual(len(entries), len(folders))
        for entry in entries:
            self.assertEqual(entry["source"], (root / "agents" / entry["slug"] / "app.py").is_file())
