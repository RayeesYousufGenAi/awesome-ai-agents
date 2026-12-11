import re
from collections import Counter

def analyze(source, translation):
    pattern = r"\{[A-Za-z_][A-Za-z_0-9]*\}|%[sd]|%\([A-Za-z_][A-Za-z_0-9]*\)[sd]"
    a, b = (Counter(re.findall(pattern, s)) for s in (source, translation))
    return {"missing": dict(a-b), "extra": dict(b-a), "valid": a == b}

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
