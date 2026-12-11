import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Course Enrollment Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["enrollment_id","status"],"task":"Reconcile two course-enrollment datasets using enrollment_id and status. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"enrollment_id,status\na,10\nb,20\n---\nenrollment_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
