import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Production Batch Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["batch_id","output"],"task":"Reconcile two production-batch datasets using batch_id and output. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"batch_id,output\na,10\nb,20\n---\nbatch_id,output\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
