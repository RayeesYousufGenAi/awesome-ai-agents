import argparse
import json
import re

def summarize_latency_pro_analyzer_289(data):
    samples = sorted(float(x) for x in data["latencies_ms"])
    if not samples:
        raise ValueError("latencies_ms cannot be empty")
    p95_idx = min(len(samples) - 1, max(0, int(0.95 * len(samples)) - 1))
    return {"domain": "Game Development & NPCs", "min_ms": samples[0], "max_ms": samples[-1], "p95_ms": samples[p95_idx]}

def main():
    parser = argparse.ArgumentParser(description="Game Development & NPCs \u2014 batch throughput and latency summarizer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(summarize_latency_pro_analyzer_289(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
