import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Clinic Schedule Coverage","category":"Healthcare Operations","task":"Compare aggregate appointment capacity with staffing availability without patient triage.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
