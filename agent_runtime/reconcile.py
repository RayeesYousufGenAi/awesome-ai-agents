import csv
import io
from collections import Counter
from decimal import Decimal, InvalidOperation, localcontext

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Input exceeds 20,000 characters")
    parts=text.split("\n---\n")
    if len(parts)!=2:
        raise ValueError("Separate two CSV datasets with a line containing ---")
    key,value=spec["fields"]
    def parse(part):
        reader=csv.DictReader(io.StringIO(part),strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or not {key,value}<=set(reader.fieldnames):
            raise ValueError("Missing or duplicate headers")
        result={}
        for row in reader:
            if None in row or any(v is None for v in row.values()) or len(result)>=2000:
                raise ValueError("Invalid row or record limit")
            k=row[key].strip()
            if not k or k in result:
                raise ValueError("Identifiers must be nonempty and unique per dataset")
            result[k]=row[value].strip()
        return result
    left,right=map(parse,parts)
    common=sorted(left.keys() & right.keys())
    only_left=sorted(left.keys()-right.keys())
    only_right=sorted(right.keys()-left.keys())
    mode=spec["mode"]
    if mode=="left-only": return {"ids":only_left}
    if mode=="right-only": return {"ids":only_right}
    if mode=="matched-ids": return {"ids":common}
    if mode=="changed-values": return {"changes":[{"id":k,"left":left[k],"right":right[k]} for k in common if left[k]!=right[k]]}
    if mode=="unchanged-values": return {"ids":[k for k in common if left[k]==right[k]]}
    if mode=="missing-values": return {"left":[k for k,v in left.items() if not v],"right":[k for k,v in right.items() if not v]}
    if mode=="coverage-summary": return {"left":len(left),"right":len(right),"matched":len(common),"left_only":len(only_left),"right_only":len(only_right)}
    if mode=="value-frequency": return {"left":dict(Counter(left.values())),"right":dict(Counter(right.values()))}
    def numeric(v):
        try:
            n=Decimal(v)
            return n if n.is_finite() and abs(n)<=Decimal("1e12") and (not n or abs(n)>=Decimal("0.000001")) else None
        except InvalidOperation:
            return None
    with localcontext() as ctx:
        ctx.prec=50
        if mode=="numeric-delta":
            changes=[]; skipped=[]
            for k in common:
                a,b=numeric(left[k]),numeric(right[k])
                if a is None or b is None: skipped.append(k)
                else: changes.append({"id":k,"delta":str(b-a)})
            return {"changes":changes,"skipped":skipped}
        if mode=="numeric-total-delta":
            a=[numeric(v) for v in left.values()]
            b=[numeric(v) for v in right.values()]
            x=sum(v for v in a if v is not None)
            y=sum(v for v in b if v is not None)
            return {"left_total":str(x),"right_total":str(y),"delta":str(y-x),"left_invalid":a.count(None),"right_invalid":b.count(None)}
    raise ValueError("Unknown reconciliation mode")
