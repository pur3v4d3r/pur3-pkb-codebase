#!/usr/bin/env python
"""Phase 2: grounded-only depth generation with local models -> `depth` block in data JSON.

Stages (run separately, all resumable):
  gen     writer model creates entries for every target record     -> data/depth_staging/gen.jsonl
  judge   different-family judge fact-checks each entry            -> data/depth_staging/judged.jsonl
  review  writes data/depth_staging/REVIEW.md (random sample + all drops)
  apply   merges passing entries into data/{models,items}/*.json   (backup first)

Usage: python 11_llm_depth.py <stage> [--kind model|item] [--limit N] [--sample N]
Gates: schema, entry count, number/name/markup firewall, spelled-number check, judge verdict.
Entries failing any gate are DROPPED (never rewritten). A record is applied only if >= 60% of
its entries survive. ASCII-only prints.
"""
import argparse
import glob
import hashlib
import importlib.util
import json
import os
import random
import re
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bake", os.path.join(HERE, "10_llm_bakeoff.py"))
bake = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bake)

PIPE = bake.PIPE
DATA = os.path.join(PIPE, "data")
STAGE = os.path.join(DATA, "depth_staging")
WRITER = "qwen3.6:27b"
JUDGE = "gemma3:27b-it-qat"
PROMPT_VERSION = "depth-v2"
MIN_KEEP = 0.6

SYSTEM = bake.SYSTEM + (
    " Never append tags, metadata or the word 'basis' inside the text field; the basis field carries it. "
    "If color_confirmed is false, call the color 'this finish' and never present the descriptive "
    "placeholder as an official name. Vary sentence structure; do not reuse stock phrases."
)
TASKS = dict(bake.TASKS)
TASKS["item_color"] = (
    "Write exactly 3 entries for this specific colorway, 25-60 words each, headings exactly: "
    "'Best conditions', 'Forage it imitates', 'When to pick another color'. "
    "STYLE RULES: open every entry with a concrete visual detail taken from color_description "
    "(for example a back color, belly, flash, eye or marking) -- never open with 'This finish', "
    "'This color', 'Switch to' or 'The lure'. Each entry must mention at least one specific detail "
    "from color_description that no other colorway would share. Vary sentence length. "
    "CONTENT RULES: use model_tactics only where it is not null. If model_tactics or its forage is "
    "null, write 'Forage it imitates' only from the visible colors (what natural prey those colors "
    "resemble in general) and set basis to general-practice; do not claim what this lure targets. "
    "Never mention seasons or cover unless model_tactics lists them."
)
_ONES = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
_TENS = {w: 10 * i for i, w in enumerate("x x twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "x"}
SPELLED = re.compile(r"\b((?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?"
                     r"|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|hundred|thousand)\b", re.I)


def spelled_value(w):
    w = w.lower().replace("-", " ")
    if w in ("hundred", "thousand"):
        return None
    parts = w.split()
    v = _TENS.get(parts[0], _ONES.get(parts[0]))
    if len(parts) == 2:
        v += _ONES[parts[1]]
    return v


def sanitize(t):
    t = re.sub(r"\s*\(?\s*basis\s*[=:]\s*['\"]?[\w\- ]+['\"]?\s*\)?\s*\.?\s*$", "", t.strip(), flags=re.I)
    t = re.sub(r"[*_`#]+", "", t)
    return re.sub(r"\s+", " ", t).strip()


def firewall(entries, inp):
    src = json.dumps(inp).lower()
    nums_in = set(bake.NUM.findall(src))
    words_in = set(re.findall(r"[a-z][a-z\-']+", src))
    bad = {}
    for k, e in enumerate(entries):
        why = []
        txt = e["text"]
        if re.search(r"basis\s*=|\*\*|^#", txt, re.I | re.M):
            why.append("markup-leak")
        for n in bake.NUM.findall(txt):
            if n not in nums_in:
                why.append("number:" + n)
        for w in SPELLED.findall(txt):
            v = spelled_value(w)
            if v is None or str(v) not in nums_in:
                why.append("spelled-number:" + w.lower())
        for w in re.findall(r"(?<=[a-z,;)] )([A-Z][A-Za-z\-]+)", txt):
            wl = w.lower()
            if wl not in words_in and wl not in bake.ALLOW_CAPS and wl not in ("fahrenheit", "celsius", "multi"):
                why.append("name:" + w)
        if why:
            bad[k] = why
    return bad


def targets(kind):
    models = {m["model_slug"]: m for m in bake.load(os.path.join(DATA, "models", "*.json"))}
    out = []
    if kind in (None, "model"):
        for s, m in sorted(models.items()):
            if m.get("tactics"):
                out.append(("model", s, bake.model_input(m)))
    if kind in (None, "item"):
        for i in bake.load(os.path.join(DATA, "items", "*.json")):
            if i["model_slug"] in models and models[i["model_slug"]].get("tactics"):
                out.append(("item", i["item_slug"], bake.item_input(i, models)))
    return out


def ihash(inp, tasks):
    return hashlib.sha256((PROMPT_VERSION + json.dumps(inp, sort_keys=True) + json.dumps(tasks)).encode()).hexdigest()[:16]


def read_jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []


def append(p, rec):
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")


def task_names(kind):
    return ["item_color"] if kind == "item" else ["model_trouble", "model_season"]


def stage_gen(a):
    os.makedirs(STAGE, exist_ok=True)
    gp = os.path.join(STAGE, "gen.jsonl")
    have = {(r["kind"], r["slug"], r["input_hash"]) for r in read_jsonl(gp)}
    tg = targets(a.kind)
    if a.limit:
        tg = tg[: a.limit]
    t0 = time.time()
    for n, (kind, slug, inp) in enumerate(tg, 1):
        h = ihash(inp, [TASKS[t] for t in task_names(kind)])
        if (kind, slug, h) in have:
            continue
        ents, err = [], None
        try:
            for t in task_names(kind):
                user = "TASK: %s\n\nINPUT:\n%s" % (TASKS[t], json.dumps(inp, indent=1))
                raw, _ = bake.chat(WRITER, SYSTEM, user, bake.SCHEMA)
                for e in json.loads(raw)["entries"]:
                    e["text"] = sanitize(e["text"])
                    e["heading"] = sanitize(e["heading"])
                    ents.append(e)
        except Exception as ex:
            err = str(ex)[:200]
        append(gp, {"kind": kind, "slug": slug, "input_hash": h, "entries": ents, "error": err})
        print("GEN %d/%d %s %s (%d entries) %.0fs" % (n, len(tg), kind, slug[:50], len(ents), time.time() - t0))
        sys.stdout.flush()


def stage_judge(a):
    gp, jp = os.path.join(STAGE, "gen.jsonl"), os.path.join(STAGE, "judged.jsonl")
    tg = {(k, s): inp for k, s, inp in targets(None)}
    have = {(r["kind"], r["slug"], r["input_hash"]) for r in read_jsonl(jp)}
    gens = read_jsonl(gp)
    todo = [g for g in gens if (g["kind"], g["slug"], g["input_hash"]) not in have and g["entries"]]
    if a.kind:
        todo = [g for g in todo if g["kind"] == a.kind]
    for n, g in enumerate(todo, 1):
        inp = tg.get((g["kind"], g["slug"]))
        if inp is None:
            continue
        fw = firewall(g["entries"], inp)
        rec = {"kind": g["kind"], "slug": g["slug"], "input_hash": g["input_hash"], "entries": g["entries"], "fw": fw}
        try:
            v, _ = bake.judge(JUDGE, inp, g["entries"])
            by_head = {}
            for x in v:
                by_head.setdefault(x["heading"], x)
            rec["verdicts"] = [by_head.get(e["heading"]) for e in g["entries"]]
        except Exception as ex:
            rec["judge_error"] = str(ex)[:200]
        append(jp, rec)
        print("JUDGE %d/%d %s" % (n, len(todo), g["slug"][:60]))
        sys.stdout.flush()


def survivors(rec):
    """Return (kept_entries, drops[(entry, reason)])."""
    kept, drops = [], []
    vs = rec.get("verdicts")
    fw = {int(k): v for k, v in rec["fw"].items()}
    for k, e in enumerate(rec["entries"]):
        if k in fw:
            drops.append((e, "firewall:" + ",".join(fw[k])))
            continue
        if not vs or vs[k] is None:
            drops.append((e, "no-judge-verdict"))
            continue
        if vs[k]["verdict"] in ("unsupported", "contradicts"):
            drops.append((e, "judge:%s:%s" % (vs[k]["verdict"], vs[k]["reason"][:120])))
            continue
        kept.append(e)
    return kept, drops


def latest(recs):
    d = {}
    tg = {(k, s): inp for k, s, inp in targets(None)}
    for r in recs:
        if (r["kind"], r["slug"]) in tg:
            r["fw"] = firewall(r["entries"], tg[(r["kind"], r["slug"])])  # always current rules
        d[(r["kind"], r["slug"])] = r
    return d


def stage_review(a):
    recs = latest(read_jsonl(os.path.join(STAGE, "judged.jsonl")))
    L = ["# Depth review sheet\n"]
    tot_e = tot_k = ok_rec = 0
    all_drops = []
    for (kind, slug), r in sorted(recs.items()):
        kept, drops = survivors(r)
        tot_e += len(r["entries"])
        tot_k += len(kept)
        ok_rec += len(kept) >= MIN_KEEP * len(r["entries"])
        all_drops += [(kind, slug, e, why) for e, why in drops]
    L.append("Records: %d, entries: %d, kept: %d (%.0f%%), records passing 60%% rule: %d\n" % (
        len(recs), tot_e, tot_k, 100.0 * tot_k / max(1, tot_e), ok_rec))
    rnd = random.Random(11)
    sample = rnd.sample(sorted(recs), min(a.sample, len(recs)))
    L.append("## Random sample (kept entries)\n")
    for key in sample:
        kept, _ = survivors(recs[key])
        L.append("### %s: %s" % key)
        for e in kept:
            L.append("- **%s** [%s] %s" % (e["heading"], e["basis"], e["text"]))
        L.append("")
    L.append("## All dropped entries (%d)\n" % len(all_drops))
    for kind, slug, e, why in all_drops:
        L.append("- `%s` **%s**: %s -> %s" % (slug[:55], e["heading"], e["text"][:140], why))
    open(os.path.join(STAGE, "REVIEW.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("kept %d/%d entries; %d/%d records pass; review -> data/depth_staging/REVIEW.md" % (tot_k, tot_e, ok_rec, len(recs)))
    reasons = {}
    for *_, why in all_drops:
        key = "judge-" + why.split(":")[1] if why.startswith("judge") else why.split(":")[0]
        reasons[key] = reasons.get(key, 0) + 1
    print("drop reasons:", json.dumps(reasons))


def stage_apply(a):
    recs = latest(read_jsonl(os.path.join(STAGE, "judged.jsonl")))
    bk = os.path.join(PIPE, "scratch", "data_backup_p2_%s" % time.strftime("%Y%m%d%H%M%S"))
    os.makedirs(bk)
    applied = skipped = 0
    for (kind, slug), r in sorted(recs.items()):
        if a.kind and kind != a.kind:
            continue
        kept, _ = survivors(r)
        if len(kept) < MIN_KEEP * len(r["entries"]) or not kept:
            skipped += 1
            continue
        path = os.path.join(DATA, "models" if kind == "model" else "items", slug + ".json")
        shutil.copy2(path, os.path.join(bk, os.path.basename(path)))
        d = json.load(open(path, encoding="utf-8"))
        d["depth"] = {"entries": kept, "meta": {
            "writer": WRITER, "judge": JUDGE, "prompt_version": PROMPT_VERSION, "input_hash": r["input_hash"],
            "generated_at": time.strftime("%Y-%m-%d")}}
        json.dump(d, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        applied += 1
    print("applied %d, skipped %d (below 60%% kept). backup: %s" % (applied, skipped, bk))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["gen", "judge", "review", "apply"])
    ap.add_argument("--kind", choices=["model", "item"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--sample", type=int, default=12)
    a = ap.parse_args()
    {"gen": stage_gen, "judge": stage_judge, "review": stage_review, "apply": stage_apply}[a.stage](a)
