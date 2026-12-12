import argparse
import json
import re

def estimate_tiers_swift_copilot_dj_949(data):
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
    return {"domain": "Music & Audio Synthesis", "units": units, "total_cost": round(cost, 2)}

def main():
    parser = argparse.ArgumentParser(description="Music & Audio Synthesis \u2014 tiered pricing and fee estimator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(estimate_tiers_swift_copilot_dj_949(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
