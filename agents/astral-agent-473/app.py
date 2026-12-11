"""Activity rolling average."""
import argparse
import json

def analyze(data):
    v=data["minutes"]; k=data["window"]
    if not 1<=k<=len(v): raise ValueError("Invalid window")
    return [sum(v[i:i+k])/k for i in range(len(v)-k+1)]

def main():
    parser=argparse.ArgumentParser(description="Activity rolling average")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
