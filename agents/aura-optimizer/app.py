import argparse
import json

def analyze(data):
    from collections import Counter
    counts=Counter((r["chain"],r["hash"]) for r in data["transactions"])
    return [list(k) for k,v in sorted(counts.items()) if v>1]

def main():
    parser=argparse.ArgumentParser(description="Crypto transaction duplicate detector")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
