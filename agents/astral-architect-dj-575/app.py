"""Audio sample peak analysis."""
import argparse
import json

def analyze(data):
    import math
    v=data["samples"]
    if not v: raise ValueError("Empty samples")
    return {"peak":max(map(abs,v)),"rms":math.sqrt(sum(x*x for x in v)/len(v))}

def main():
    parser=argparse.ArgumentParser(description="Audio sample peak analysis")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
