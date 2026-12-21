#!/usr/bin/env python
"""Embed each item's visible-finish description (bge-m3 via Ollama) and store the nearest other items
as items[].similar = [{slug, score}] in data/items. Deterministic, no generated text. ASCII-only prints."""
import glob
import json
import math
import urllib.request

P = r"D:\01-projects\fishing-inventory\pipeline\data\items"
MODEL = "BGE-M3:latest"
K, MIN = 3, 0.90


def embed(texts):
    out = []
    for i in range(0, len(texts), 32):
        req = urllib.request.Request("http://localhost:11434/api/embed",
                                     json.dumps({"model": MODEL, "input": texts[i:i + 32]}).encode(),
                                     {"Content-Type": "application/json"})
        out += json.loads(urllib.request.urlopen(req, timeout=300).read())["embeddings"]
    return out


def main():
    files = sorted(glob.glob(P + r"\*.json"))
    recs = [json.load(open(f, encoding="utf-8")) for f in files]
    texts = ["%s lure finish: %s" % (r["color_family"].replace("-", " "), r["color_description"]) for r in recs]
    E = embed(texts)
    E = [[x / math.sqrt(sum(y * y for y in v)) for x in v] for v in E]
    n_with = 0
    for i, r in enumerate(recs):
        sc = []
        for j, r2 in enumerate(recs):
            if i == j or r2["item_slug"] == r["item_slug"]:
                continue
            sc.append((sum(a * b for a, b in zip(E[i], E[j])), r2["item_slug"]))
        sc.sort(reverse=True)
        sim = [{"slug": s, "score": round(v, 3)} for v, s in sc[:K] if v >= MIN]
        if sim:
            r["similar"] = sim
            n_with += 1
        else:
            r.pop("similar", None)
        json.dump(r, open(files[i], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("items %d, with similar %d (K=%d, min score %.2f)" % (len(recs), n_with, K, MIN))
    for r in recs[:3]:
        print(r["item_slug"][:50], [(x["slug"][:40], x["score"]) for x in r.get("similar", [])])


if __name__ == "__main__":
    main()
