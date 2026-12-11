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
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
