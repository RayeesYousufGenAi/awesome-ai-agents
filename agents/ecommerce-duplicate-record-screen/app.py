import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Ecommerce Duplicate Record Screen","category":"Ecommerce","task":"Review product return record records using these fields: order ID, item, reason, condition, refund status. Reference criteria: return policy and order evidence. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste product return record records (order ID, item, reason, condition, refund status) and return policy and order evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
