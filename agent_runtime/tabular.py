import csv
import io
import math
from collections import Counter
from statistics import mean

def analyze(text, mode):
    if len(text)>20000:
        raise ValueError("Input too large")
    reader=csv.reader(io.StringIO(text),strict=True)
    header=next(reader,[])
    if not header or len(header)>100 or len(set(header))!=len(header) or any(not h.strip() for h in header):
        raise ValueError("Unique nonempty headers required")
    rows=list(reader)
    if not rows or len(rows)>2000 or any(len(r)!=len(header) for r in rows):
        raise ValueError("Invalid row count or inconsistent width")
    if mode=="nulls":
        return {"rows":len(rows),"missing":{h:sum(not r[i].strip() for r in rows) for i,h in enumerate(header)}}
    if mode=="duplicates":
        counts=Counter(r[0] for r in rows if r[0].strip())
        return {"rows":len(rows),"missing_keys":sum(not r[0].strip() for r in rows),"duplicate_keys":{k:v for k,v in counts.items() if v>1}}
    if mode=="numeric":
        result={}
        for i,h in enumerate(header):
            values=[]
            for r in rows:
                try:
                    v=float(r[i])
                    if math.isfinite(v):
                        values.append(v)
                except ValueError:
                    pass
            if values:
                result[h]={"count":len(values),"min":min(values),"max":max(values),"mean":mean(values)}
        return result
    raise ValueError("Unsupported analysis")
