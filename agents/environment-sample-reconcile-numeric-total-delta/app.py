import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Environment Sample Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["sample_id","result"],"task":"Reconcile two environment-sample datasets using sample_id and result. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"sample_id,result\na,10\nb,20\n---\nsample_id,result\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
