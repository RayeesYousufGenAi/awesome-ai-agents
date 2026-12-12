import sys
import re
from collections import Counter

def analyze(source, translation):
    pattern = r"\{[A-Za-z_][A-Za-z_0-9]*\}|%[sd]|%\([A-Za-z_][A-Za-z_0-9]*\)[sd]"
    a, b = (Counter(re.findall(pattern, s)) for s in (source, translation))
    return {"missing": dict(a-b), "extra": dict(b-a), "valid": a == b}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
