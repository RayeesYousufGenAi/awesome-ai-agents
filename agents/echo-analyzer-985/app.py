import argparse
import json
import re

def estimate_tiers_echo_analyzer_985(data):
    units = int(data["units"])
    if units < 0:
        raise ValueError("units must be non-negative")
    remaining = units
    cost = 0.0
    for tier in sorted(data["tiers"], key=lambda t: t["up_to"] if t["up_to"] is not None else float("inf")):
        cap = tier["up_to"]
        take = remaining if cap is None else min(remaining, max(0, int(cap) - (units - remaining)))
        cost += take * float(tier["unit_price"])
        remaining -= take
        if remaining <= 0:
            break
    return {"domain": "Personal Assistants", "units": units, "total_cost": round(cost, 2)}

def main():
    parser = argparse.ArgumentParser(description="Personal Assistants \u2014 tiered pricing and fee estimator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(estimate_tiers_echo_analyzer_985(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
