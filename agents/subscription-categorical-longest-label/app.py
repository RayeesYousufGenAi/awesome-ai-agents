from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.categorical_ui import launch
SPEC = {"name":"Subscription Categorical Longest Label","task":"Compute longest-label for subscription categorical observations; explain findings without inventing evidence.","mode":"longest-label","example":"pending\ncomplete\npending\nreview"}
if __name__ == "__main__":
    launch(SPEC)
