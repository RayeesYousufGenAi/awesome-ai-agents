import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Data Governance Audit Sample Plan","category":"Data Governance","task":"Review data access request records using these fields: request ID, dataset, purpose, approval, expiry. Reference criteria: access policy and authorized scope. Propose a transparent manual audit sample using supplied record population and risk criteria; state coverage limitations. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste data access request records (request ID, dataset, purpose, approval, expiry) and access policy and authorized scope. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
