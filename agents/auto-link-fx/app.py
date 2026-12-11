import argparse
import json

def analyze(data):
    from datetime import date
    from decimal import Decimal
    today=date.fromisoformat(data["as_of"])
    out={k:Decimal(0) for k in ("current","1-30","31-60","61+")}
    for x in data["invoices"]:
        d=(today-date.fromisoformat(x["due"])).days
        k="current" if d<=0 else "1-30" if d<=30 else "31-60" if d<=60 else "61+"
        out[k]+=Decimal(str(x["balance"]))
    return {k:str(v) for k,v in out.items()}

def main():
    parser=argparse.ArgumentParser(description="Invoice aging buckets")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
