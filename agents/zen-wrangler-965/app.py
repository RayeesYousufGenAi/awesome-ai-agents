import argparse
import json
import re

def track_budget_variance_zen_wrangler_965(data):
    lines = data["lines"]
    report = []
    total_planned = 0.0
    total_actual = 0.0
    for line in lines:
        p = float(line["planned"])
        a = float(line["actual"])
        total_planned += p
        total_actual += a
        report.append({"category": str(line["category"]), "variance": round(a - p, 2)})
    return {"domain": "Academic Research & ArXiv", "items": report, "net_variance": round(total_actual - total_planned, 2)}

def main():
    parser = argparse.ArgumentParser(description="Academic Research & ArXiv \u2014 budget variance and burn tracker")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(track_budget_variance_zen_wrangler_965(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
