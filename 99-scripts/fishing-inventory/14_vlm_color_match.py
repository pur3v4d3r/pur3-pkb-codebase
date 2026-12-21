#!/usr/bin/env python
"""Propose official colorway names for unconfirmed items by comparing the owner's photo with the
model's reference colors (data/swatches) using a local vision model, then cross-checking against the
session-4 agent candidates.

Stages:  match [--limit N]   -> data/color_match/results.jsonl   (resumable)
         report              -> data/color_match/SUMMARY.md + review sheets
         apply  [--tier A]   -> writes accepted names into data/items/*.json (backup first)

Tier A = two shuffled forced-choice runs agree on the same color AND it is one of the agent's candidate names.
Tier B = runs agree but agent had no matching candidate (NOT applied; listed for review).
Never applies anything else. ASCII-only prints.
"""
import argparse
import base64
import glob
import io
import json
import os
import random
import re
import shutil
import sys
import time
import urllib.request

from PIL import Image, ImageDraw, ImageFont

PIPE = r"D:\01-projects\fishing-inventory\pipeline"
VAULT = r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory"
SW = os.path.join(PIPE, "data", "swatches")
OUT = os.path.join(PIPE, "data", "color_match")
MODEL = "qwen3.6:27b"
CHUNK = 12
CELL = 240


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def font(sz):
    for f in ("arialbd.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except Exception:
            pass
    return ImageFont.load_default()


def sheet(entries):
    """entries: list of (label_number, image_path). Returns JPEG bytes of a numbered grid."""
    cols = 4 if len(entries) > 6 else 3
    rows = (len(entries) + cols - 1) // cols
    W = Image.new("RGB", (cols * CELL, rows * CELL), "white")
    dr = ImageDraw.Draw(W)
    for k, (num, p) in enumerate(entries):
        im = Image.open(p).convert("RGB")
        im.thumbnail((CELL - 8, CELL - 8))
        x, y = (k % cols) * CELL, (k // cols) * CELL
        W.paste(im, (x + (CELL - im.width) // 2, y + (CELL - im.height) // 2))
        dr.rectangle([x, y, x + 46, y + 40], fill="black")
        dr.text((x + 6, y + 2), str(num), fill="yellow", font=font(32))
    b = io.BytesIO()
    W.save(b, "JPEG", quality=88)
    return b.getvalue()


def lure_bytes(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((900, 600))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=90)
    return b.getvalue()


SCHEMA = {"type": "object", "properties": {"choice": {"type": "integer"}, "reason": {"type": "string"}},
          "required": ["choice", "reason"]}
PROMPT = (
    "Image 1 is a photo of a fishing lure I own. Image 2 is a numbered grid of reference photos of different "
    "factory colorways of the same lure model. Pick the number whose paint scheme is the SAME colorway as my lure: "
    "compare back color, side color, belly color, gill/throat color, eye, and markings (bars, spots, scales, stripes). "
    "Ignore photo lighting and angle. If no reference is clearly the same colorway, answer 0. "
    "Reply as JSON: {\"choice\": <number or 0>, \"reason\": <one short sentence naming the matching features>}."
)


def ask(lure_b, sheet_b):
    body = {"model": MODEL, "stream": False, "think": False, "format": SCHEMA,
            "options": {"temperature": 0.1, "seed": 7, "num_ctx": 8192, "num_predict": 300},
            "messages": [{"role": "user", "content": PROMPT,
                          "images": [base64.b64encode(lure_b).decode(), base64.b64encode(sheet_b).decode()]}]}
    req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(json.loads(r.read())["message"]["content"])


def pick(lure_b, colors, rnd):
    """Tournament: shuffled chunks of CHUNK, winners play off. colors: list of dict(name,path). Returns name or None."""
    pool = colors[:]
    rnd.shuffle(pool)
    rounds = 0
    while True:
        rounds += 1
        winners = []
        for i in range(0, len(pool), CHUNK):
            ch = pool[i:i + CHUNK]
            ans = ask(lure_b, sheet([(n + 1, c["path"]) for n, c in enumerate(ch)]))
            if 1 <= ans["choice"] <= len(ch):
                winners.append(ch[ans["choice"] - 1])
        if not winners:
            return None
        if len(pool) <= CHUNK or rounds >= 3:
            return winners[0]["name"] if len(winners) == 1 else (winners[0]["name"] if len(pool) <= CHUNK else None)
        pool = winners
        if len(pool) == 1:
            return pool[0]["name"]


def load_items():
    items = {}
    for f in glob.glob(os.path.join(PIPE, "data", "items", "*.json")):
        i = json.load(open(f, encoding="utf-8"))
        items[i["item_slug"]] = i
    return items


def agent_candidates():
    out = {}
    for f in glob.glob(os.path.join(PIPE, "data", "chart_verification", "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        for x in d["items"]:
            c = list(x.get("candidate_names", []))
            if x.get("proposed_color"):
                c.insert(0, x["proposed_color"])
            out[x["item_slug"]] = c
    return out


def stage_match(a):
    os.makedirs(OUT, exist_ok=True)
    rp = os.path.join(OUT, "results.jsonl")
    done = {json.loads(l)["item_slug"] for l in open(rp, encoding="utf-8")} if os.path.exists(rp) else set()
    items, cands = load_items(), agent_candidates()
    usable = set(json.load(open(os.path.join(SW, "_usable.json"))))
    todo = []
    for s, i in sorted(items.items()):
        if i["color_confirmed"] or s in done:
            continue
        idx = os.path.join(SW, i["model_slug"], "index.json")
        img = os.path.join(VAULT, "_attachments", "lures", i["images"]["actual"] or "")
        if i["model_slug"] in usable and os.path.exists(idx) and os.path.isfile(img):
            todo.append((s, i, idx, img))
    if a.limit:
        todo = todo[: a.limit]
    t0 = time.time()
    for n, (s, i, idx, img) in enumerate(todo, 1):
        meta = json.load(open(idx))
        colors = [{"name": c["name"], "path": os.path.join(SW, i["model_slug"], c["file"])} for c in meta["colors"]]
        lb = lure_bytes(img)
        runs = [pick(lb, colors, random.Random(1)), pick(lb, colors, random.Random(2))]
        ag = cands.get(s, [])
        agn = {norm(x) for x in ag}
        tier = "none"
        if runs[0] and runs[0] == runs[1]:
            tier = "A" if norm(runs[0]) in agn else "B"
        rec = {"item_slug": s, "model_slug": i["model_slug"], "runs": runs, "agent_candidates": ag, "tier": tier, "n_colors": len(colors)}
        open(rp, "a", encoding="utf-8").write(json.dumps(rec) + "\n")
        print("%d/%d %-8s %s -> %s | agent %s (%.0fs)" % (n, len(todo), tier, s[:48], runs, ag[:2], time.time() - t0))
        sys.stdout.flush()


def read_results():
    rp = os.path.join(OUT, "results.jsonl")
    return [json.loads(l) for l in open(rp, encoding="utf-8")] if os.path.exists(rp) else []


def stage_report(a):
    rs = read_results()
    from collections import Counter
    c = Counter(r["tier"] for r in rs)
    L = ["# Color match summary\n", "Tiers: %s\n" % dict(c)]
    L.append("## Tier B (VLM-only, not applied)\n")
    for r in rs:
        if r["tier"] == "B":
            L.append("- %s -> %s (agent: %s)" % (r["item_slug"], r["runs"][0], ", ".join(r["agent_candidates"]) or "none"))
    open(os.path.join(OUT, "SUMMARY.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    # spot-check mosaic for tier A: owner photo | matched reference
    items = load_items()
    A = [r for r in rs if r["tier"] == "A"]
    random.Random(4).shuffle(A)
    for k in range(0, min(len(A), a.sample), 8):
        batch = A[k:k + 8]
        W = Image.new("RGB", (4 * 330, ((len(batch) + 1) // 2) * 270), "white")
        d = ImageDraw.Draw(W)
        for n, r in enumerate(batch):
            i = items[r["item_slug"]]
            meta = json.load(open(os.path.join(SW, r["model_slug"], "index.json")))
            ref = next(c["file"] for c in meta["colors"] if c["name"] == r["runs"][0])
            x, y = (n % 2) * 660, (n // 2) * 270
            for j, p in enumerate((os.path.join(VAULT, "_attachments", "lures", i["images"]["actual"]), os.path.join(SW, r["model_slug"], ref))):
                im = Image.open(p).convert("RGB")
                im.thumbnail((320, 220))
                W.paste(im, (x + j * 330, y))
            d.text((x + 4, y + 226), "%d: %s" % (n + 1, r["runs"][0][:34]), fill="black", font=font(18))
            d.text((x + 4, y + 246), r["item_slug"][-46:], fill="gray", font=font(14))
        W.save(os.path.join(OUT, "spotcheck_%02d.jpg" % (k // 8 + 1)), quality=88)
    print("tiers", dict(c), "-> data/color_match/SUMMARY.md + spotcheck_*.jpg")


def stage_apply(a):
    rs = [r for r in read_results() if r["tier"] in a.tier.split(",")]
    rej = set(a.reject.split(",")) if a.reject else set()
    bk = os.path.join(PIPE, "scratch", "items_backup_colormatch_%s" % time.strftime("%Y%m%d%H%M%S"))
    os.makedirs(bk)
    n = 0
    for r in rs:
        if r["item_slug"] in rej:
            continue
        p = os.path.join(PIPE, "data", "items", r["item_slug"] + ".json")
        shutil.copy2(p, bk)
        i = json.load(open(p, encoding="utf-8"))
        old = i["color"]
        i["color_description"] = i.get("color_description") or old
        i["color"] = r["runs"][0]
        i["color_confirmed"] = True
        reasons = [x for x in i.get("review_reasons", []) if "color-name-unconfirmed" not in x and "color candidates" not in x]
        reasons.append("color name chart-matched (session-4 agent candidate + local vision model agreement); not human-verified")
        i["review_reasons"] = reasons
        i.setdefault("provenance", {})["color_match"] = {"method": "agent-candidate + %s two-run agreement" % MODEL,
                                                           "previous_placeholder": old, "date": time.strftime("%Y-%m-%d")}
        json.dump(i, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        n += 1
    print("applied %d items; backup %s" % (n, bk))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["match", "report", "apply"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--sample", type=int, default=24)
    ap.add_argument("--tier", default="A")
    ap.add_argument("--reject", default="")
    a = ap.parse_args()
    {"match": stage_match, "report": stage_report, "apply": stage_apply}[a.stage](a)
