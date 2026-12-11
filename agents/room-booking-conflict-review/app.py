import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Room Booking Conflict Review","category":"Facilities","task":"Identify overlapping room reservations and capacity mismatches from supplied schedules.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
