import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Hotel Booking Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["booking_id","room_count","arrival_date"],"task":"Analyze hotel-booking CSV records with identifier booking_id, numeric field room_count, and date field arrival_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"booking_id,room_count,arrival_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
