import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Budget Utilization Calculator","category":"Finance","input":"actual_spend,budget","example":"800,1000","task":"Calculate budget utilization percentage.","mode":"budget-utilization-calculator"}
if __name__ == "__main__":
    launch(SPEC)
