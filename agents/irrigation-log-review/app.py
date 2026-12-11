import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Irrigation Log Review","category":"Agriculture","task":"Compare recorded irrigation amounts with supplied schedules and flag deviations for expert review.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
