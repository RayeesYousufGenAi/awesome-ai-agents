import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Backup Restore Drill","category":"DevOps","input":"Paste backup inventory and recovery objectives.","task":"Design a restore drill with integrity checks, recovery time measurements and rollback criteria."}

if __name__ == "__main__":
    launch(SPEC)
