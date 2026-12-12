import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Newsletter Link Review","category":"Publishing","task":"Compare newsletter link labels with supplied destination descriptions","input":"Paste relevant evidence and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
