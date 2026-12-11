import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Api Endpoint Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["endpoint_id","path"],"task":"Reconcile two api-endpoint datasets using endpoint_id and path. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"endpoint_id,path\na,10\nb,20\n---\nendpoint_id,path\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
