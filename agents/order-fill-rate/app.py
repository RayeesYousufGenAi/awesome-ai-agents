import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Order Fill Rate","category":"Logistics","input":"filled_units,requested_units","example":"90,100","task":"Calculate unit fill percentage.","mode":"order-fill-rate"}
if __name__ == "__main__":
    launch(SPEC)
