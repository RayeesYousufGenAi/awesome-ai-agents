import argparse
import json
import re

def score_checklist_zen_hub_812(data):
    required = set(data["required"])
    provided = set(data["provided"])
    missing = sorted(required - provided)
    score = round((len(required) - len(missing)) / max(1, len(required)), 4)
    return {"domain": "Interior Architecture", "score": score, "missing": missing, "ready": not missing}

def main():
    parser = argparse.ArgumentParser(description="Interior Architecture \u2014 readiness checklist completeness scorer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(score_checklist_zen_hub_812(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
