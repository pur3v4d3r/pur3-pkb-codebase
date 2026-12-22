#!/usr/bin/env python3
"""31_merge_techniques.py - Phase 4 P4-3c: merge data/technique_cache/<slug>.json into data/techniques/<slug>.json.
Only claims with verified == 'yes' (30_verify_quotes.py) are kept; unverified/unfetchable claims are dropped (never rewritten)
and counted in 'unfound'. Conditions values are kept only when >= 2 verified conditions_claims exist. Sources are limited to URLs
with a surviving claim. Status becomes 'researched' when summary + >=3 claims + sources survive, else stays 'planned'.
Never touches status 'deepened'. Re-runnable (rebuilds from cache). ASCII-only prints."""
import json
from pathlib import Path

P = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
LISTS = ["rigging", "gear", "retrieve", "mistakes", "north_florida"]
KEEP = ("field", "text", "quote", "url", "value", "unit", "note")


def rd(p):
    b = p.read_bytes()
    try:
        return b.decode("utf8")
    except UnicodeDecodeError:
        return b.decode("cp1252", "replace")  # some agents saved cp1252; rewritten as utf8 by the caller


def main():
    tax = {t["slug"] for t in json.loads((P / "techniques" / "_taxonomy.json").read_text(encoding="utf8"))["techniques"]}
    groups = {}
    for c in sorted((P / "technique_cache").glob("*.json")):
        if not c.stem.startswith("_"):
            groups.setdefault(c.stem.split("__")[0], []).append(c)
    for s, files in groups.items():
        if s not in tax:
            continue
        parts = [json.loads(rd(f)) for f in files]
        src = {}
        for k in LISTS + ["conditions_claims", "sources", "unfound"]:
            seen, out = set(), []
            for pt in parts:
                for x in pt.get(k, []):
                    key = (x.get("quote") or x.get("url") or json.dumps(x)) if isinstance(x, dict) else x
                    if key not in seen:
                        seen.add(key); out.append(x)
            src[k] = out
        for k in ("summary", "notes"):
            src[k] = " | ".join(pt.get(k, "") for pt in parts if pt.get(k))[:1500] if k == "notes" else next((pt[k] for pt in parts if pt.get(k)), "")
        best = max(parts, key=lambda pt: sum(1 for c_ in pt.get("conditions_claims", []) if c_.get("verified") == "yes"))
        for k in ("conditions", "cover", "forage", "target_species", "aliases", "related_techniques"):
            vals = [pt.get(k) for pt in parts if pt.get(k)]
            src[k] = best.get(k) or (vals[0] if vals else ([] if k != "conditions" else {}))
        if best.get("conditions") != parts[0].get("conditions"):
            pass
        tp = P / "techniques" / f"{s}.json"
        rec = json.loads(tp.read_text(encoding="utf8"))
        if rec.get("status") == "deepened":
            continue
        dropped, urls = 0, set()
        for k in LISTS + ["conditions_claims"]:
            keep = []
            for cl in src.get(k, []):
                if cl.get("verified") == "yes":
                    keep.append({**{x: cl.get(x) for x in KEEP}, "basis": "cited"})
                    urls.add(cl["url"])
                else:
                    dropped += 1
            rec[k] = keep
        cond = src.get("conditions", {}) if len(rec["conditions_claims"]) >= 2 else {}
        rec["conditions"] = cond
        rec["cover"] = src.get("cover", []) if len(rec["conditions_claims"]) >= 2 else []
        rec["forage"] = src.get("forage", [])
        rec["target_species"] = src.get("target_species", [])
        rec["aliases"] = src.get("aliases", [])
        rec["related_techniques"] = [x for x in src.get("related_techniques", []) if x in tax and x != s]
        rec["summary"] = src.get("summary", "")
        rec["sources"] = [x for x in src.get("sources", []) if x.get("url") in urls]
        rec["unfound"] = src.get("unfound", []) + ([f"{dropped} claims dropped: quote not verified verbatim or page not fetchable"] if dropped else [])
        rec["research_notes"] = src.get("notes", "")
        n = sum(len(rec[k]) for k in LISTS)
        rec["status"] = "researched" if (rec["summary"] and n >= 3 and rec["sources"]) else "planned"
        tp.write_text(json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf8")
        print(s, rec["status"], "claims", n, "cond", len(rec["conditions_claims"]), "sources", len(rec["sources"]), "dropped", dropped)


main()
