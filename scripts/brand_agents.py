"""Apply consistent collection branding without replacing contributor credits."""
import argparse
from pathlib import Path
import ast
import re

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- awesome-ai-agents-brand -->"
CREDIT = "Awesome AI Agents • Curated by Rayees Yousuf"
PROFILE = "https://github.com/RayeesYousufGenAi"
REPO = PROFILE + "/awesome-ai-agents"
DOC = f"\n\n{MARKER}\n**{CREDIT}** | [GitHub profile]({PROFILE}) | [Original collection]({REPO})\n\nOriginal authors and contributors retain their respective credits.\n"
UI = f'\n# awesome-ai-agents-brand\nst.caption("[{CREDIT}]({PROFILE}) · [Project & contributors]({REPO})")\n'

def changes():
    for folder in sorted((ROOT / "agents").iterdir()):
        if not folder.is_dir():
            continue
        readme = folder / "README.md"
        if readme.exists():
            source = readme.read_text(encoding="utf-8")
            if MARKER not in source:
                yield readme, source.rstrip() + DOC
        app = folder / "app.py"
        if app.exists():
            source = app.read_text(encoding="utf-8")
            if "# awesome-ai-agents-brand" in source:
                continue
            tree = ast.parse(source)
            if not any(isinstance(n, ast.Import) and any(a.name == "streamlit" and a.asname == "st" for a in n.names) for n in tree.body):
                raise ValueError(f"Manual branding needed: {app}")
            # Insert after the page configuration, or after Streamlit import.
            nodes = [n for n in tree.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(n.value.func.value, ast.Name) and n.value.func.value.id == "st" and n.value.func.attr == "set_page_config"]
            if not nodes:
                nodes = [n for n in tree.body if isinstance(n, ast.Import) and any(a.name == "streamlit" and a.asname == "st" for a in n.names)]
            lines = source.splitlines(keepends=True)
            i = nodes[0].end_lineno
            updated = "".join(lines[:i]) + UI + "".join(lines[i:])
            ast.parse(updated)
            yield app, updated

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    pending = list(changes())
    if args.check:
        print(f"{len(pending)} files need branding")
        raise SystemExit(bool(pending))
    for path, content in pending:
        path.write_text(content, encoding="utf-8")
    print(f"Branded {len(pending)} files")
