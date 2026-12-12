import argparse
import json
import re

def compute_moving_avg_neuro_architect_826(data):
    nums = [float(x) for x in data["values"]]
    w = int(data["window"])
    if w < 1 or w > len(nums):
        raise ValueError("invalid window size")
    avgs = [round(sum(nums[i:i + w]) / w, 4) for i in range(len(nums) - w + 1)]
    return {"domain": "Customer Support AI", "window": w, "averages": avgs}

def main():
    parser = argparse.ArgumentParser(description="Customer Support AI \u2014 moving window average calculator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(compute_moving_avg_neuro_architect_826(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
