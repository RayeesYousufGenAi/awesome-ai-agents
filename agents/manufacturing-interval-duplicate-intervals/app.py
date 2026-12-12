from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.interval_ui import launch
SPEC = {"name":"Manufacturing Interval Duplicate Intervals","task":"Compute duplicate-intervals for manufacturing time intervals in consistent numeric units; explain findings without inventing evidence.","mode":"duplicate-intervals","example":"0,4\n2,6\n8,10"}
if __name__ == "__main__":
    launch(SPEC)
