import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Accounts Receivable Dispute","category":"Finance","task":"Review disputed invoice items against supplied customer correspondence and billing evidence.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
