import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Cloud Operations Reference Reconciliation","category":"Cloud Operations","task":"Review cloud resource change records using these fields: resource ID, environment, change reference, owner. Reference criteria: approved change plan and resource policy. Match identifiers to the supplied reference records and list unmatched or ambiguous links. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste cloud resource change records (resource ID, environment, change reference, owner) and approved change plan and resource policy. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
