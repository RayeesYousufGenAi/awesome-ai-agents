import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Prototype Feedback Review","category":"Product","task":"Map prototype feedback to interaction steps and prioritize usability hypotheses.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
