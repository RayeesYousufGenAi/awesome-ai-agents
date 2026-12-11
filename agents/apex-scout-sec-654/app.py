"""Offline security configuration checklist."""
import argparse
import json

def analyze(data):
    config=data["config"]
    checks={"mfa":True,"public_admin":False,"audit_logging":True,"default_password":False}
    return [{"setting":k,"expected":v,"actual":config.get(k)} for k,v in checks.items() if config.get(k) is not v]

def main():
    parser=argparse.ArgumentParser(description="Offline security configuration checklist")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
