"""Automation retry delay schedule."""
import argparse
import json

def analyze(data):
    n=data["attempts"]; base=data["base"]; cap=data["cap"]
    if not 0<=n<=100 or min(base,cap)<0: raise ValueError("Invalid policy")
    return [min(cap,base*2**i) for i in range(n)]

def main():
    parser=argparse.ArgumentParser(description="Automation retry delay schedule")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
