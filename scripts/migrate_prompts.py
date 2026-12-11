"""Migrate simple legacy prompt imports and predict calls across the collection."""
import ast
from pathlib import Path
import re

for path in sorted(Path("agents").glob("*/app.py")):
    source = path.read_text(encoding="utf-8")
    updated = source.replace("from langchain.prompts import", "from langchain_core.prompts import")
    updated = re.sub(r"\bllm\.predict\((.*)\)", r"llm.invoke(\1).content", updated)
    if updated != source:
        ast.parse(updated)
        path.write_text(updated, encoding="utf-8")
        print(path)
