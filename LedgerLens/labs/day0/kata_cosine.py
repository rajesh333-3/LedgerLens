"""Kata: embeddings, cosine similarity, and why hybrid search exists.

Needs Ollama running with the embedding model:  ollama pull nomic-embed-text
Run: python3 labs/day0/kata_cosine.py

Learning goals
1. Embed sentences and rank them by cosine similarity to a query.
2. Compare with naive keyword overlap (Jaccard on words).
3. See a case where dense wins (paraphrase) and one where keyword overlap wins (exact code).

Exercise: add 3 sentences of your own, including one with an exact code like "E-4417".
"""
import json
import math
import re
import urllib.request

OLLAMA = "http://localhost:11434"
MODEL = "nomic-embed-text"

QUERY = "What is the overdraft fee on my checking account?"
DOCS = [
    "How much am I charged when my account goes negative?",
    "Where is the nearest branch?",
    "Monthly maintenance fee for savings accounts",
    "My cat is sleeping on the keyboard",
    "Error E-4417: statement import failed",
]


def cosine(a, b):
    """cos(theta) = (a . b) / (|a| * |b|)"""
    if len(a) != len(b):
        raise ValueError("vectors must have the same length")
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        raise ValueError("zero vector")
    return dot / (na * nb)


def words(text):
    return set(re.findall(r"[a-z0-9\-]+", text.lower()))


def jaccard(a, b):
    wa, wb = words(a), words(b)
    return len(wa & wb) / len(wa | wb) if wa | wb else 0.0


def embed(texts):
    # Ollama embedding endpoint. If this fails, check the current Ollama API docs.
    req = urllib.request.Request(
        f"{OLLAMA}/api/embed",
        data=json.dumps({"model": MODEL, "input": texts}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)["embeddings"]


def main():
    vectors = embed([QUERY] + DOCS)
    qv, dvs = vectors[0], vectors[1:]
    print(f"query: {QUERY}\nembedding length: {len(qv)}\n")
    rows = [(cosine(qv, dv), jaccard(QUERY, d), d) for dv, d in zip(dvs, DOCS)]
    print(f"{'cosine':>8} {'word-overlap':>13}  text")
    for cos, jac, text in sorted(rows, reverse=True):
        print(f"{cos:8.3f} {jac:13.3f}  {text}")
    print("\nLook for: the paraphrase scores high on cosine with almost no shared words.")


if __name__ == "__main__":
    main()
