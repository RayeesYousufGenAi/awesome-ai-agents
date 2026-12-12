import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Data Retention Review","category":"Privacy","input":"Paste data inventory and stated retention policy.","task":"Map records to retention requirements, flag gaps and recommend review actions without legal conclusions."}

if __name__ == "__main__":
    launch(SPEC)
