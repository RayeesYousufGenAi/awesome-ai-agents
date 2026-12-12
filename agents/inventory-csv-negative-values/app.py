import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Inventory Csv Negative Values","category":"Record analytics","mode":"negative-values","fields":["sku","stock","count_date"],"task":"Analyze inventory CSV records with identifier sku, numeric field stock, and date field count_date. Identify rows containing negative numeric values. Interpret only calculated evidence.","example":"sku,stock,count_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
