import argparse
import json
import re

def scan_outliers_core_oracle_sec_189(data):
    vals = [float(x["value"]) for x in data["series"]]
    if not vals:
        raise ValueError("series cannot be empty")
    mean = sum(vals) / len(vals)
    tol = float(data.get("tolerance", 0.25))
    flagged = [str(x["id"]) for x in data["series"] if abs(float(x["value"]) - mean) > abs(mean) * tol]
    return {"domain": "Cybersecurity & DefSec", "mean": round(mean, 4), "flagged": flagged}

def main():
    parser = argparse.ArgumentParser(description="Cybersecurity & DefSec \u2014 threshold anomaly and outlier scanner")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(scan_outliers_core_oracle_sec_189(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
