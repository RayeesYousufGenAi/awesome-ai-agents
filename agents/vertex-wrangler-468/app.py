import argparse
import json
import re

def evaluate_capacity_vertex_wrangler_468(data):
    items = data.get("records")
    if not isinstance(items, list) or not items:
        raise ValueError("records must be a non-empty list")
    out = []
    for row in items:
        cap = float(row["capacity"])
        used = float(row["used"])
        if cap <= 0:
            raise ValueError("capacity must be positive")
        ratio = round(used / cap, 4)
        out.append({"id": str(row["id"]), "utilization": ratio, "overflow": used > cap})
    return {"domain": "Supply Chain & Logistics", "results": out, "overflow_count": sum(1 for x in out if x["overflow"])}

def main():
    parser = argparse.ArgumentParser(description="Supply Chain & Logistics \u2014 capacity utilization and overflow evaluator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(evaluate_capacity_vertex_wrangler_468(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
