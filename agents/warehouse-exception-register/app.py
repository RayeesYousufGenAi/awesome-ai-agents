import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Warehouse Exception Register","category":"Warehouse","task":"Review goods receipt records using these fields: receipt reference, SKU, quantity, location, date. Reference criteria: purchase order and delivery documentation. Extract documented deviations into an exception register with source reference and unresolved questions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste goods receipt records (receipt reference, SKU, quantity, location, date) and purchase order and delivery documentation. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
