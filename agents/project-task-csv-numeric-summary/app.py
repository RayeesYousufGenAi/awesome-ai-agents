import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Project Task Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["task_id","effort_hours","due_date"],"task":"Analyze project-task CSV records with identifier task_id, numeric field effort_hours, and date field due_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"task_id,effort_hours,due_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
