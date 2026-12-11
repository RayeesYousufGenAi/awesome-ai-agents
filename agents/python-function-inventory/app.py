import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.developer_ui import launch
SPEC = {"name":"Python Function Inventory","mode":"functions","input":"Paste Python source.","task":"Review function inventory and complexity indicators; suggest maintainability improvements.","category":"Development"}
if __name__ == "__main__":
    launch(SPEC)
