import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.developer_ui import launch
SPEC = {"name":"JSON Structure Inspector","mode":"structure","input":"Paste JSON.","task":"Review structure, nesting and field types; suggest schema validation.","category":"Development"}
if __name__ == "__main__":
    launch(SPEC)
