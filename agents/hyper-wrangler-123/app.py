import argparse
import json
import re

def score_risks_hyper_wrangler_123(data):
    items = []
    for r in data["risks"]:
        score = round(float(r["likelihood"]) * float(r["impact"]), 2)
        level = "high" if score >= 15 else "medium" if score >= 6 else "low"
        items.append({"id": str(r["id"]), "score": score, "level": level})
    return {"domain": "Psychology & Therapy", "risks": items}

def main():
    parser = argparse.ArgumentParser(description="Psychology & Therapy \u2014 weighted risk matrix scorer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(score_risks_hyper_wrangler_123(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
