import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Vendor Risk Review","category":"Business","input":"Paste vendor questionnaire and contract constraints.","task":"Identify evidence gaps, risk severity, mitigating controls and approval conditions."}

if __name__ == "__main__":
    launch(SPEC)
