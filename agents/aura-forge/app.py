import argparse
import json

def analyze(data):
    from datetime import date,timedelta
    return {r["id"]:(date.fromisoformat(r["expiry"])-timedelta(days=r["notice_days"])).isoformat() for r in data["contracts"]}

def main():
    parser=argparse.ArgumentParser(description="Contract renewal calendar")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
