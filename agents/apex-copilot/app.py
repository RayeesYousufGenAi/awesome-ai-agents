import sys
from decimal import Decimal

def analyze(revenue, cost, shipping, fees, refunds):
    values = [Decimal(str(v)) for v in (revenue,cost,shipping,fees,refunds)]
    if any(not v.is_finite() or v < 0 for v in values):
        raise ValueError("Amounts must be finite and nonnegative")
    revenue,cost,shipping,fees,refunds = values
    net = revenue-refunds
    contribution = net-cost-shipping-fees
    return {"net_revenue": str(net), "contribution": str(contribution),
            "margin_percent": str((100*contribution/net).quantize(Decimal("0.01"))) if net > 0 else None}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
