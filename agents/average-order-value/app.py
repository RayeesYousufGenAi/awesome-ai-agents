import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Average Order Value","category":"Sales","input":"revenue,orders","example":"1000,20","task":"Divide revenue by order count.","mode":"average-order-value"}
if __name__ == "__main__":
    launch(SPEC)
