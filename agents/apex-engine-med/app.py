import sys
def analyze(rows, required):
    missing = {field:0 for field in required}
    for row in rows:
        for field in missing:
            value = row.get(field)
            if value is None or (isinstance(value,str) and not value.strip()):
                missing[field] += 1
    return {"row_count":len(rows),"missing":missing}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
