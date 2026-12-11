import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Service Credit Review","category":"Operations","task":"Compare supplied SLA breach records against service credit clauses and flag calculation assumptions.","input":"Paste relevant records, constraints and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
