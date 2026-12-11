import argparse
import json

def analyze(data):
    from collections import Counter
    counts=Counter((x["date"],x["channel"]) for x in data["posts"])
    return [list(k) for k,v in sorted(counts.items()) if v>1]

def main():
    parser=argparse.ArgumentParser(description="Editorial publication calendar conflicts")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
