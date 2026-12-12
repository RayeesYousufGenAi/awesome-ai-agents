import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Publication Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["article_id","revision"],"task":"Reconcile two publication datasets using article_id and revision. Report differing values for matched identifiers. Interpret computed evidence only.","example":"article_id,revision\na,10\nb,20\n---\narticle_id,revision\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
