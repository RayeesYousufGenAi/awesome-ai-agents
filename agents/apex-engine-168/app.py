import sys
def analyze(rows, schema):
    types = {"string": str, "integer": int, "boolean": bool, "number": (int,float)}
    if any(t not in types for t in schema.values()):
        raise ValueError("Unsupported schema type")
    errors = []
    for i,row in enumerate(rows):
        for field,kind in schema.items():
            if field not in row:
                errors.append([i,field,"missing"])
            elif not isinstance(row[field],types[kind]) or (kind in ("integer","number") and isinstance(row[field],bool)):
                errors.append([i,field,"type"])
    return {"errors":errors,"valid":not errors}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
