import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Measurement Definition Review","category":"Research","task":"Review metric definitions for inconsistent denominators, units and measurement windows.","input":"Paste relevant records, constraints and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
