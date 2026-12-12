import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Reorder Point Calculator","mode":"reorder","input":"daily_demand,lead_days,safety_stock","example":"20,5,30","task":"Explain reorder threshold and demand uncertainty.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
