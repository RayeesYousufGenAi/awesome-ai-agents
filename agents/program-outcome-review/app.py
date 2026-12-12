import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Program Outcome Review","category":"Nonprofit","task":"Compare stated program objectives with supplied outcome indicators and evidence limitations.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
