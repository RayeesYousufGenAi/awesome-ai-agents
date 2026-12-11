import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Cloud Operations Exception Register","category":"Cloud Operations","task":"Review cloud resource change records using these fields: resource ID, environment, change reference, owner. Reference criteria: approved change plan and resource policy. Extract documented deviations into an exception register with source reference and unresolved questions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste cloud resource change records (resource ID, environment, change reference, owner) and approved change plan and resource policy. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
