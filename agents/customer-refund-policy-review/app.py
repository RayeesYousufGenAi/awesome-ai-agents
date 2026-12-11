import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Customer Refund Policy Review","category":"Support","task":"Compare refund requests against supplied policy and identify exceptions requiring human approval.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
