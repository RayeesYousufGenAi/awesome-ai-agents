import argparse
import json
import re

def rank_priorities_vanguard_tracker(data):
    weights = data["weights"]
    ranked = []
    for entry in data["candidates"]:
        score = sum(float(entry["metrics"].get(k, 0.0)) * float(w) for k, w in weights.items())
        ranked.append({"id": str(entry["id"]), "score": round(score, 4)})
    ranked.sort(key=lambda x: (-x["score"], x["id"]))
    return {"domain": "Content Creation", "ranked": ranked}

def main():
    parser = argparse.ArgumentParser(description="Content Creation \u2014 weighted priority ranker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(rank_priorities_vanguard_tracker(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
