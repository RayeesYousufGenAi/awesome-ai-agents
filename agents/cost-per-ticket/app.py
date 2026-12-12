import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Cost Per Ticket","category":"Support","input":"support_cost,tickets","example":"1000,200","task":"Calculate support cost per ticket.","mode":"cost-per-ticket"}
if __name__ == "__main__":
    launch(SPEC)
