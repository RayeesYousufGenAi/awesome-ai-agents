import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Manufacturing Yield Rate","category":"Manufacturing","input":"good_units,total_units","example":"95,100","task":"Calculate manufacturing yield percentage.","mode":"manufacturing-yield-rate"}
if __name__ == "__main__":
    launch(SPEC)
