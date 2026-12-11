import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Knowledge Article Expiry","category":"Documentation","task":"Review article ownership, last review dates and supplied expiry policy.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
