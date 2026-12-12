import argparse
import json

def analyze(data):
    from decimal import Decimal
    total=sum((Decimal(str(x)) for x in data["flows"]),Decimal(0))
    return format(total,"f")

def main():
    parser=argparse.ArgumentParser(description="Historical cash flow reconciliation")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
