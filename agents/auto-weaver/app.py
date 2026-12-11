import argparse
import json

def analyze(data):
    from datetime import date,timedelta
    return {x["id"]:(date.fromisoformat(x["last_service"])+timedelta(days=x["interval_days"])).isoformat() for x in data["assets"]}

def main():
    parser=argparse.ArgumentParser(description="Property maintenance schedule")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
