"""Private journal tag frequency."""
import argparse
import json

def analyze(data):
    from collections import Counter
    return dict(Counter(tag for entry in data["entries"] for tag in set(entry["tags"])))

def main():
    parser=argparse.ArgumentParser(description="Private journal tag frequency")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
