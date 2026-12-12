import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Facility Inspection Csv Invalid Numbers","category":"Record analytics","mode":"invalid-numbers","fields":["inspection_id","finding_count","inspection_date"],"task":"Analyze facility-inspection CSV records with identifier inspection_id, numeric field finding_count, and date field inspection_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.","example":"inspection_id,finding_count,inspection_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
