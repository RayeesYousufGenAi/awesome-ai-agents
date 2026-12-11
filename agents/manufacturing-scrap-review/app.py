import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Manufacturing Scrap Review","category":"Manufacturing","task":"Analyze supplied scrap quantities by process stage and identify evidence gaps in cause attribution.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
