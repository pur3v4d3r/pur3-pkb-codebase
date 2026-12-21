#!/usr/bin/env python
"""Judge v2: deterministic angling-logic rubric over AI-DEPTH entries (models + items).

Phase 2's judge checked grounding, not angling physics. This scans for known-bad patterns.
Default = report only (data/judge_v2_report.json). --apply drops flagged depth entries
(backup first: scratch/judge_v2_backup_<stamp>). Item depth lives in data/items (carried across merges by 02_merge_items.py);
run 02_merge_items.py afterwards so data/items is rebuilt (it carries depth across).
ASCII-only output (Windows cp1252).
"""
import argparse, glob, json, re, shutil, sys, time
from pathlib import Path

PIPE = Path(r"D:/01-projects/fishing-inventory/pipeline")
DATA = PIPE / "data"

def sents(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]

RULES = []
REPORT_ONLY = {'template-phrase-larger-shad'}
def rule(name):
    def deco(f):
        RULES.append((name, f)); return f
    return deco

NEG = re.compile(r"\b(do not|don't|never|avoid|without|stop)\b", re.I)
BILL_MOD = re.compile(r"\b(trim|trimm\w*|cut|cutting|shorten\w*|sand\w*|file|filing|snip\w*)\b[^.]{0,30}\b(bill|lip)\b", re.I)
@rule("bill-lip-modification")
def r_bill(ctx, s):
    return bool(BILL_MOD.search(s)) and not NEG.search(s)

SHAD_WORD = re.compile(r"\b(shad|baitfish|herring|minnow|shiner|bluegill)\b", re.I)
CRAW_WORD = re.compile(r"\b(craw\w*|crayfish|crustacean\w*)\b", re.I)
@rule("craw-finish-belly-claimed-as-baitfish")
def r_forage(ctx, s):
    # craw-family finish: sentence says the red/orange/belly part imitates shad/bluegill, with no craw mention
    if ctx["kind"] != "item" or ctx["color_family"] != "craw-red":
        return False
    return bool(SHAD_WORD.search(s) and re.search(r"\b(belly|underside|red|orange|burgundy)\b", s, re.I) and not CRAW_WORD.search(s)
                and re.search(r"mimic|resembl|suggest|imitat|look", s, re.I))

@rule("template-phrase-larger-shad")  # report-only (not dropped): repeated KVD 2.5 template wording
def r_larger_shad(ctx, s):
    return bool(re.search(r"\blarger shad\b", s, re.I))
r_larger_shad.report_only = True

@rule("depth-claim-on-topwater")
def r_depth_nd(ctx, s):
    if ctx["category"] != "topwater":
        return False
    return bool(re.search(r"\b(dive depth|bill digs|dig(s|ging)? (down|deep)|feet deep|ft deep|dives? to \d+|runs? \d+)\b", s, re.I))

@rule("lure-suspend-claim-wrong-buoyancy")
def r_suspend(ctx, s):
    b = ctx.get("buoyancy")
    return (ctx["kind"] == "model" and b in ("floating", "sinking") and ctx["subcategory"] != "jerkbait"
            and bool(re.search(r"\b(it|bait|lure|crankbait)\s+suspends?\b|hangs? neutral|neutral buoyan", s, re.I)))

@rule("float-up-on-sinking-lipless")
def r_floatup(ctx, s):
    return ctx["category"] == "lipless-crankbait" and bool(re.search(r"float(s|ing)? (back )?up|rises? (back )?(up|to the surface)", s, re.I))

@rule("rattle-claim-on-silent-bait")
def r_sound(ctx, s):
    return ctx.get("sound") == "silent" and bool(re.search(r"\b(visible (internal )?rattle|rattle chambers?|internal rattle|tungsten balls?)\b", s, re.I)) and not NEG.search(s)

@rule("specific-number-unsourced")
def r_num(ctx, s):
    return ctx["basis"] == "general-practice" and bool(re.search(r"\b\d+(\.\d+)?\s?(ft|feet|oz|ounces|inch(es)?|in\b|mph|degrees|f\b)", s, re.I))

def load_models():
    out = {}
    for f in glob.glob(str(DATA / "models" / "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        out[d["model_slug"]] = (Path(f), d)
    return out

def sval(sp, k):
    v = sp.get(k)
    return v.get("value") if isinstance(v, dict) else v

def scan():
    models = load_models()
    hits = []
    for slug, (p, m) in models.items():
        for i, e in enumerate((m.get("depth") or {}).get("entries", [])):
            ctx = {"kind": "model", "category": m["category"], "subcategory": m.get("subcategory"),
                   "buoyancy": sval(m["specs"], "buoyancy"), "sound": sval(m["specs"], "sound_profile"),
                   "color_description": "", "color_family": "", "basis": e.get("basis")}
            for s in sents(e["text"]):
                for name, f in RULES:
                    if f(ctx, s):
                        hits.append({"file": str(p), "kind": "model", "slug": slug, "entry": i, "heading": e["heading"], "rule": name, "sentence": s})
    for f in sorted(glob.glob(str(DATA / "items" / "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        m = models.get(d["model_slug"], (None, None))[1]
        if not m:
            continue
        for i, e in enumerate((d.get("depth") or {}).get("entries", [])):
            ctx = {"kind": "item", "category": m["category"], "subcategory": m.get("subcategory"),
                   "buoyancy": sval(m["specs"], "buoyancy"), "sound": sval(m["specs"], "sound_profile"),
                   "color_description": d.get("color_description", ""), "color_family": d.get("color_family", ""), "basis": e.get("basis")}
            for s in sents(e["text"]):
                for name, fn in RULES:
                    if fn(ctx, s):
                        hits.append({"file": f, "kind": "item", "slug": d["item_slug"], "entry": i, "heading": e["heading"], "rule": name, "sentence": s})
    return hits

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="drop flagged depth entries (backup first)")
    a = ap.parse_args()
    hits = scan()
    by = {}
    for h in hits:
        by.setdefault(h["rule"], []).append(h)
    (DATA / "judge_v2_report.json").write_text(json.dumps(hits, indent=1), encoding="utf-8")
    print("hits %d" % len(hits))
    for r, hs in sorted(by.items(), key=lambda x: -len(x[1])):
        print("  %-34s %d  e.g. %s" % (r, len(hs), hs[0]["slug"]))
    if not a.apply:
        return
    stamp = time.strftime("%Y%m%d%H%M%S")
    bk = PIPE / "scratch" / ("judge_v2_backup_" + stamp)
    files = sorted({h["file"] for h in hits})
    for f in files:
        dst = bk / Path(f).relative_to(DATA)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dst)
    drop = {}
    for h in hits:
        if h['rule'] in REPORT_ONLY:
            continue
        drop.setdefault(h["file"], set()).add(h["entry"])
    for f, idx in drop.items():
        d = json.load(open(f, encoding="utf-8"))
        d["depth"]["entries"] = [e for i, e in enumerate(d["depth"]["entries"]) if i not in idx]
        d["depth"].setdefault("meta", {})["judge_v2"] = "dropped %d" % len(idx)
        Path(f).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("dropped entries in %d files; backup %s" % (len(drop), bk))

if __name__ == "__main__":
    sys.exit(main())
