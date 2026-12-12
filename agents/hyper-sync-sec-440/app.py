import argparse
import json
import re

def evaluate_reorder_hyper_sync_sec_440(data):
    reorder = []
    for item in data["items"]:
        on_hand = int(item["on_hand"])
        min_level = int(item["reorder_point"])
        if on_hand <= min_level:
            reorder.append({"sku": str(item["sku"]), "deficit": min_level - on_hand})
    return {"domain": "Cybersecurity & DefSec", "reorder": reorder, "count": len(reorder)}

def main():
    parser = argparse.ArgumentParser(description="Cybersecurity & DefSec \u2014 inventory reorder point evaluator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(evaluate_reorder_hyper_sync_sec_440(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
