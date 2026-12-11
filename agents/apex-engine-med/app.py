def analyze(rows, required):
    missing = {field:0 for field in required}
    for row in rows:
        for field in missing:
            value = row.get(field)
            if value is None or (isinstance(value,str) and not value.strip()):
                missing[field] += 1
    return {"row_count":len(rows),"missing":missing}

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
