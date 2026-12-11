import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Property Inspection Checklist","category":"Property","task":"Compare inspection observations against supplied property checklist requirements.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
