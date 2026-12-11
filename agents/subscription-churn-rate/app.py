import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Subscription Churn Rate","category":"SaaS","input":"lost_customers,starting_customers","example":"5,100","task":"Calculate customer churn percentage.","mode":"subscription-churn-rate"}
if __name__ == "__main__":
    launch(SPEC)
