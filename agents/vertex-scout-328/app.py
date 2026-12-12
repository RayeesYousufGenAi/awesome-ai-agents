import argparse
import json
import re

def score_risks_vertex_scout_328(data):
    items = []
    for r in data["risks"]:
        score = round(float(r["likelihood"]) * float(r["impact"]), 2)
        level = "high" if score >= 15 else "medium" if score >= 6 else "low"
        items.append({"id": str(r["id"]), "score": score, "level": level})
    return {"domain": "Game Development & NPCs", "risks": items}

def main():
    parser = argparse.ArgumentParser(description="Game Development & NPCs \u2014 weighted risk matrix scorer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(score_risks_vertex_scout_328(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
