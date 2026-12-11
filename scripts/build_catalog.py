"""Validate repository structure and generate a static searchable inventory."""
import json
from pathlib import Path
import tokenize

ROOT = Path(__file__).resolve().parents[1]

def build():
    entries = []
    errors = []
    for folder in sorted((ROOT / "agents").iterdir()):
        if not folder.is_dir():
            continue
        for name in ("README.md", "requirements.txt"):
            if not (folder / name).is_file():
                errors.append(f"{folder.name}: missing {name}")
        for source in folder.rglob("*.py"):
            try:
                with tokenize.open(source) as stream:
                    compile(stream.read(), str(source), "exec")
            except (SyntaxError, UnicodeError, OSError) as exc:
                errors.append(str(exc))
        entries.append({"slug": folder.name, "name": folder.name.replace("-", " ").title(),
                        "source": (folder / "app.py").is_file()})
    if not entries:
        errors.append("No agent directories found")
    if errors:
        raise SystemExit("\n".join(errors))
    (ROOT / "docs" / "catalog.json").write_text(json.dumps(entries, indent=2), encoding="utf-8")
    print(f"Validated {len(entries)} directories; {sum(e['source'] for e in entries)} app.py entries")

if __name__ == "__main__":
    build()
