import argparse
import json
import re

def match_keywords_echo_architect_410(data):
    text_tokens = set(re.findall(r"[a-z0-9]+", data["text"].lower()))
    targets = [t.lower() for t in data["keywords"]]
    matched = sorted(t for t in targets if t in text_tokens)
    return {"domain": "AgriTech & Farming", "matched": matched, "coverage": round(len(matched) / max(1, len(targets)), 4)}

def main():
    parser = argparse.ArgumentParser(description="AgriTech & Farming \u2014 keyword coverage and tag matcher")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(match_keywords_echo_architect_410(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
