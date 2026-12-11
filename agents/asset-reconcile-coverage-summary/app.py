import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Asset Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["asset_id","value"],"task":"Reconcile two asset datasets using asset_id and value. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"asset_id,value\na,10\nb,20\n---\nasset_id,value\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
