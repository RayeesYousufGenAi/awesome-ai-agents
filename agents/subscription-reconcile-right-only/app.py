import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Subscription Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["subscription_id","fee"],"task":"Reconcile two subscription datasets using subscription_id and fee. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"subscription_id,fee\na,10\nb,20\n---\nsubscription_id,fee\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
