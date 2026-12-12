import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Franchise Compliance Review","category":"Business","task":"Map franchise operating requirements to supplied inspection evidence.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
