import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Product Description Text Duplicate Lines","category":"Document text analytics","mode":"duplicate-lines","keywords":["feature","material","dimension"],"task":"Analyze supplied product-description text. Identify repeated nonempty normalized lines. Domain context: feature, material, dimension. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample product-description\nfeature: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
