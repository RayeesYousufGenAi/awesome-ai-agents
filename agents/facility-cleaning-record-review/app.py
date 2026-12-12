import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Facility Cleaning Record Review","category":"Healthcare Operations","task":"Compare cleaning records with supplied facility procedures and flag missing evidence.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
