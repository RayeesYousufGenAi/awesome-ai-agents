"""Crypto transaction balance ledger."""
import argparse
import json

def analyze(data):
    from decimal import Decimal
    balances={}
    for row in data["transactions"]:
        asset=row["asset"]
        balances[asset]=balances.get(asset,Decimal(0))+Decimal(str(row["delta"]))
    return {k:str(v) for k,v in balances.items()}

def main():
    parser=argparse.ArgumentParser(description="Crypto transaction balance ledger")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
