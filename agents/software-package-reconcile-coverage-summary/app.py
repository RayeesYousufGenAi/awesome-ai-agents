import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Software Package Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["package_id","version"],"task":"Reconcile two software-package datasets using package_id and version. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"package_id,version\na,10\nb,20\n---\npackage_id,version\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
