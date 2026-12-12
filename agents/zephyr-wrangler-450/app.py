import argparse
import json
import re

def match_keywords_zephyr_wrangler_450(data):
    text_tokens = set(re.findall(r"[a-z0-9]+", data["text"].lower()))
    targets = [t.lower() for t in data["keywords"]]
    matched = sorted(t for t in targets if t in text_tokens)
    return {"domain": "Salesforce & CRM", "matched": matched, "coverage": round(len(matched) / max(1, len(targets)), 4)}

def main():
    parser = argparse.ArgumentParser(description="Salesforce & CRM \u2014 keyword coverage and tag matcher")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(match_keywords_zephyr_wrangler_450(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
