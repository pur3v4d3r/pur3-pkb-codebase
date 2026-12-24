#!/usr/bin/env python3
"""33_llm_longform.py - Phase 4 P4-4: long-form AI analysis for flagship techniques (target 2000+ words of prose per technique).
Writer qwen3.8:27b writes 9 sections in 3 grouped calls from ONLY the technique's cited claims (+ labelled AI-supplied claims as
lower-trust context); judge gemma4:26b (other family) rates each section; a deterministic gate rejects numbers not present in the
input and named places/regulations. Sections that fail get ONE regeneration (new seed), then are dropped (never edited).
Output: data/techniques/<slug>.json ai_depth = {model, judge, hash, sections:[{heading,text,judge}]}.
Usage: python 33_llm_longform.py [--only slug ...] [--force]. ASCII-only prints."""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

D = Path(r"D:\01-projects\fishing-inventory\pipeline\data\techniques")
OLLAMA = "http://localhost:11434/api/chat"
WRITER, JUDGE = "qwen3.8:27b", "gemma4:26b"
PV = "long-v1"
GROUPS = [
    [("How it works and why bass eat it", "the mechanics of the presentation, what the bait looks like to a bass, and the feeding behaviour it triggers"),
     ("Building the setup", "step-by-step rigging or tying, hook and weight choices, and how to check the bait runs true"),
     ("Choosing the gear", "rod, reel, line and weight reasoning, and how each choice changes feel, depth control and hookups")],
    [("Working the bait", "retrieve styles, cadence variations, depth control, and how to read bites and set the hook"),
     ("Reading conditions", "how season, water temperature, clarity, wind and light change where and how to fish it"),
     ("Cover and structure", "which cover and bottom types suit it, how to approach and cast to each, and what to skip")],
    [("Mistakes and fixes", "the common errors, how each shows up on the water, and how to correct it"),
     ("Adjusting when it is not working", "a decision sequence of changes (weight, size, color, speed, location) in the order worth trying"),
     ("Adapting it to stained, grassy and tannic waters", "general reasoning for tea-colored or stained water with grass edges and wood, without naming specific lakes or claiming local facts")],
]
SYS_W = ("You are an experienced bass guide writing one chapter of a personal reference book about a single technique. Write second-person, "
         "practical, cause-and-effect prose in flowing paragraphs (no bullet lists, no sub-headings). Use ONLY facts from the supplied "
         "'cited' and 'ai_supplied' notes plus ordinary fishing reasoning that follows from them. Every number (weights, sizes, depths, "
         "line pound-test, temperatures, speeds) must appear in the supplied notes; if a number is not in the notes, describe it in words "
         "(a lighter weight, a longer pause) instead. Never mention regulations, fees, named lakes, rivers, towns, tournaments, or named "
         "anglers. No invented statistics or product claims. Each section is 240-330 words in 3-4 paragraphs. Vary sentence openings and "
         "length; never start two sentences the same way; do not use the phrases 'game changer', 'pro tip', 'it is crucial', 'make sure', "
         "'whether you', 'in conclusion', 'when it comes to'.")
SYS_J = ("You are a strict bass-fishing fact-checker. You get cited notes about a technique and numbered sections written from them. For each "
         "section give a verdict: 'supported' = every specific claim is in the notes or is ordinary reasoning that follows from them; "
         "'unsupported' = contains a specific number, product, place, statistic or technique claim not in the notes, contradicts the notes, "
         "or gives physically illogical bass-fishing advice. List the offending phrase in 'problem' (empty when supported). Be strict about numbers.")
WSCHEMA = {"type": "object", "properties": {"sections": {"type": "array", "items": {"type": "object", "properties": {
    "heading": {"type": "string"}, "text": {"type": "string"}}, "required": ["heading", "text"]}}}, "required": ["sections"]}
JSCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "verdict": {"type": "string", "enum": ["supported", "unsupported"]}, "problem": {"type": "string"}},
    "required": ["n", "verdict", "problem"]}}}, "required": ["verdicts"]}
BAD = re.compile(r"\b(bag limit|creel|size limit|slot limit|licen[sc]e|closed season|lake [A-Z][a-z]+|river|tournament|bassmaster|elite series)\b")
CLICHE = re.compile(r"game changer|pro tip|it is crucial|make sure|whether you|in conclusion|when it comes to", re.I)


def chat(model, system, user, schema, seed, num_predict):
    body = {"model": model, "stream": False, "format": schema, "think": False,
            "options": {"temperature": 0.5, "seed": seed, "num_ctx": 20480, "num_predict": num_predict},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        return json.loads(r.read())["message"]["content"]


def notes_of(rec):
    cited, ai = [], []
    for k in ["rigging", "gear", "retrieve", "mistakes", "north_florida", "conditions_claims"]:
        for c in rec.get(k, []):
            v = f" [{c['value']} {c['unit']}]" if c.get("value") not in (None, "") and c.get("unit") else ""
            cited.append(f"({k}) {c['text']}{v}")
    for c in rec.get("ai_supplied", []):
        ai.append(f"({c['field']}) {c['text']}")
    cond = rec.get("conditions") or {}
    head = f"Technique: {rec['name']}. Summary: {rec.get('summary', '')}. Conditions recorded: {json.dumps(cond)}. Cover: {rec.get('cover')}. Forage: {rec.get('forage')}."
    return head, cited, ai


def number_gate(text, blob):
    bad = [n for n in re.findall(r"\d+(?:[./]\d+)?", text) if n not in blob]
    return bad


def gen_group(rec, group, head, cited, ai, seed):
    user = (head + "\n\nCITED NOTES (trusted):\n" + "\n".join("- " + c for c in cited[:100]) +
            "\n\nAI_SUPPLIED NOTES (lower trust, use sparingly):\n" + "\n".join("- " + c for c in ai[:20]) +
            "\n\nWrite these sections, in this order, with exactly these headings:\n" +
            "\n".join(f"{i + 1}. {h}: {d}" for i, (h, d) in enumerate(group)) + "\nReturn JSON.")
    for k in range(3):  # intermittent early cut-off / malformed JSON: retry with a different seed instead of losing the technique
        try:
            return json.loads(chat(WRITER, SYS_W, user, WSCHEMA, seed + 1000 * k, 4200))["sections"]
        except ValueError as e:
            print("   writer JSON error (seed %d): %s" % (seed + 1000 * k, str(e)[:50]))
    raise ValueError("writer JSON failed 3 times")


def judge(rec, secs, head, cited, ai):
    lst = "\n\n".join(f"SECTION {i + 1} ({s['heading']}):\n{s['text']}" for i, s in enumerate(secs))
    user = head + "\n\nCITED NOTES:\n" + "\n".join("- " + c for c in cited[:100]) + "\n\nAI_SUPPLIED NOTES (already rated plausible by a reviewer; facts from these count as supported):\n" + "\n".join("- " + c for c in ai[:20]) + "\n\n" + lst + "\n\nReturn a verdict for every section number."
    for k in range(3):
        try:
            v = json.loads(chat(JUDGE, SYS_J, user, JSCHEMA, 5 + 100 * k, 1500))["verdicts"]
            break
        except ValueError as e:
            print("   judge JSON error (seed %d): %s" % (5 + 100 * k, str(e)[:50]))
    else:
        raise ValueError("judge JSON failed 3 times")
    return {x["n"]: x for x in v}


def run(rec, force):
    head, cited, ai = notes_of(rec)
    h = hashlib.sha256((PV + WRITER + JUDGE + head + "".join(cited) + "".join(ai)).encode()).hexdigest()[:16]
    if not force and (rec.get("ai_depth") or {}).get("hash") == h:
        return False
    blob = head + " ".join(cited) + " ".join(ai)
    kept, dropped = [], []
    for gi, group in enumerate(GROUPS):
        for attempt, seed in enumerate((7 + gi, 101 + gi)):
            want = [g for g in group if g[0] not in {k["heading"] for k in kept}]
            if not want:
                break
            secs = gen_group(rec, want, head, cited, ai, seed)
            secs = [dict(heading=want[min(i, len(want) - 1)][0], text=s["text"].replace("\ufffd", "'").strip()) for i, s in enumerate(secs[:len(want)])]
            good = []
            for s in secs:
                n_words = len(s["text"].split())
                bad = number_gate(s["text"], blob)
                if n_words < 150 or bad or BAD.search(s["text"]) or CLICHE.search(s["text"]):
                    dropped.append((s["heading"], "gate %s words %d" % (bad[:3], n_words))); continue
                good.append(s)
            if good:
                jv = judge(rec, good, head, cited, ai)
                for i, s in enumerate(good):
                    v = jv.get(i + 1)
                    if v and v["verdict"] == "supported":
                        kept.append({**s, "judge": {"model": JUDGE, "verdict": "supported"}})
                    else:
                        dropped.append((s["heading"], "judge: " + (v or {}).get("problem", "no verdict")[:80]))
    order = [h_ for g in GROUPS for h_, _ in g]
    kept.sort(key=lambda s: order.index(s["heading"]))
    rec["ai_depth"] = {"writer": WRITER, "judge": JUDGE, "hash": h, "sections": kept}
    print(rec["technique_slug"], "sections", len(kept), "words", sum(len(s["text"].split()) for s in kept), "dropped", len(dropped))
    for d in dropped[-6:]:
        print("   drop", d)
    return True


def main():
    force = "--force" in sys.argv
    only = [a for a in sys.argv[sys.argv.index("--only") + 1:] if not a.startswith("--")] if "--only" in sys.argv else None
    for f in sorted(D.glob("*.json")):
        if f.name.startswith("_"):
            continue
        rec = json.loads(f.read_text(encoding="utf8"))
        if (only is not None and f.stem not in only) or (only is None and not rec.get("flagship")):
            continue
        try:
            if run(rec, force):
                f.write_text(json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf8")
        except Exception as e:
            print(f.stem, "ERROR", str(e)[:100])


main()
