import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Disaster Recovery Dependency Map","category":"Cloud","task":"Map supplied service dependencies to recovery order and identify missing recovery prerequisites.","input":"Paste relevant records and criteria. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
