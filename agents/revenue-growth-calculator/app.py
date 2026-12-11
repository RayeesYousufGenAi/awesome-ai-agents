import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Revenue Growth Calculator","category":"Finance","input":"previous_revenue,current_revenue","example":"1000,1200","task":"Calculate revenue growth percentage.","mode":"revenue-growth-calculator"}
if __name__ == "__main__":
    launch(SPEC)
