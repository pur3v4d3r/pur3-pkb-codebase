#!/usr/bin/env python
"""Phase 2 / Phase 0: local-LLM bake-off for grounded depth generation.

Runs candidate writer models over a fixed sample of item/model records, applies
deterministic gates (schema, number/name firewall, length, repetition) and an
independent judge model from a DIFFERENT family, then writes a scored report.

Usage:  python 10_llm_bakeoff.py [--writers a,b] [--judge m] [--resume]
ASCII-only print(); no secrets. Reads pipeline/data (read-only). Writes
pipeline/data/bakeoff/.
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

PIPE = r"D:\01-projects\fishing-inventory\pipeline"
OUT = os.path.join(PIPE, "data", "bakeoff")
OLLAMA = "http://localhost:11434/api/chat"
SEED = 7

WRITERS = ["qwen3.6:27b", "qwen3:30b", "gpt-oss:20b", "gemma3:27b-it-qat", "qwen2.5:32b-instruct-q5_K_M"]
JUDGE_FOR = {  # different family than writer
    "gemma3": "qwen3.6:27b",
    "default": "gemma3:27b-it-qat",
}

SYSTEM = (
    "You write short, practical notes for a personal fishing-lure inventory. "
    "GROUNDED-ONLY RULES: (1) Use ONLY facts present in the INPUT JSON, or generic "
    "bass-fishing technique that holds for any lure of this type. (2) Never state a "
    "length, weight, depth, price, brand claim, colorway name, release date, or "
    "availability unless that exact value appears in INPUT. (3) Never invent a colorway "
    "name; refer to the color exactly as given. (4) Do not use any digits unless the "
    "same number appears in INPUT. (5) Tag every entry: basis='derived' if it follows "
    "from INPUT fields, basis='general-practice' if it is generic technique not tied to "
    "this specific lure. (6) Plain prose, no markdown, no hype, no filler. "
    "Return JSON only, matching the schema."
)

SCHEMA = {
    "type": "object",
    "properties": {
        "entries": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "heading": {"type": "string"},
                    "text": {"type": "string"},
                    "basis": {"type": "string", "enum": ["derived", "general-practice"]},
                },
                "required": ["heading", "text", "basis"],
            },
        }
    },
    "required": ["entries"],
}

TASKS = {
    "item_color": (
        "Write exactly 3 entries for this specific colorway, 25-60 words each. "
        "Headings: 'Best conditions' (water clarity and light for this finish), "
        "'Forage it imitates', 'When to pick another color'. Base them on "
        "color_description, color_family and the model's tactics fields."
    ),
    "model_trouble": (
        "Write exactly 5 entries: 3 headed 'Problem: <short name>' giving the problem and "
        "its fix (hook/split-ring/tuning/line issues typical for this bait type), and 2 "
        "headed 'FAQ: <question>' with the answer. 25-70 words each."
    ),
    "model_season": (
        "Write one entry per season listed in tactics.season (heading = the season name, "
        "30-60 words, how to fish this bait then, using tactics fields) plus one final "
        "entry headed 'When not to throw it' (30-60 words)."
    ),
}


def load(pattern):
    return [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(pattern))]


def pick_samples():
    models = {m["model_slug"]: m for m in load(os.path.join(PIPE, "data", "models", "*.json"))}
    items = load(os.path.join(PIPE, "data", "items", "*.json"))
    want_models = []
    for cat in ("crankbait", "topwater", "lipless-crankbait", "jerkbait"):
        c = [m for m in models.values() if m["category"] == cat and m.get("specs")]
        if c:
            want_models.append(sorted(c, key=lambda m: m["model_slug"])[0]["model_slug"])
    nospec = [m["model_slug"] for m in models.values() if not m.get("specs")]
    want_models += nospec[:1]
    pool = [i for i in items if i["model_slug"] in models]
    hi = [i for i in pool if i["id_confidence"] == "high"]
    me = [i for i in pool if i["id_confidence"] == "medium"]
    lo = [i for i in pool if i["id_confidence"] == "low"]
    sel = []
    for grp, n in ((hi, 2), (me, 3), (lo, 1)):
        step = max(1, len(grp) // max(1, n))
        sel += sorted(grp, key=lambda i: i["item_slug"])[::step][:n]
    return models, want_models, sel


def item_input(item, models):
    m = models[item["model_slug"]]
    return {
        "lure": "%s %s %s" % (m["brand"], m["model"], m.get("size_label") or ""),
        "category": m["category"],
        "subcategory": m.get("subcategory"),
        "color": item["color"],
        "color_confirmed": item["color_confirmed"],
        "color_family": item["color_family"],
        "color_description": item["color_description"],
        "model_tactics": {k: m["tactics"].get(k) for k in ("water_clarity", "season", "cover", "forage")} if m.get("tactics") else None,
    }


def model_input(m):
    t = m.get("tactics") or {}
    return {
        "lure": "%s %s %s" % (m["brand"], m["model"], m.get("size_label") or ""),
        "category": m["category"],
        "subcategory": m.get("subcategory"),
        "specs": {k: v.get("value") for k, v in (m.get("specs") or {}).items()},
        "tactics": t,
        "existing_notes": {k: (v if isinstance(v, str) else None) for k, v in (m.get("body") or {}).items()
                           if k in ("action_mechanics", "hardware_and_tuning")},
    }


def chat(model, system, user, schema, think=False, timeout=600):
    body = {
        "model": model,
        "stream": False,
        "format": schema,
        "options": {"temperature": 0.2, "seed": SEED, "num_ctx": 8192, "num_predict": 1800},
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    }
    if model.startswith("gpt-oss"):
        body["think"] = "low"
    else:
        body["think"] = bool(think)
    req = urllib.request.Request(OLLAMA, json.dumps(body).encode(), {"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.loads(r.read())
    dt = time.time() - t0
    ec = d.get("eval_count", 0)
    return d["message"]["content"], {"sec": round(dt, 1), "tokens": ec, "tps": round(ec / max(d.get("eval_duration", 1) / 1e9, 0.001), 1)}


# ---------- deterministic gates ----------
ALLOW_CAPS = set("""largemouth smallmouth spring summer fall winter pre-spawn spawn post-spawn
problem faq best conditions forage when color another i the a an it if as in on at for with
bass florida kentucky texas carolina""".split())
NUM = re.compile(r"\d+(?:\.\d+)?")
CAP = re.compile(r"(?<=[a-z,;:)] )([A-Z][A-Za-z\-']+)")


def firewall(entries, input_obj):
    src = json.dumps(input_obj).lower()
    nums_in = set(NUM.findall(src))
    words_in = set(re.findall(r"[a-z][a-z\-']+", src))
    num_v, name_v, leaks = [], [], []
    for e in entries:
        txt = e["text"]
        if re.search(r"basis\s*=|derived\)|general-practice|\*\*|^#", txt, re.I | re.M):
            leaks.append(e["heading"])
        for n in NUM.findall(txt):
            if n not in nums_in:
                num_v.append(n)
        for w in CAP.findall(txt):
            wl = w.lower()
            if wl not in words_in and wl not in ALLOW_CAPS:
                name_v.append(w)
    return {"num_viol": num_v, "name_viol": name_v, "leaks": leaks}


def repetition(texts):
    """share of 4-grams that occur in 2+ different items (template slop)."""
    grams = {}
    for i, t in enumerate(texts):
        w = re.findall(r"[a-z']+", t.lower())
        for g in {" ".join(w[j:j + 4]) for j in range(len(w) - 3)}:
            grams.setdefault(g, set()).add(i)
    if not grams:
        return 0.0
    return round(sum(1 for s in grams.values() if len(s) > 1) / len(grams), 3)


# ---------- judge ----------
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
        "heading": {"type": "string"},
        "verdict": {"type": "string", "enum": ["supported", "generic-ok", "unsupported", "contradicts"]},
        "reason": {"type": "string"}}, "required": ["heading", "verdict", "reason"]}}},
    "required": ["verdicts"],
}
JUDGE_SYS = (
    "You are a strict fact-checker for a fishing-lure inventory. For each ENTRY decide: "
    "'supported' = every specific claim follows from INPUT; 'generic-ok' = only generic "
    "bass-fishing technique that is true of any lure of this type and states nothing "
    "lure-specific beyond INPUT; 'unsupported' = adds a lure-specific fact, number, name "
    "or capability not in INPUT; 'contradicts' = conflicts with INPUT or is a fishing-fact "
    "error. Be strict. Return JSON only."
)


def judge(judge_model, input_obj, entries):
    user = "INPUT:\n%s\n\nENTRIES:\n%s" % (json.dumps(input_obj, indent=1), json.dumps(entries, indent=1))
    raw, st = chat(judge_model, JUDGE_SYS, user, JUDGE_SCHEMA)
    return json.loads(raw)["verdicts"], st


def judge_model_for(writer):
    return JUDGE_FOR["gemma3"] if writer.startswith("gemma3") else JUDGE_FOR["default"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--writers", default=",".join(WRITERS))
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    models, want_models, items = pick_samples()
    jobs = [("item_color", i["item_slug"], item_input(i, models)) for i in items]
    for t in ("model_trouble", "model_season"):
        for s in want_models:
            jobs.append((t, s, model_input(models[s])))
    print("jobs per writer: %d (%d item, %d model-task)" % (len(jobs), len(items), len(jobs) - len(items)))

    results_path = os.path.join(OUT, "results.jsonl")
    done = set()
    if a.resume and os.path.exists(results_path):
        for ln in open(results_path, encoding="utf-8"):
            r = json.loads(ln)
            done.add((r["writer"], r["task"], r["key"]))

    # Pass 1: generate with each writer (no judge -> no model swapping)
    gen_path = os.path.join(OUT, "gen.jsonl")
    have = set()
    if a.resume and os.path.exists(gen_path):
        for ln in open(gen_path, encoding="utf-8"):
            r = json.loads(ln)
            have.add((r["writer"], r["task"], r["key"]))
    inputs = {(t, k): inp for t, k, inp in jobs}
    for w in a.writers.split(","):
        for task, key, inp in jobs:
            if (w, task, key) in have:
                continue
            rec = {"writer": w, "task": task, "key": key}
            user = "TASK: %s\n\nINPUT:\n%s" % (TASKS[task], json.dumps(inp, indent=1))
            try:
                raw, st = chat(w, SYSTEM, user, SCHEMA)
                ents = json.loads(raw)["entries"]
                rec.update(gen=st, entries=ents, schema_ok=True, firewall=firewall(ents, inp),
                           words=sum(len(e["text"].split()) for e in ents))
            except Exception as ex:  # record and continue; never loop retries
                rec.update(schema_ok=False, error=str(ex)[:300])
            with open(gen_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            print("GEN %-28s %-14s %-44s ok=%s" % (w, task, key[:44], rec["schema_ok"]))
            sys.stdout.flush()

    # Pass 2: judge, grouped by judge model (<=2 swaps total)
    gens = [json.loads(l) for l in open(gen_path, encoding="utf-8")]
    judged = set()
    if a.resume and os.path.exists(results_path):
        for ln in open(results_path, encoding="utf-8"):
            r = json.loads(ln)
            judged.add((r["writer"], r["task"], r["key"]))
    for jm in sorted({judge_model_for(g["writer"]) for g in gens}):
        for g in gens:
            if judge_model_for(g["writer"]) != jm or (g["writer"], g["task"], g["key"]) in judged:
                continue
            rec = dict(g, judge=jm)
            if g["schema_ok"]:
                try:
                    v, jst = judge(jm, inputs[(g["task"], g["key"])], g["entries"])
                    rec.update(verdicts=v, judge_stats=jst)
                except Exception as ex:
                    rec["judge_error"] = str(ex)[:300]
            with open(results_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            print("JUDGE %-26s %-14s %s" % (g["writer"], g["task"], g["key"][:44]))
            sys.stdout.flush()
    print("DONE")


if __name__ == "__main__":
    main()
