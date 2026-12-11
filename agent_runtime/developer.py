import ast
import json

def analyze(mode,text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Input too large")
    if mode in ("imports","functions"):
        tree=ast.parse(text)
        if mode=="imports":
            imports=[]
            for node in ast.walk(tree):
                if isinstance(node,ast.Import):
                    imports.extend(a.name for a in node.names)
                elif isinstance(node,ast.ImportFrom):
                    imports.append("."*node.level+(node.module or ""))
            return {"imports":sorted(set(imports))}
        return {"functions":[{"name":n.name,"line":n.lineno,"parameters":len(n.args.posonlyargs)+len(n.args.args)+len(n.args.kwonlyargs),"branch_nodes":sum(isinstance(x,(ast.If,ast.For,ast.While,ast.Try,ast.Match)) for x in ast.walk(n))} for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]}
    def unique(pairs):
        result={}
        for k,v in pairs:
            if k in result:
                raise ValueError("Duplicate JSON key")
            result[k]=v
        return result
    def invalid(value):
        raise ValueError("Nonstandard JSON constant")
    data=json.loads(text,object_pairs_hook=unique,parse_constant=invalid)
    if mode=="diff":
        if not isinstance(data,list) or len(data)!=2 or not all(isinstance(x,dict) for x in data):
            raise ValueError("Expected two objects")
        a,b=data
        return {"added":sorted(b.keys()-a.keys()),"removed":sorted(a.keys()-b.keys()),"changed":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k] or type(a[k])!=type(b[k]))}
    if mode=="structure":
        stack=[(data,0)]
        counts={}
        depth=0
        while stack:
            value,d=stack.pop()
            depth=max(depth,d)
            kind=type(value).__name__
            counts[kind]=counts.get(kind,0)+1
            if isinstance(value,dict):
                stack.extend((v,d+1) for v in value.values())
            elif isinstance(value,list):
                stack.extend((v,d+1) for v in value)
        return {"types":counts,"max_depth":depth,"top_level_keys":sorted(data) if isinstance(data,dict) else []}
    raise ValueError("Unsupported mode")
