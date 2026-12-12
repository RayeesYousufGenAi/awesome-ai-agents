import argparse
import json
import re

def evaluate_reorder_zephyr_copilot_815(data):
    reorder = []
    for item in data["items"]:
        on_hand = int(item["on_hand"])
        min_level = int(item["reorder_point"])
        if on_hand <= min_level:
            reorder.append({"sku": str(item["sku"]), "deficit": min_level - on_hand})
    return {"domain": "Climate Tech & ESG", "reorder": reorder, "count": len(reorder)}

def main():
    parser = argparse.ArgumentParser(description="Climate Tech & ESG \u2014 inventory reorder point evaluator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(evaluate_reorder_zephyr_copilot_815(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
