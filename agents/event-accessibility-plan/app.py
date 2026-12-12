import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Event Accessibility Plan","category":"Culture","task":"Review event venue details and accessibility requirements for practical accommodation gaps.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
