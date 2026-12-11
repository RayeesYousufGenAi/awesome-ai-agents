import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Farm Equipment Service Review","category":"Agriculture","task":"Compare equipment usage logs with manufacturer-supplied maintenance intervals.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
