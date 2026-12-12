import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"API Pagination Audit","category":"Development","input":"Paste API documentation and sample responses.","task":"Review cursor and offset behavior, termination, retries and duplicate handling; propose tests."}

if __name__ == "__main__":
    launch(SPEC)
