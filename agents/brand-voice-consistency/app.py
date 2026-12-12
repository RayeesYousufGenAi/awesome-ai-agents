import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Brand Voice Consistency","category":"Content","task":"Compare supplied copy with brand voice guidelines and identify inconsistent passages.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
