import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Customer Acquisition Cost","category":"Marketing","input":"acquisition_cost,new_customers","example":"500,10","task":"Calculate acquisition cost per customer.","mode":"customer-acquisition-cost"}
if __name__ == "__main__":
    launch(SPEC)
