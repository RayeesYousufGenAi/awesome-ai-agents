import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Scope Change Impact","category":"Project","task":"Compare proposed scope changes with baseline deliverables and identify affected milestones.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
