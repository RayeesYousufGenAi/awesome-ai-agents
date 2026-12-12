import sys
import math

def analyze(deliveries):
    delays = []
    for row in deliveries:
        promised, actual = row["promised"], row["actual"]
        if not all(math.isfinite(x) for x in (promised,actual)):
            raise ValueError("Invalid timestamps")
        delays.append(max(0,actual-promised))
    n = len(delays)
    return {"count":n,"late":sum(x>0 for x in delays),"on_time_rate":sum(x==0 for x in delays)/n if n else None,"mean_delay":sum(delays)/n if n else None}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
