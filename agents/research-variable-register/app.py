import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Research Variable Register","category":"Research","task":"Extract variable definitions units and measurement methods","input":"Paste relevant evidence and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
