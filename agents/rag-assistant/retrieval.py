"""Small lexical retriever; no vector database or external service."""
import re

def retrieve(pages, question, limit=4):
    terms = set(re.findall(r"\w+", question.lower()))
    ranked = []
    for number, text in pages:
        for start in range(0, len(text), 800):
            chunk = text[start:start+1000]
            score = len(terms.intersection(re.findall(r"\w+", chunk.lower())))
            if score:
                ranked.append((score, number, chunk))
    ranked.sort(key=lambda item: -item[0])
    return [(number, chunk) for _, number, chunk in ranked[:limit]]
