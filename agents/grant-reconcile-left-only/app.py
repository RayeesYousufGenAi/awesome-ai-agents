import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Grant Reconcile Left Only","category":"Dataset reconciliation","mode":"left-only","fields":["grant_id","amount"],"task":"Reconcile two grant datasets using grant_id and amount. List identifiers present only in the left dataset. Interpret computed evidence only.","example":"grant_id,amount\na,10\nb,20\n---\ngrant_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
