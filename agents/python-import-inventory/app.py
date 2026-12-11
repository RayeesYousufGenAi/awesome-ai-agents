import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.developer_ui import launch
SPEC = {"name":"Python Import Inventory","mode":"imports","input":"Paste Python source.","task":"Review dependency inventory and identify optional or unnecessary imports without executing source.","category":"Development"}
if __name__ == "__main__":
    launch(SPEC)
