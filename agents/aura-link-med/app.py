import argparse
import json

def analyze(data):
    return {r["sku"]:max(0,r["target"]-r["stock"]-r.get("incoming",0)) for r in data["supplies"]}

def main():
    parser=argparse.ArgumentParser(description="Clinic supply reorder report")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
