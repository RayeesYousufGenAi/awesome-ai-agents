import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Hotel Booking Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["booking_id","rooms"],"task":"Reconcile two hotel-booking datasets using booking_id and rooms. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"booking_id,rooms\na,10\nb,20\n---\nbooking_id,rooms\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
