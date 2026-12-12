import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Service Availability Calculator","category":"IT","input":"uptime_minutes,total_minutes","example":"990,1000","task":"Calculate observed availability percentage.","mode":"service-availability-calculator"}
if __name__ == "__main__":
    launch(SPEC)
