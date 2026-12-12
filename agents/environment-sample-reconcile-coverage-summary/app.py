import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Environment Sample Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["sample_id","result"],"task":"Reconcile two environment-sample datasets using sample_id and result. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"sample_id,result\na,10\nb,20\n---\nsample_id,result\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
