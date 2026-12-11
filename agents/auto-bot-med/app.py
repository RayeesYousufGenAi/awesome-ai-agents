import argparse
import json

def analyze(data):
    from datetime import datetime
    out={}
    for x in data["visits"]:
        minutes=(datetime.fromisoformat(x["served"])-datetime.fromisoformat(x["arrived"])).total_seconds()/60
        if minutes<0: raise ValueError("Invalid timestamps")
        out[x["id"]]=minutes
    return out

def main():
    parser=argparse.ArgumentParser(description="Clinic administrative queue wait report")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
