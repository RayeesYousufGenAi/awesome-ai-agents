import argparse
import json

def analyze(data):
    from collections import Counter
    counts=Counter(q["topic"] for q in data["questions"])
    return {t:counts[t] for t in data["topics"]}

def main():
    parser=argparse.ArgumentParser(description="Education quiz topic coverage")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
