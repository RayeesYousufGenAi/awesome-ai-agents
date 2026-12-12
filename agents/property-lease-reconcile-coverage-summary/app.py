import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Property Lease Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["lease_id","rent"],"task":"Reconcile two property-lease datasets using lease_id and rent. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"lease_id,rent\na,10\nb,20\n---\nlease_id,rent\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
