import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Acceptance Criteria Review","category":"Project","task":"Check deliverable acceptance criteria for measurable conditions and ambiguous wording.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
