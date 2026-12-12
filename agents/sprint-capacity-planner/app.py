import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.operations_ui import launch
SPEC = {"name":"Sprint Capacity Planner","mode":"sprint","input":"people,days,hours_per_day,focus_percent","example":"5,10,8,70","task":"Explain available sprint hours and planning uncertainty.","category":"Operations"}
if __name__ == "__main__":
    launch(SPEC)
