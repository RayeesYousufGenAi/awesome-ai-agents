from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.categorical_ui import launch
SPEC = {"name":"Manufacturing Categorical Last Occurrence","task":"Compute last-occurrence for manufacturing categorical observations; explain findings without inventing evidence.","mode":"last-occurrence","example":"pending\ncomplete\npending\nreview"}
if __name__ == "__main__":
    launch(SPEC)
