import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Media Asset Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["media_id","rights"],"task":"Reconcile two media-asset datasets using media_id and rights. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"media_id,rights\na,10\nb,20\n---\nmedia_id,rights\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
