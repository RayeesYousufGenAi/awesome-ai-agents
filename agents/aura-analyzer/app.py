import argparse
import json

def analyze(data):
    from datetime import date
    today=date.fromisoformat(data["as_of"])
    return {r["id"]:(today-date.fromisoformat(r["opened"])).days for r in data["vacancies"] if r["status"]=="open"}

def main():
    parser=argparse.ArgumentParser(description="HR vacancy aging")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
