import json
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def generate(mode, model, prompt):
    instructions = {"Email draft": "Draft a professional email.", "Summarize": "Summarize the supplied text.", "Chat": "Answer the user helpfully."}
    if mode not in instructions or not model.strip() or not prompt.strip() or len(prompt)>8000:
        raise ValueError("Invalid input")
    data = json.dumps({"model":model,"messages":[{"role":"system","content":instructions[mode]},{"role":"user","content":prompt}],"stream":False,"options":{"num_predict":256}}).encode()
    request = Request("http://127.0.0.1:11434/api/chat", data=data, headers={"Content-Type":"application/json"})
    with build_opener(ProxyHandler({}), NoRedirect()).open(request, timeout=120) as response:
        result = json.loads(response.read(2_000_000))
    content = result.get("message", {}).get("content")
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("Empty response")
    return content
