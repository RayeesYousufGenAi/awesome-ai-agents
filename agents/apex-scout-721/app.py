"""Tabular completeness and cardinality profiler."""
import argparse
import json

def analyze(data):
    rows=data["rows"]
    columns=sorted({k for row in rows for k in row})
    return {k:{"missing":sum(row.get(k) is None for row in rows),"distinct":len({json.dumps(row[k],sort_keys=True) for row in rows if row.get(k) is not None})} for k in columns}

def main():
    parser=argparse.ArgumentParser(description="Tabular completeness and cardinality profiler")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
