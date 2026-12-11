import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Campaign Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["campaign_id","spend"],"task":"Reconcile two campaign datasets using campaign_id and spend. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"campaign_id,spend\na,10\nb,20\n---\ncampaign_id,spend\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
