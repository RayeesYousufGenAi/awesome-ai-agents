import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Hotel Booking Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["booking_id","rooms"],"task":"Reconcile two hotel-booking datasets using booking_id and rooms. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"booking_id,rooms\na,10\nb,20\n---\nbooking_id,rooms\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
