import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Insurance Coverage Gap","category":"Business","task":"Compare supplied policy limits and exclusions with stated business exposures; flag questions for a licensed professional.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
