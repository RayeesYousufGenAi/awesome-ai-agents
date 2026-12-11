import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Purchase Order Reconciliation","category":"Operations","input":"Paste purchase orders, receipts and invoices.","task":"Match line identifiers, quantities and prices; flag discrepancies without inventing missing values."}

if __name__ == "__main__":
    launch(SPEC)
