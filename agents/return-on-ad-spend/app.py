import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Return On Ad Spend","category":"Marketing","input":"attributed_revenue,ad_spend","example":"2000,500","task":"Calculate attributed revenue per advertising dollar.","mode":"return-on-ad-spend"}
if __name__ == "__main__":
    launch(SPEC)
