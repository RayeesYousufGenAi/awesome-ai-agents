import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Accounts Payable Reference Reconciliation","category":"Accounts Payable","task":"Review supplier invoice records using these fields: invoice number, purchase order, amount, currency, due date. Reference criteria: approved purchase order and receiving record. Match identifiers to the supplied reference records and list unmatched or ambiguous links. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste supplier invoice records (invoice number, purchase order, amount, currency, due date) and approved purchase order and receiving record. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
