import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Inventory Turnover Ratio","category":"Inventory","input":"cost_of_goods,average_inventory","example":"12000,3000","task":"Calculate inventory turnover.","mode":"inventory-turnover-ratio"}
if __name__ == "__main__":
    launch(SPEC)
