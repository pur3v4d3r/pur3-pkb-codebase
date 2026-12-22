#!/usr/bin/env python3
"""32_llm_fill.py - Phase 4 P4-3d (user-approved 2026-12-22): fill technique records with AI-SUPPLIED general-knowledge claims.
Writer qwen3.8:27b drafts claims per technique; judge gemma4:26b (different family) rates each as supported | plausible | doubtful
against the technique's verified cited claims + angling-logic rubric. Kept: supported/plausible. Stored in rec['ai_supplied']
(basis 'ai-supplied', judge verdict kept), NEVER merged into the cited lists; the generator renders them in a labelled callout
'AI-supplied - not cited, judged by a second model, may be off'. No regulations, no named waters/places, no GPS.
Usage: python 32_llm_fill.py [--only slug ...] [--force]. Resumable: skips techniques whose input hash is unchanged."""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

D = Path(r"D:\01-projects\fishing-inventory\pipeline\data\techniques")
OLLAMA = "http://localhost:11434/api/chat"
WRITER, JUDGE = "qwen3.8:27b", "gemma4:26b"
PV = "fill-v1"
FIELDS = ["rigging", "gear", "retrieve", "mistakes", "conditions"]
REG = re.compile(r"\b(bag limit|creel|size limit|licen[sc]e|closed season|slot limit|\$\d)", re.I)

SYS_W = ("You are an experienced bass-fishing guide writing reference notes for a personal knowledge base. Write practical, specific, "
         "correct largemouth-bass technique knowledge. Rules: general angling knowledge only; no regulations, fees or limits; no named lakes, "
         "rivers, towns or tournaments; no invented statistics, records or brand claims; give numbers only as common typical ranges "
         "(hook sizes, weights, line pound-test, rod length/power) and say 'typically'; each claim is one self-contained sentence of "
         "15-45 words; do not repeat the already-cited claims; vary sentence shapes; never start two claims the same way; avoid the "
         "phrases 'game changer', 'pro tip', 'it is crucial', 'make sure to'. Include cause and effect (why it works).")
WSCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": {"type": "object", "properties": {
    "field": {"type": "string", "enum": FIELDS}, "text": {"type": "string"}}, "required": ["field", "text"]}}}, "required": ["claims"]}
SYS_J = ("You are a strict bass-fishing expert fact-checker. For each numbered claim about the named technique, return a verdict: "
         "'supported' = consistent with the cited claims shown or universally standard practice; 'plausible' = common practice that is "
         "reasonable but not in the cited material; 'doubtful' = likely wrong, misleading, specific number you cannot vouch for, mixes up "
         "techniques, or physically illogical for bass fishing. Be skeptical of exact numbers. One short reason each.")
JSCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "verdict": {"type": "string", "enum": ["supported", "plausible", "doubtful"]},
    "reason": {"type": "string"}}, "required": ["n", "verdict", "reason"]}}}, "required": ["verdicts"]}


def chat(model, system, user, schema, num_predict=3500):
    body = {"model": model, "stream": False, "format": schema, "think": False,
            "options": {"temperature": 0.35, "seed": 11, "num_ctx": 12288, "num_predict": num_predict},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1200) as r:
        return json.loads(r.read())["message"]["content"]


def cited_ctx(rec):
    out = []
    for k in ["rigging", "gear", "retrieve", "mistakes", "north_florida", "conditions_claims"]:
        for c in rec.get(k, []):
            out.append(f"[{k}] {c['text']}")
    return out


def run(rec, force):
    ctx = cited_ctx(rec)
    h = hashlib.sha256((PV + WRITER + JUDGE + rec["technique_slug"] + json.dumps(ctx)).encode()).hexdigest()[:16]
    if not force and rec.get("ai_supplied_hash") == h:
        return False
    user = (f"Technique: {rec['name']} (family {rec['family']}; bait classes {', '.join(rec['bait_classes'])}).\n"
            f"Already cited (do not repeat):\n" + "\n".join(ctx[:40]) +
            "\n\nWrite 18 NEW claims: 4 rigging (setup, knots, hooks, how it is built), 4 gear (rod, reel, line, weights, typical size ranges), "
            "4 retrieve (cadence, depth control, strike detection), 3 mistakes, 3 conditions (season, water clarity, temperature, cover, forage "
            "where it shines or fails). Return JSON.")
    claims = json.loads(chat(WRITER, SYS_W, user, WSCHEMA))["claims"]
    claims = [c for c in claims if 40 <= len(c["text"]) <= 420 and not REG.search(c["text"])]
    lst = "\n".join(f"{i + 1}. [{c['field']}] {c['text']}" for i, c in enumerate(claims))
    ju = f"Technique: {rec['name']}.\nCited material:\n" + "\n".join(ctx[:30]) + f"\n\nClaims to judge:\n{lst}\n\nReturn a verdict for every number."
    verd = {v["n"]: v for v in json.loads(chat(JUDGE, SYS_J, ju, JSCHEMA, 2500))["verdicts"]}
    keep, drop = [], 0
    for i, c in enumerate(claims):
        v = verd.get(i + 1)
        if v and v["verdict"] in ("supported", "plausible"):
            keep.append({"field": c["field"], "text": c["text"], "basis": "ai-supplied",
                         "judge": {"model": JUDGE, "verdict": v["verdict"], "reason": v["reason"][:200]}})
        else:
            drop += 1
    rec["ai_supplied"] = keep
    rec["ai_supplied_hash"] = h
    print(rec["technique_slug"], "kept", len(keep), "dropped", drop)
    return True


def main():
    force = "--force" in sys.argv
    only = []
    if "--only" in sys.argv:
        only = [a for a in sys.argv[sys.argv.index("--only") + 1:] if not a.startswith("--")]
    for f in sorted(D.glob("*.json")):
        if f.name.startswith("_") or (only and f.stem not in only):
            continue
        rec = json.loads(f.read_text(encoding="utf8"))
        try:
            if run(rec, force):
                f.write_text(json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf8")
        except Exception as e:
            print(f.stem, "ERROR", str(e)[:80])


main()
