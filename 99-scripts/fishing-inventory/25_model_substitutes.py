#!/usr/bin/env python
"""Tactical substitutes between models in the box. Writes data/derived/substitutes.json.
Score = 0.4 * bge-m3 text similarity (ranking aid only) + 0.6 * structured overlap (category, depth range, buoyancy,
sound, shared cover/forage/season/clarity from the models' tactics). Every REASON shown to the user comes from
structured fields only; the embedding never produces a claim. ASCII-only output."""
import glob, json, math, sys, urllib.request
from pathlib import Path
DATA = Path(r"D:/01-projects/fishing-inventory/pipeline/data")
OUT = DATA / "derived" / "substitutes.json"

def sv(sp, k):
    v = sp.get(k)
    return v.get("value") if isinstance(v, dict) else v

def embed(texts):
    body = {"model": "bge-m3", "input": texts}
    req = urllib.request.Request("http://localhost:11434/api/embed", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())["embeddings"]

def cos(a, b):
    d = sum(x * y for x, y in zip(a, b)); return d / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else None

def soundclass(s):
    s = (s or "").lower()
    if not s or s == "unknown": return None
    return "quiet" if s in ("silent", "none") else "loud"

models = {}
for f in sorted(glob.glob(str(DATA / "models" / "*.json"))):
    m = json.load(open(f, encoding="utf8")); models[m["model_slug"]] = m
slugs = sorted(models)
texts = []
for s in slugs:
    m = models[s]; b = m.get("body") or {}
    texts.append(" ".join(str(b.get(k, "")) for k in ("overview", "action_mechanics", "cover_tactics", "retrieve_variations"))[:3000])
E = []
for i in range(0, len(texts), 8):
    E += embed(texts[i:i + 8])
EMB = dict(zip(slugs, E))

def structured(a, b):
    ma, mb = models[a], models[b]; parts, why = [], []
    ta, tb = ma.get("tactics") or {}, mb.get("tactics") or {}
    if ma["category"] == mb["category"]:
        parts.append(1.0); why.append("same type (" + ma["category"] + ")")
        if ma.get("subcategory") and ma.get("subcategory") == mb.get("subcategory"): parts.append(1.0); why.append("same subtype (" + ma["subcategory"] + ")")
    else:
        parts.append(0.0)
    sa, sb = ma["specs"], mb["specs"]
    xa, xb = sv(sa, "depth_max_ft"), sv(sb, "depth_max_ft")
    if xa is not None and xb is not None:
        na, nb = sv(sa, "depth_min_ft") or 0, sv(sb, "depth_min_ft") or 0
        ov = max(0, min(xa, xb) - max(na, nb)); un = max(xa, xb) - min(na, nb)
        r = ov / un if un else 0; parts.append(r)
        if r >= 0.5: why.append("depth overlap (%s to %s ft vs %s to %s ft)" % (na, xa, nb, xb))
    ba, bb = sv(sa, "buoyancy"), sv(sb, "buoyancy")
    if ba and bb and "unknown" not in (ba, bb):
        parts.append(1.0 if ba == bb else 0.0)
        if ba == bb: why.append("both " + ba)
    ca, cb = soundclass(sv(sa, "sound_profile")), soundclass(sv(sb, "sound_profile"))
    if ca and cb:
        parts.append(1.0 if ca == cb else 0.0)
        if ca == cb: why.append("both " + ca)
    for key, lab in (("cover", "cover"), ("forage", "forage"), ("season", "season"), ("water_clarity", "clarity")):
        j = jac(ta.get(key, []), tb.get(key, []))
        if j is not None:
            parts.append(j)
            sh = sorted(set(ta.get(key, [])) & set(tb.get(key, [])))
            if sh and j >= 0.34: why.append("shared " + lab + ": " + ", ".join(sh[:4]))
    return (sum(parts) / len(parts) if parts else 0.0), why

res = {}
for a in slugs:
    cand = []
    for b in slugs:
        if a == b: continue
        st, why = structured(a, b)
        sc = 0.4 * cos(EMB[a], EMB[b]) + 0.6 * st
        cand.append((sc, b, why))
    cand.sort(key=lambda x: (-x[0], x[1]))
    res[a] = [{"slug": b, "score": round(sc, 3), "reasons": why} for sc, b, why in cand[:4]]
OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf8")
print("models", len(res), "written", OUT)
for a in slugs[:4]: print(a, [(x["slug"], x["score"]) for x in res[a]])
