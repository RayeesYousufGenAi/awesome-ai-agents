import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Water Quality Record Review","category":"Environment","task":"Review supplied laboratory results against user-provided criteria and flag expert verification","input":"Paste relevant evidence and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
