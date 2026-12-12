import argparse
import json
import re

def rank_priorities_ultra_sync_879(data):
    weights = data["weights"]
    ranked = []
    for entry in data["candidates"]:
        score = sum(float(entry["metrics"].get(k, 0.0)) * float(w) for k, w in weights.items())
        ranked.append({"id": str(entry["id"]), "score": round(score, 4)})
    ranked.sort(key=lambda x: (-x["score"], x["id"]))
    return {"domain": "Fitness & Nutrition", "ranked": ranked}

def main():
    parser = argparse.ArgumentParser(description="Fitness & Nutrition \u2014 weighted priority ranker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(rank_priorities_ultra_sync_879(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
