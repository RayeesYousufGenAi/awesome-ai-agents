"""Appointment capacity reporting."""
import argparse
import json

def analyze(data):
    result={}
    for day,capacity in data["capacity"].items():
        booked=data["booked"].get(day,0)
        if min(capacity,booked)<0:
            raise ValueError("Negative count")
        result[day]={"free":max(0,capacity-booked),"overflow":max(0,booked-capacity)}
    return result

def main():
    parser=argparse.ArgumentParser(description="Appointment capacity reporting")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
