import argparse
import json
import re

def validate_fields_vertex_weaver_602(data):
    req = data["required_fields"]
    invalid = []
    for idx, row in enumerate(data["rows"]):
        missing = [f for f in req if row.get(f) in (None, "")]
        if missing:
            invalid.append({"row": idx, "missing": missing})
    return {"domain": "Interior Architecture", "valid_count": len(data["rows"]) - len(invalid), "invalid": invalid}

def main():
    parser = argparse.ArgumentParser(description="Interior Architecture \u2014 schema field completeness validator")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(validate_fields_vertex_weaver_602(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
