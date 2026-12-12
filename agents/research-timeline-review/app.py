import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Research Timeline Review","category":"Research","task":"Review study milestones and dependencies against supplied schedule","input":"Paste relevant evidence and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
