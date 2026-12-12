import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Inventory Reorder Review","category":"Ecommerce","input":"Paste stock, demand, lead times and reorder rules.","task":"Calculate suggested reorder quantities from supplied data, identify stockout risk and explain assumptions."}

if __name__ == "__main__":
    launch(SPEC)
