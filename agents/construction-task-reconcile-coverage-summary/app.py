import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Construction Task Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["task_id","progress"],"task":"Reconcile two construction-task datasets using task_id and progress. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"task_id,progress\na,10\nb,20\n---\ntask_id,progress\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
