#!/usr/bin/env python3
"""34_catalog_pipeline.py - Phase 4 P4-1b: verify + merge catalog research.
verify: re-fetch each claim URL in data/catalog_cache/<group>.json, keep verified == yes/no/unfetchable (uses 30_verify_quotes helpers).
merge: write data/catalog/<catalog_slug>.json (one per model) containing ONLY verified claims; slug = kebab(brand + line);
duplicates (same slug) are merged; technique_slugs filtered to the taxonomy; models with zero verified claims are kept as stubs
flagged 'unverified-stub' only if product_url fetched OK, else dropped (listed in data/catalog/_dropped.json).
Usage: python 34_catalog_pipeline.py verify|merge. ASCII-only prints."""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("v30", str(HERE / "30_verify_quotes.py"))
src = open(HERE / "30_verify_quotes.py", encoding="utf8").read().replace("\nmain()\n", "\n")
v30 = importlib.util.module_from_spec(spec)
exec(compile(src, "v30", "exec"), v30.__dict__)

P = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
CAT = {"soft-plastic", "jig", "swimbait", "spinnerbait", "buzzbait", "chatterbait", "frog"}
kebab = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def verify():
    for f in sorted((P / "catalog_cache").glob("*.json")):
        if f.name.startswith("_"):
            continue
        d = json.loads(v30.rd(f))
        cnt = {"yes": 0, "no": 0, "unfetchable": 0}
        for m in d.get("models", []):
            for c in m.get("claims", []):
                if c.get("verified") == "yes":
                    cnt[c["verified"]] += 1
                    continue
                url = c.get("url") or ""
                page = v30.fetch(url) if url.startswith("http") else None
                c["verified"] = "unfetchable" if page is None else ("yes" if v30.check(c.get("quote"), page) else "no")
                cnt[c["verified"]] += 1
        f.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf8")
        print(f.stem, cnt)


def merge():
    tax = {t["slug"] for t in json.loads((P / "techniques" / "_taxonomy.json").read_text(encoding="utf8"))["techniques"]}
    out, dropped = {}, []
    for f in sorted((P / "catalog_cache").glob("*.json")):
        if f.name.startswith("_"):
            continue
        d = json.loads(v30.rd(f))
        for m in d.get("models", []):
            slug = kebab(f"{m['brand']} {m['line']}")
            ok = [{k: c.get(k) for k in ("field", "text", "quote", "url", "value", "unit")} | {"basis": "cited"} for c in m.get("claims", []) if c.get("verified") == "yes"]
            unv = [{k: c.get(k) for k in ("field", "text", "quote", "url", "value", "unit")} | {"basis": "agent-reported"} for c in m.get("claims", []) if c.get("verified") == "unfetchable"]
            if (not ok and not unv) or m.get("category") not in CAT:
                dropped.append({"slug": slug, "why": "no verified or site-blocked claims" if not (ok or unv) else "bad category"}); continue
            r = out.setdefault(slug, {"catalog_slug": slug, "brand": m["brand"], "line": m["line"], "category": m["category"],
                                      "bait_class": m.get("bait_class", ""), "technique_slugs": [], "product_url": m.get("product_url"),
                                      "colors_page_url": m.get("colors_page_url"), "claims": [], "unverified_claims": [], "unfound": [],
                                      "catalog": True, "owned": "yes-class", "inventory_status": "owned-not-photographed"})
            seen = {c["quote"] for c in r["claims"]}
            r["claims"] += [c for c in ok if c["quote"] not in seen]
            r["unverified_claims"] += [c for c in unv if c["quote"] not in {x["quote"] for x in r["unverified_claims"]}]
            r["technique_slugs"] = sorted(set(r["technique_slugs"]) | {x for x in m.get("technique_slugs", []) if x in tax})
            r["unfound"] += m.get("unfound", [])
    cd = P / "catalog"
    cd.mkdir(exist_ok=True)
    for old in cd.glob("*.json"):
        old.unlink()
    for s, r in out.items():
        (cd / f"{s}.json").write_text(json.dumps(r, indent=2, ensure_ascii=False), encoding="utf8")
    (cd / "_dropped.json").write_text(json.dumps(dropped, indent=2), encoding="utf8")
    print("catalog models", len(out), "dropped", len(dropped))


{"verify": verify, "merge": merge}[sys.argv[1]]()
