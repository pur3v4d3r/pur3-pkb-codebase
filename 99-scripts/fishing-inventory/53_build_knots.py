#!/usr/bin/env python3
"""53_build_knots.py - knot guides for the app (Phase 7): pipeline/knots -> app_pack/knots/knots.json + pictures.
Facts: research/agent_facts.json (paraphrased claims, each with a source page). Pictures: openly licensed Wikimedia Commons
files picked by fetch.py and checked by eye. Knots 3D: links only, nothing taken from the app or its site but knot names."""
import json
import re
import shutil
import time
import urllib.request
from pathlib import Path

KNOTS = Path(r"D:\01-projects\fishing-inventory\pipeline\knots")
OUT = Path(r"D:\01-projects\fishing-inventory\app_pack\knots")
BASE = "https://knots3d.com/en/"
# our slug -> Knots 3D page
LINKS = {"palomar": "palomar-knot", "improved-clinch": "clinch-knot-improved", "uni": "uni-knot", "double-uni": "uni-to-uni-knot",
         "non-slip-loop": "kreh-loop-knot", "rapala": "rapala-knot", "snell": "snell-knot", "fg": "fg-knot", "alberto": "alberto-knot",
         "surgeons-knot": "surgeons-knot-fishing", "surgeons-loop": "surgeons-loop-knot", "trilene": "trilene-knot",
         "san-diego-jam": "san-diego-jam-knot", "orvis": "orvis-knot", "davy": "davy-knot", "blood": "blood-knot", "arbor": "arbor-knot",
         "perfection-loop": "perfection-loop-knot", "albright": "albright-special-knot", "dropper-loop": "dropper-loop-knot"}
# left out on purpose: the surgeon's knot photo on Commons shows the surgical binding knot, not the line-joining one
SKIP_PICTURES = {"surgeons-knot-fishing", "palomar-diagram"}
EXTRA_KINDS = {"loop": "loop", "snell": "snell", "bend": "joining"}


def fishing_page():
    """Knot pages listed on Knots 3D's fishing category, cached after the first read."""
    cache = KNOTS / "knots3d_fishing.json"
    if not cache.exists():
        time.sleep(2)
        req = urllib.request.Request(BASE + "fishing-knots", headers={"User-Agent": "FishingNotesScript/1.0"})
        html = urllib.request.urlopen(req, timeout=60).read().decode("utf8")
        known = set((KNOTS / "knots3d_en.txt").read_text(encoding="utf8").split())
        found = [s for s in dict.fromkeys(re.findall(r'href="(?:(?:https://knots3d\.com)?/en/)?([a-z0-9-]+)"', html)) if BASE + s in known]
        cache.write_text(json.dumps(found), encoding="utf8")
    return json.loads(cache.read_text(encoding="utf8"))


def main():
    facts = json.loads((KNOTS / "research" / "agent_facts.json").read_text(encoding="utf8"))
    pictures = json.loads((KNOTS / "images.json").read_text(encoding="utf8"))
    known = set((KNOTS / "knots3d_en.txt").read_text(encoding="utf8").split())
    bad = [s for s in LINKS.values() if BASE + s not in known]
    if bad:
        raise SystemExit("not a Knots 3D page: %s" % bad)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    def with_pictures(entry, page):
        files = [] if page in SKIP_PICTURES else pictures.get(page, [])
        for f in files:
            shutil.copy2(KNOTS / "img" / f["file"], OUT / f["file"])
        if files:
            entry["images"] = [f["file"] for f in files]
            entry["credit"] = "; ".join(sorted({"%s (%s), Wikimedia Commons" % (f["artist"] or "unknown", f["license"]) for f in files}))
            entry["credit_url"] = files[0]["page"]
        return entry

    knots = []
    for k in facts["knots"]:
        page = LINKS.get(k["slug"], "")
        claims = k["best_for"] + k["avoid"] + k["tips"]
        knots.append(with_pictures({
            "slug": k["slug"], "name": k["name"], "aka": k.get("aka", []), "kind": k["kind"], "knots3d": BASE + page if page else "",
            "best_for": [c["claim"] for c in k["best_for"]], "avoid": [c["claim"] for c in k["avoid"]],
            "tips": [c["claim"] for c in k["tips"]], "steps": [re.sub(r"^\d+\.\s*", "", s) for s in k["steps"]],
            "sources": list(dict.fromkeys([c["url"] for c in claims] + k.get("step_sources", []))),
        }, page))
    # the rest of Knots 3D's fishing knots: a name and a link, plus a picture when there is an open one
    for page in fishing_page():
        if page in LINKS.values():
            continue
        words = page.removesuffix("-knot").split("-")
        kind = next((v for w, v in EXTRA_KINDS.items() if w in words), "more")
        name = " ".join(w.capitalize() for w in page.split("-"))
        knots.append(with_pictures({"slug": page, "name": name, "kind": kind, "knots3d": BASE + page}, page))
    (OUT / "knots.json").write_text(json.dumps({"general_tips": [c["claim"] for c in facts["general_tips"]], "knots": knots},
                                               ensure_ascii=False, indent=1), encoding="utf8")
    print("knots", len(knots), "with steps", sum(bool(k.get("steps")) for k in knots), "with pictures",
          sum(bool(k.get("images")) for k in knots), "with Knots 3D link", sum(bool(k["knots3d"]) for k in knots),
          "size_mb %.1f" % (sum(p.stat().st_size for p in OUT.iterdir()) / 1e6))


main()
