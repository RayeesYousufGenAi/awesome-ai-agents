import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Test Case Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["test_id","result"],"task":"Reconcile two test-case datasets using test_id and result. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"test_id,result\na,10\nb,20\n---\ntest_id,result\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
