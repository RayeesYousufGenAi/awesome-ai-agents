import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Inventory Days On Hand","category":"Inventory","input":"inventory_units,daily_usage","example":"300,10","task":"Estimate inventory coverage in days.","mode":"inventory-days-on-hand"}
if __name__ == "__main__":
    launch(SPEC)
