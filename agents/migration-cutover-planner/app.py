import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Migration Cutover Planner","category":"DevOps","input":"Paste systems, dependencies and downtime limits.","task":"Create ordered cutover checklist, rollback triggers, validation gates and owners."}

if __name__ == "__main__":
    launch(SPEC)
