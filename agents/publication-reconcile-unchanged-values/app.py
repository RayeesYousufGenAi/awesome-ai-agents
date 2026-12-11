import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Publication Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["article_id","revision"],"task":"Reconcile two publication datasets using article_id and revision. List matched identifiers with equal values. Interpret computed evidence only.","example":"article_id,revision\na,10\nb,20\n---\narticle_id,revision\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
