import csv
import io
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation, localcontext

def analyze(spec, text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Input exceeds 20,000 characters")
    reader=csv.DictReader(io.StringIO(text),strict=True)
    required=spec["fields"]
    if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or not set(required)<=set(reader.fieldnames):
        raise ValueError("Required unique CSV headers: "+", ".join(required))
    rows=[]
    for row in reader:
        if None in row or any(v is None for v in row.values()) or len(rows)>=2000:
            raise ValueError("Invalid row width or too many rows")
        rows.append(row)
    key,num,day=required
    mode=spec["mode"]
    def number(row):
        try:
            n=Decimal(row[num].strip())
            return n if n.is_finite() and abs(n)<=Decimal("1e12") and (not n or abs(n)>=Decimal("0.000001")) else None
        except InvalidOperation:
            return None
    def parsed(row):
        try:
            value=row[day].strip()
            d=date.fromisoformat(value)
            return d if d.isoformat()==value else None
        except ValueError:
            return None
    if mode=="missing-fields":
        return {"missing":{k:sum(not row[k].strip() for row in rows) for k in required}}
    if mode in ("duplicate-identifiers","identifier-frequency"):
        counts=Counter(row[key].strip() for row in rows if row[key].strip())
        return {"counts":{k:v for k,v in counts.items() if mode=="identifier-frequency" or v>1}}
    if mode=="date-validation":
        return {"invalid_rows":[i for i,row in enumerate(rows,2) if parsed(row) is None]}
    if mode=="date-range":
        dates=[d for row in rows if (d:=parsed(row)) is not None]
        return {"earliest":str(min(dates)) if dates else None,"latest":str(max(dates)) if dates else None,"invalid_count":len(rows)-len(dates)}
    nums=[number(row) for row in rows]
    if mode=="invalid-numbers":
        return {"invalid_rows":[i for i,n in enumerate(nums,2) if n is None]}
    if mode in ("negative-values","zero-values"):
        return {"rows":[i for i,n in enumerate(nums,2) if n is not None and (n<0 if mode=="negative-values" else n==0)]}
    with localcontext() as ctx:
        ctx.prec=50
        if mode=="numeric-summary":
            valid=[n for n in nums if n is not None]
            return {"count":len(valid),"invalid_count":len(rows)-len(valid),"sum":str(sum(valid)),"min":str(min(valid)) if valid else None,"max":str(max(valid)) if valid else None,"mean":str(sum(valid)/len(valid)) if valid else None}
        if mode=="monthly-totals":
            totals={}
            skipped=0
            for row,n in zip(rows,nums):
                d=parsed(row)
                if d is None or n is None:
                    skipped+=1
                    continue
                month=d.isoformat()[:7]
                totals[month]=totals.get(month,Decimal(0))+n
            return {"totals":{k:str(v) for k,v in sorted(totals.items())},"skipped":skipped}
    raise ValueError("Unknown check")
