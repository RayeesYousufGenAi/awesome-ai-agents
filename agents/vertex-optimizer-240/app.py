import argparse
import json
import re

def compute_moving_avg_vertex_optimizer_240(data):
    nums = [float(x) for x in data["values"]]
    w = int(data["window"])
    if w < 1 or w > len(nums):
        raise ValueError("invalid window size")
    avgs = [round(sum(nums[i:i + w]) / w, 4) for i in range(len(nums) - w + 1)]
    return {"domain": "Interior Architecture", "window": w, "averages": avgs}

def main():
    parser = argparse.ArgumentParser(description="Interior Architecture \u2014 moving window average calculator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(compute_moving_avg_vertex_optimizer_240(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
