"""Report compatibility risks across every app without importing agent code."""
import ast
import json
from pathlib import Path


def audit(root):
    rows = []
    for path in sorted(root.glob("agents/*/app.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        flags = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and node.attr == "predict":
                flags.add("legacy-predict")
            if isinstance(node, ast.ImportFrom) and (node.module or "").startswith(("langchain.chains", "langchain.memory", "langchain.prompts", "langchain.text_splitter", "langchain.docstore")):
                flags.add("legacy-langchain-import")
            if isinstance(node, ast.Attribute) and node.attr == "cache_resource":
                flags.add("review-shared-cache")
        rows.append({"path": str(path.relative_to(root)), "flags": sorted(flags)})
    return rows

if __name__ == "__main__":
    print(json.dumps(audit(Path(__file__).resolve().parents[1]), indent=2))
