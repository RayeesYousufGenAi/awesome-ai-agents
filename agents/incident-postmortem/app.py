import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Incident Postmortem","category":"DevOps","input":"Paste incident timeline and observed impact.","task":"Separate facts from hypotheses; produce timeline, contributing factors, corrective actions and verification criteria."}

if __name__ == "__main__":
    launch(SPEC)
