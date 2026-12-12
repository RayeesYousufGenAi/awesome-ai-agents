import argparse
import json
import re

def resolve_duplicates_zephyr_agent_sec_404(data):
    seen = set()
    unique = []
    dups = []
    for rec in data["entries"]:
        key = str(rec["key"]).strip().lower()
        if key in seen:
            dups.append(key)
        else:
            seen.add(key)
            unique.append(rec)
    return {"domain": "Cybersecurity & DefSec", "unique_count": len(unique), "duplicates": sorted(set(dups))}

def main():
    parser = argparse.ArgumentParser(description="Cybersecurity & DefSec \u2014 deduplication and canonical key resolver")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(resolve_duplicates_zephyr_agent_sec_404(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
