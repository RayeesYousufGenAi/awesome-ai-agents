import argparse
import json
import re

def aggregate_nps_nexus_link_234(data):
    scores = [int(x) for x in data["scores"]]
    if not scores:
        raise ValueError("scores cannot be empty")
    promoters = sum(1 for s in scores if s >= 9)
    detractors = sum(1 for s in scores if s <= 6)
    nps = round(((promoters - detractors) / len(scores)) * 100, 2)
    return {"domain": "Astrophysics AI", "count": len(scores), "nps": nps}

def main():
    parser = argparse.ArgumentParser(description="Astrophysics AI \u2014 net promoter feedback aggregator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(aggregate_nps_nexus_link_234(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
