import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Manufacturing Reference Reconciliation","category":"Manufacturing","task":"Review production batch records using these fields: batch ID, input quantity, output quantity, inspection status. Reference criteria: production specification and quality plan. Match identifiers to the supplied reference records and list unmatched or ambiguous links. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste production batch records (batch ID, input quantity, output quantity, inspection status) and production specification and quality plan. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
