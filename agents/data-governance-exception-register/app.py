import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Data Governance Exception Register","category":"Data Governance","task":"Review data access request records using these fields: request ID, dataset, purpose, approval, expiry. Reference criteria: access policy and authorized scope. Extract documented deviations into an exception register with source reference and unresolved questions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste data access request records (request ID, dataset, purpose, approval, expiry) and access policy and authorized scope. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
