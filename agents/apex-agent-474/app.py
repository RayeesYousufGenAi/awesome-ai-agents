"""Offline inventory replenishment calculator. Curated by Rayees Yousuf."""
import argparse
import json
import math

def analyze(on_hand, daily_demand, lead_days, safety_stock, on_order=0, backorders=0):
    values = (on_hand, daily_demand, lead_days, safety_stock, on_order, backorders)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0 for v in values):
        raise ValueError("Inputs must be finite nonnegative numbers")
    position = on_hand + on_order - backorders
    threshold = daily_demand * lead_days + safety_stock
    return {"inventory_position": position, "reorder_point": threshold,
            "reorder_required": position <= threshold,
            "shortfall_to_reorder_point": math.ceil(max(0, threshold - position)),
            "days_of_stock": on_hand / daily_demand if daily_demand else None}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("on_hand", "daily_demand", "lead_days", "safety_stock"):
        parser.add_argument(name, type=float)
    parser.add_argument("--on-order", type=float, default=0)
    parser.add_argument("--backorders", type=float, default=0)
    try:
        print(json.dumps(analyze(**vars(parser.parse_args())), allow_nan=False))
    except ValueError as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
