"""Donation receipt reconciliation."""
import argparse
import json

def analyze(data):
    from collections import Counter
    expected=Counter((r["id"],r["cents"]) for r in data["donations"])
    actual=Counter((r["id"],r["cents"]) for r in data["receipts"])
    return {"unreceipted":[list(x) for x in sorted((expected-actual).elements())],"unmatched":[list(x) for x in sorted((actual-expected).elements())]}

def main():
    parser=argparse.ArgumentParser(description="Donation receipt reconciliation")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
