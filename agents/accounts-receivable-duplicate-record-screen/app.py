import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Accounts Receivable Duplicate Record Screen","category":"Accounts Receivable","task":"Review customer invoice records using these fields: invoice number, customer reference, balance, due date. Reference criteria: billing agreement and payment records. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste customer invoice records (invoice number, customer reference, balance, due date) and billing agreement and payment records. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
