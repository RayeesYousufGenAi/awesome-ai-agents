"""Ticket status reconciliation."""
import argparse
import json

def analyze(data):
    left=data["source"]
    right=data["target"]
    return {"missing":sorted(left.keys()-right.keys()),"extra":sorted(right.keys()-left.keys()),"changed":sorted(k for k in left.keys() & right.keys() if left[k]!=right[k])}

def main():
    parser=argparse.ArgumentParser(description="Ticket status reconciliation")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
