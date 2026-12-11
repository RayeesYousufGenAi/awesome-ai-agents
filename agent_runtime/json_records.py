import json
from collections import Counter

def unique_pairs(pairs):
    result={}
    for key,value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key]=value
    return result

def reject_constant(value):
    raise ValueError("Nonfinite JSON number")

def canonical(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(",",":"))

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Input exceeds 20,000 characters")
    try:
        rows=json.loads(text,object_pairs_hook=unique_pairs,parse_constant=reject_constant)
        if not isinstance(rows,list) or len(rows)>2000 or any(not isinstance(row,dict) for row in rows):
            raise ValueError("Provide a JSON array of up to 2000 objects")
        fields=spec["fields"]
        mode=spec["mode"]
        key=fields[0]
        if mode=="required-keys":
            return {"rows":[{"index":i,"missing":[f for f in fields if f not in row]} for i,row in enumerate(rows) if any(f not in row for f in fields)]}
        if mode=="null-values":
            return {"counts":{f:sum(f in row and row[f] is None for row in rows) for f in fields}}
        if mode=="duplicate-ids":
            counts=Counter(row[key] for row in rows if isinstance(row.get(key),str) and row[key].strip())
            return {"duplicates":{k:v for k,v in counts.items() if v>1}}
        if mode=="field-types":
            return {"types":{f:dict(Counter(type(row[f]).__name__ for row in rows if f in row)) for f in fields}}
        if mode=="unknown-keys":
            return {"keys":sorted({k for row in rows for k in row if k not in fields})}
        if mode=="empty-strings":
            return {"rows":[{"index":i,"fields":[f for f in fields if isinstance(row.get(f),str) and not row[f].strip()]} for i,row in enumerate(rows) if any(isinstance(row.get(f),str) and not row[f].strip() for f in fields)]}
        if mode=="identifier-format":
            return {"invalid_indices":[i for i,row in enumerate(rows) if not isinstance(row.get(key),str) or not row[key].strip()]}
        if mode=="field-coverage":
            return {"total":len(rows),"present":{f:sum(f in row for row in rows) for f in fields}}
        if mode=="exact-duplicates":
            groups={}
            for i,row in enumerate(rows):
                groups.setdefault(canonical(row),[]).append(i)
            return {"duplicate_groups":[v for v in groups.values() if len(v)>1]}
        if mode=="field-cardinality":
            return {"distinct":{f:len({canonical(row[f]) for row in rows if f in row}) for f in fields}}
        raise ValueError("Unknown check")
    except (RecursionError,OverflowError) as exc:
        raise ValueError("JSON exceeds supported complexity") from exc
