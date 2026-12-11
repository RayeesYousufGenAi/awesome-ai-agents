"""NPC event state machine."""
import argparse
import json

def analyze(data):
    state=data["initial"]
    history=[state]
    for event in data["events"]:
        state=data["transitions"].get(state,{}).get(event,state)
        history.append(state)
    return history

def main():
    parser=argparse.ArgumentParser(description="NPC event state machine")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
