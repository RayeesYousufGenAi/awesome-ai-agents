import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Access Review Planner","category":"Security","input":"Paste roles, permissions and business requirements.","task":"Flag excess privileges and orphaned access; propose least privilege review actions without executing changes."}

if __name__ == "__main__":
    launch(SPEC)
