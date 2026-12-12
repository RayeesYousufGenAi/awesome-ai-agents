import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Production Changeover Review","category":"Manufacturing","task":"Review changeover steps and recorded durations for bottlenecks and safe improvement opportunities.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
