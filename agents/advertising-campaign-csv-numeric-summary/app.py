import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Advertising Campaign Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["campaign_id","spend","report_date"],"task":"Analyze advertising-campaign CSV records with identifier campaign_id, numeric field spend, and date field report_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"campaign_id,spend,report_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
