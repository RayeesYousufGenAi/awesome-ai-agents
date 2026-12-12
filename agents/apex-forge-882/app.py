import sys
import math

def analyze(area_m2, target_mm, rainfall_mm, efficiency):
    if not all(math.isfinite(x) for x in (area_m2,target_mm,rainfall_mm,efficiency)) or min(area_m2,target_mm,rainfall_mm)<0 or not 0<efficiency<=1:
        raise ValueError("Invalid irrigation inputs")
    deficit = max(0,target_mm-rainfall_mm)
    return {"net_liters":area_m2*deficit,"gross_liters":area_m2*deficit/efficiency}

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("Usage: python app.py < input.json")
        sys.exit(0)
    import json
    import sys
    print(json.dumps(analyze(**json.load(sys.stdin)), allow_nan=False))
