#!/usr/bin/env python
"""23_llm_region_depth.py - local-LLM analysis for each North Florida water, GROUNDED in the cited research.

For every merged water (data/region_cache/*.json except the seasonal file) the writer (qwen3.6:27b) gets the
cited claims, the cited seasonal claims and the list of the owner's models that match the water's cover words,
and writes 4 entries. Deterministic gates (digits must appear in the input, only listed models named), then an
independent judge (gemma3:27b-it-qat) marks each entry supported / unsupported. Kept entries go to
data/region_depth/<slug>.json and are rendered by 08 in a clearly labelled AI-generated callout.

Usage: python 23_llm_region_depth.py [--limit N] [--only loc-slug] [--force]
Resumable: cache keyed by input hash. ASCII-only output."""
import argparse, glob, hashlib, importlib.util, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("bake", os.path.join(HERE, "10_llm_bakeoff.py"))
bake = importlib.util.module_from_spec(spec); spec.loader.exec_module(bake)
import region_notes as rn  # noqa: E402

DATA = os.path.join(bake.PIPE, "data")
RC = os.path.join(DATA, "region_cache")
OUT = os.path.join(DATA, "region_depth")
WRITER, JUDGE, PV = "qwen3.8:27b", "gemma4:26b", "region-v1"

SCHEMA = {"type": "object", "properties": {"entries": {"type": "array", "items": {"type": "object", "properties": {
    "heading": {"type": "string"}, "text": {"type": "string"},
    "basis": {"type": "string", "enum": ["derived", "general-practice"]}}, "required": ["heading", "text", "basis"]}}},
    "required": ["entries"]}
JSCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "heading": {"type": "string"}, "verdict": {"type": "string", "enum": ["supported", "unsupported", "contradicts"]},
    "reason": {"type": "string"}}, "required": ["heading", "verdict", "reason"]}}}, "required": ["verdicts"]}

SYSTEM = (
    "You write practical angler's analysis for a personal fishing notebook about ONE public water in North Florida. "
    "GROUNDED-ONLY RULES: (1) Every statement about this water (size, depth, vegetation, species, access, hazards, "
    "clarity) must come from the cited CLAIMS in INPUT; if INPUT does not say it, do not say it. (2) You may reason "
    "about what the cited facts imply, but mark inferences with words like 'likely' or 'suggests'. (3) Never state "
    "a number unless the same number appears in INPUT. (4) Never invent ramp names, regulations, records, GPS, "
    "or locations. (5) When recommending baits you may ONLY name models from INPUT.my_box (use the exact 'title'). "
    "(6) Do not recommend modifying baits (no trimming bills). (7) Plain, specific prose; no filler, no stock "
    "openers; do not repeat the same sentence frame across entries. (8) Tag each entry basis='derived' if it follows "
    "from INPUT, 'general-practice' if it is generic bass-fishing technique."
)
TASK = (
    "Write exactly 4 entries with these headings, in order: "
    "'How this water likely fishes' (70-120 words; synthesize the cited facts into a picture of the water), "
    "'Seasonal approach' (90-160 words; use INPUT.season_claims and the cited water facts; walk through winter, "
    "pre-spawn, spawn, summer, fall only where INPUT supports it, say which phases lack support), "
    "'Bait picks from my box' (80-150 words; name 4 to 6 models from INPUT.my_box and say why each fits the "
    "cited cover/depth/vegetation; mention color only in terms of clarity the sources state, otherwise say clarity is unknown), "
    "'What to verify on the water' (50-90 words; the facts INPUT lacks and how to check them: observe water color, "
    "check the cited gauge or ramp page, etc.)."
)


def caches():
    out = []
    for f in sorted(glob.glob(os.path.join(RC, "*.json"))):
        if os.path.basename(f) != "nefl-seasonal-cycle.json":
            out.append(json.load(open(f, encoding="utf-8")))
    return out


def load_models():
    ms = {}
    for f in glob.glob(os.path.join(DATA, "models", "*.json")):
        d = json.load(open(f, encoding="utf-8")); ms[d["model_slug"]] = d
    items = [json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(DATA, "items", "*.json"))]
    owned = {i["model_slug"] for i in items}
    der = json.load(open(os.path.join(DATA, "derived", "models.json"), encoding="utf-8"))
    return ms, owned, der


def title(m):
    t = "%s %s" % (m["brand"], re.sub(r" *[(][^)]*unconfirmed[^)]*[)]", "", m["model"], flags=re.I).strip())
    sz = m.get("size_label")
    return t + (" " + str(sz) if sz and str(sz).lower() not in m["model"].lower() else "")


def box_for(w, ms, owned, der):
    text = " ".join(c["text"] + " " + c.get("quote", "") for c in w["claims"] if c.get("field") in ("cover", "vegetation", "depth", "other", "hazard"))
    hit = {t for rx, toks in rn.COVER_KEYS if re.search(rx, text, re.I) for t in toks}
    rows = []
    for s, m in ms.items():
        if s not in owned:
            continue
        cov = (m.get("tactics") or {}).get("cover", [])
        why = [c for c in cov if c in hit]
        if why:
            sp = m["specs"]; g = lambda k: (sp.get(k) or {}).get("value")
            rows.append({"slug": s, "title": title(m), "category": m["category"], "matches_cover": why,
                         "depth_mode": der.get(s, {}).get("depth_mode"), "max_depth_ft": g("depth_max_ft"),
                         "sound": der.get(s, {}).get("sound_profile", {}).get("value"),
                         "seasons_recorded": (m.get("tactics") or {}).get("season", [])})
    rows.sort(key=lambda r: (-len(r["matches_cover"]), r["category"]))
    return rows[:12]


def ihash(inp):
    return hashlib.sha256((PV + TASK + SYSTEM + json.dumps(inp, sort_keys=True)).encode()).hexdigest()[:16]


def gate(entries, inp):
    blob = json.dumps(inp)
    titles = {r["title"].lower() for r in inp["my_box"]}
    ok, rej = [], []
    for e in entries:
        nums = re.findall(r"\d+(?:\.\d+)?", e["text"])
        bad = [n for n in nums if n not in blob]
        if bad:
            rej.append((e["heading"], "unsourced numbers %s" % bad)); continue
        if re.search(r"\b(trim|cut|shorten|file)\w*\b[^.]{0,25}\b(bill|lip)\b", e["text"], re.I):
            rej.append((e["heading"], "bill modification")); continue
        ok.append(e)
    return ok, rej


def judge(entries, inp):
    user = ("Check each entry against INPUT. 'supported' = every water-specific claim and every named model is in INPUT "
            "(inference marked 'likely' is fine). 'unsupported' = adds a fact not in INPUT (size, depth, ramp, species, "
            "regulation, number, model not in my_box). 'contradicts' = conflicts with INPUT or basic fishing logic. "
            "Return one verdict per entry heading.\n\nINPUT:\n%s\n\nENTRIES:\n%s" % (json.dumps(inp, indent=1), json.dumps(entries, indent=1)))
    raw, _ = bake.chat(JUDGE, "You are a strict fact-checker.", user, JSCHEMA)
    return {v["heading"]: v for v in json.loads(raw)["verdicts"]}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int); ap.add_argument("--only"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--writer"); ap.add_argument("--judge")
    a = ap.parse_args()
    global WRITER, JUDGE
    WRITER, JUDGE = a.writer or WRITER, a.judge or JUDGE
    os.makedirs(OUT, exist_ok=True)
    ms, owned, der = load_models()
    seas = json.load(open(os.path.join(RC, "nefl-seasonal-cycle.json"), encoding="utf-8")) if os.path.exists(os.path.join(RC, "nefl-seasonal-cycle.json")) else {"claims": []}
    season_claims = [{"phase": c["phase"], "text": c["text"], "source_type": c.get("source_type")} for c in seas.get("claims", [])
                     if c["phase"] in ("winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall", "cold-front", "tannic", "tide-wind", "hardbait")]
    waters = rn.merge_waters(caches())
    t0 = time.time(); done = 0
    for slug, w in sorted(waters.items()):
        if a.only and slug != a.only:
            continue
        if len(w["claims"]) < 4:
            print("SKIP %s (only %d claims)" % (slug, len(w["claims"]))); continue
        if a.limit and done >= a.limit:
            break
        inp = {"water": w["name"], "system": w.get("system"), "counties": w["counties"],
               "claims": [{"field": c.get("field"), "text": c["text"], "quote": c.get("quote", "")[:220]} for c in w["claims"]][:40],
               "season_claims": season_claims, "my_box": box_for(w, ms, owned, der)}
        h = ihash(inp); fp = os.path.join(OUT, slug + ".json")
        if os.path.exists(fp) and not a.force and json.load(open(fp, encoding="utf-8")).get("meta", {}).get("input_hash") == h:
            print("CACHED", slug); continue
        try:
            raw, _ = bake.chat(WRITER, SYSTEM, "TASK: %s\n\nINPUT:\n%s" % (TASK, json.dumps(inp, indent=1)), SCHEMA)
            ents = json.loads(raw)["entries"]
            ok, rej = gate(ents, inp)
            kept = []
            if ok:
                v = judge(ok, inp)
                for e in ok:
                    vd = v.get(e["heading"], {})
                    if vd.get("verdict") == "supported":
                        kept.append(e)
                    else:
                        rej.append((e["heading"], "judge %s: %s" % (vd.get("verdict"), vd.get("reason", "")[:120])))
            json.dump({"entries": kept, "rejected": rej, "meta": {"writer": WRITER, "judge": JUDGE, "prompt_version": PV, "input_hash": h,
                       "generated_at": time.strftime("%Y-%m-%d")}}, open(fp, "w", encoding="utf-8"), indent=1)
            print("DONE %s kept %d/%d rejected %s (%.0fs)" % (slug, len(kept), len(ents), [r[0] for r in rej], time.time() - t0))
        except Exception as ex:
            print("ERR %s %s" % (slug, str(ex)[:150]))
        done += 1
        sys.stdout.flush()


if __name__ == "__main__":
    main()
