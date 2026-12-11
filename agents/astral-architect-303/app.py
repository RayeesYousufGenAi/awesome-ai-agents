"""Data partition skew report."""
import argparse
import json

def analyze(data):
    v=data["counts"]
    if not v or min(v)<0: raise ValueError("Invalid counts")
    mean=sum(v)/len(v)
    return {"mean":mean,"max_ratio":max(v)/mean if mean else 0}

def main():
    parser=argparse.ArgumentParser(description="Data partition skew report")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
