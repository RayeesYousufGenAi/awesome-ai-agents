import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Editorial Fact Check Plan","category":"Content","task":"Identify factual claims requiring sources and propose verification steps.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
