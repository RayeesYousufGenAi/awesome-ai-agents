import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Supplier Capacity Review","category":"Operations","input":"Paste supplier capacity, commitments and forecast demand.","task":"Compare available capacity against demand, identify bottlenecks and propose contingency scenarios."}

if __name__ == "__main__":
    launch(SPEC)
