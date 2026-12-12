import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
print(json.dumps([p.parent.name for p in sorted(root.glob("agents/*/app.py"))]))
