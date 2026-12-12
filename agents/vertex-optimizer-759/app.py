import argparse
import json
import re

def balance_quotas_vertex_optimizer_759(data):
    total = float(data["total_pool"])
    weights = data["shares"]
    wsum = sum(float(v) for v in weights.values())
    if wsum <= 0:
        raise ValueError("shares must sum to positive value")
    alloc = {k: round(total * float(v) / wsum, 4) for k, v in sorted(weights.items())}
    return {"domain": "Non-Profit & ONG AI", "allocations": alloc}

def main():
    parser = argparse.ArgumentParser(description="Non-Profit & ONG AI \u2014 quota allocation balancer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(balance_quotas_vertex_optimizer_759(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
