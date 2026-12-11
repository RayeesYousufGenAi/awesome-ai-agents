import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Medical Supply Stock Review","category":"Healthcare Operations","task":"Review nonclinical supply inventory against supplied reorder thresholds and expiry dates.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
