import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Accounts Payable Duplicate Record Screen","category":"Accounts Payable","task":"Review supplier invoice records using these fields: invoice number, purchase order, amount, currency, due date. Reference criteria: approved purchase order and receiving record. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste supplier invoice records (invoice number, purchase order, amount, currency, due date) and approved purchase order and receiving record. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
