#!/usr/bin/env python
"""Phase 3 derived fields (deterministic, no LLM). Writes data/derived/{models,items}.json and
data/derived/consolidation_queue.md. Nothing in data/models or data/items is modified here.

Rules documented inline. All regional ratings are basis=general-practice (rule-derived, reviewable),
never per-bait LLM guesses. Sourced spec research (data/spec_research_p3/*.json, quote+url) is merged
as the ONLY source for buoyancy/sound/depth beyond what the model JSON already cites.
ASCII-only output.
"""
import glob, json, re, sys
from pathlib import Path

DATA = Path(r"D:/01-projects/fishing-inventory/pipeline/data")
OUT = DATA / "derived"

def sval(sp, k):
    v = sp.get(k)
    return v.get("value") if isinstance(v, dict) else v

# ---- depth_mode (deterministic from category + sourced buoyancy) ----
def depth_mode(m, buoy, dmax):
    cat, sub = m["category"], m.get("subcategory")
    if cat == "topwater":
        return "surface", "category rule: topwater runs at the surface"
    if cat == "lipless-crankbait":
        return "variable-countdown", "category rule: lipless baits have no lip; depth set by count-down and retrieve"
    if buoy == "suspending" and cat == "jerkbait":
        return "suspending-fixed", "sourced buoyancy suspending; jerkbait"
    if dmax is not None:
        return "fixed-dive", "sourced max depth present"
    return "unknown", "no cited depth"

# ---- color_family rating by water type for NE Florida (general practice) ----
# 3 = strong, 2 = good, 1 = situational, 0 = weak.  Tannic = tea-stained blackwater, low visibility, bright-day contrast matters.
CF = {
    #                 tannic stained clear
    "black-blue":        (3, 3, 1),
    "chartreuse-bright": (3, 3, 1),
    "craw-red":          (3, 3, 2),
    "perch-firetiger":   (3, 3, 1),
    "bluegill-green":    (2, 2, 3),
    "shad-natural":      (2, 2, 3),
    "bone-white":        (2, 2, 3),
    "chrome-flash":      (1, 2, 3),
    "translucent-ghost": (1, 1, 3),
    "custom-specialty":  (2, 2, 2),
}
LBL = {3: "strong", 2: "good", 1: "situational", 0: "weak"}

def model_regional(m, buoy, snd, dmax, mode):
    """Model-level fit for three water types. Score 0-3 from bait traits (not color)."""
    reasons, t, s, c = [], 2, 2, 2
    noisy = snd in ("rattle", "loud-rattle", "faint-rattle", "knocker", "chug", "pop") or (m["category"] == "topwater")
    if snd == "silent":
        t -= 1; reasons.append("silent: less sound to draw fish in tannic water")
    if noisy and m["category"] != "topwater":
        t += 1; reasons.append("rattle/sound helps in low visibility")
    if m["category"] == "topwater":
        t += 1; reasons.append("surface strike silhouette and noise work in dark water")
        c += 0
    if mode == "fixed-dive" and dmax is not None and dmax >= 10:
        t -= 1; reasons.append("dives %s ft: most North Florida tannic grass/river edges are shallower" % dmax)
    if mode == "fixed-dive" and dmax is not None and dmax <= 6:
        s += 0; reasons.append("shallow diver: fits grass lines and wood")
    if m["category"] == "jerkbait":
        c += 1; reasons.append("jerkbait: strongest in clear-to-lightly-stained water")
        t -= 1
    clamp = lambda v: max(0, min(3, v))
    return {"tannic": clamp(t), "stained": clamp(s), "clear": clamp(c)}, reasons

def display_title(i):
    col = i["color"]
    conf = i.get("color_confirmed")
    if col.lower().startswith("unconfirmed"):
        col = re.sub(r"^unconfirmed\W*", "", col, flags=re.I).strip()
        conf = False
    col = col[:48].rstrip(" ,;-")
    return "%s [%s]" % (col, "confirmed" if conf else "unconfirmed")

def load_research():
    out = {}
    for f in glob.glob(str(DATA / "spec_research_p3" / "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
            out[d["model_slug"]] = d
        except Exception as e:  # keep going, report
            print("bad research file", f, e)
    return out

def main():
    OUT.mkdir(exist_ok=True)
    models = {}
    for f in glob.glob(str(DATA / "models" / "*.json")):
        d = json.load(open(f, encoding="utf-8")); models[d["model_slug"]] = d
    research = load_research()
    dm = {}
    for slug, m in models.items():
        sp = m["specs"]; r = research.get(slug, {})
        def pick(k):
            v = sval(sp, k)
            if v is not None:
                return v, "model-json", None
            rv = r.get(k)
            if rv and rv.get("value") and rv.get("quote") and rv.get("url"):
                return rv["value"], "sourced-p3", rv["url"]
            return None, None, None
        buoy, bb, bu = pick("buoyancy")
        snd, sb, su = pick("sound_profile")
        dmax = sval(sp, "depth_max_ft")
        rd = r.get("depth")
        if dmax is None and rd and rd.get("max_ft") is not None and rd.get("quote") and rd.get("url"):
            dmax = rd["max_ft"]
        mode, why = depth_mode(m, buoy, dmax)
        fit, reasons = model_regional(m, buoy, snd, dmax, mode)
        dm[slug] = {
            "depth_mode": mode, "depth_mode_basis": why,
            "buoyancy": {"value": buoy or "unknown", "basis": bb or "unknown", "url": bu},
            "sound_profile": {"value": snd or "unknown", "basis": sb or "unknown", "url": su},
            "regional_fit_nefl": {"scores": fit, "labels": {k: LBL[v] for k, v in fit.items()},
                                  "reasons": reasons, "basis": "general-practice (rule-derived, reviewable)"},
        }
    items = {}
    for f in glob.glob(str(DATA / "items" / "*.json")):
        d = json.load(open(f, encoding="utf-8")); items[d["item_slug"]] = d
    di = {}
    for slug, i in items.items():
        cf = CF.get(i["color_family"], (2, 2, 2))
        mf = dm[i["model_slug"]]["regional_fit_nefl"]["scores"]
        # item fit = average of color rating and model rating, rounded down toward situational
        fit = {w: int((cf[k] + mf[w]) // 2) for k, w in enumerate(("tannic", "stained", "clear"))}
        di[slug] = {"display_title": display_title(i), "color_rating": dict(zip(("tannic", "stained", "clear"), cf)),
                    "regional_fit_nefl": {"scores": fit, "labels": {k: LBL[v] for k, v in fit.items()},
                                          "basis": "general-practice (model traits + color family)"}}
    # ---- consolidation queue (never auto-merge) ----
    pairs = {}
    for slug, i in items.items():
        for s in i.get("similar", []):
            o = items.get(s["slug"])
            if not o or o["model_slug"] != i["model_slug"] or s["score"] < 0.93 or o["color_family"] != i["color_family"]:
                continue
            key = tuple(sorted((slug, s["slug"])))
            pairs[key] = s["score"]
    same_name = {}
    for slug, i in items.items():
        if i.get("color_confirmed"):
            same_name.setdefault((i["model_slug"], i["color"].lower()), []).append(slug)
    lines = ["# Consolidation queue (generated, review only - nothing auto-merged)", "",
             "Reply format: `merge <slugA> + <slugB>` or `keep both`.", "",
             "## A. Same model, same confirmed color name, different slugs", ""]
    a = [(k, v) for k, v in same_name.items() if len(v) > 1]
    for (m, c), v in sorted(a):
        lines.append("- %s | %s: %s" % (m, c, " ; ".join(v)))
    if not a:
        lines.append("- none")
    lines += ["", "## B. Same model + color family, embedding cosine >= 0.93", ""]
    for (x, y), sc in sorted(pairs.items(), key=lambda t: -t[1]):
        lines.append("- %.3f | qty %d+%d | %s  <->  %s" % (sc, items[x]["quantity"], items[y]["quantity"], x, y))
    (OUT / "consolidation_queue.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "models.json").write_text(json.dumps(dm, indent=1), encoding="utf-8")
    (OUT / "items.json").write_text(json.dumps(di, indent=1), encoding="utf-8")
    from collections import Counter
    print("models %d items %d research files %d" % (len(dm), len(di), len(research)))
    print("depth_mode", dict(Counter(v["depth_mode"] for v in dm.values())))
    print("buoyancy unknown", sum(1 for v in dm.values() if v["buoyancy"]["value"] == "unknown"),
          "sound unknown", sum(1 for v in dm.values() if v["sound_profile"]["value"] == "unknown"))
    print("queue A %d, B %d" % (len(a), len(pairs)))

if __name__ == "__main__":
    sys.exit(main())
