import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.developer_ui import launch
SPEC = {"name":"JSON Key Diff","mode":"diff","input":"Paste a JSON array containing exactly two objects.","task":"Review added, removed and changed top-level keys for compatibility risks.","category":"Development"}
if __name__ == "__main__":
    launch(SPEC)
