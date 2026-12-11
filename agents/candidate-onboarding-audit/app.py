import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Candidate Onboarding Audit","category":"HR","input":"Paste anonymized onboarding statuses and requirements.","task":"Identify missing steps and follow-up actions; do not infer protected characteristics or make hiring decisions."}

if __name__ == "__main__":
    launch(SPEC)
