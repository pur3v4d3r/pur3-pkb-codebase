#!/usr/bin/env python
"""Apply vetted spec research (data/spec_research_p3) to data/models/*.json specs.
Policy: fill only MISSING specs (never overwrite); only (model, field) pairs in ACCEPT, vetted by hand
for quote quality (spec table or product description; customer-review-only quotes and ambiguous
size/variant quotes are excluded). basis=retailer, quote kept in note. ASCII-only output."""
import json, shutil, time
from pathlib import Path
PIPE = Path(r"D:/01-projects/fishing-inventory/pipeline"); DATA = PIPE / "data"
SOUND = {"rattle": "rattle", "silent": "silent", "single knocker": "single-knocker", "faint rattle": "faint-rattle",
         "loud rattle": "multi-rattle-high", "knocker/rattle": "rattle", "glass rattle": "rattle",
         "double-tap tungsten rattle": "rattle"}
ACCEPT = {
 "13-fishing-cliff-banger-70": ["buoyancy"],
 "6th-sense-cloud-9-c10": ["sound_profile"],
 "6th-sense-cloud-9-c15": ["sound_profile", "depth"],
 "6th-sense-crush-100x": ["buoyancy", "depth"],
 "6th-sense-curve-55": ["depth"],
 "livetarget-bluegill-crankbait": ["buoyancy"],
 "lucky-craft-lc-1-5-drs": ["sound_profile", "depth"],
 "lucky-craft-lc-1-5-squarebill": ["sound_profile", "depth"],
 "megabass-vision-110": ["depth"], "megabass-vision-110-fx-tour-premium": ["depth"],
 "rapala-bx-brat-06": ["depth"],
 "strike-king-3xd": ["depth"], "strike-king-5xd": ["depth"], "strike-king-6xd": ["depth"],
 "strike-king-hybrid-hunter": ["sound_profile", "depth"], "strike-king-hybrid-hunter-jr": ["sound_profile", "depth"],
 "strike-king-kvd-1-0-squarebill": ["sound_profile", "depth"],
 "strike-king-kvd-1-5-deep-squarebill": ["depth"],
 "strike-king-kvd-1-5-flat-side": ["sound_profile", "depth"],
 "strike-king-kvd-1-5-hard-knock-squarebill": ["sound_profile", "depth"],
 "strike-king-kvd-1-5-squarebill": ["sound_profile", "depth"],
 "strike-king-kvd-2-5-squarebill": ["sound_profile", "depth"],
 "tactical-bassin-dd-crank-75": ["buoyancy", "sound_profile"],
 "6th-sense-quake": ["buoyancy"],
 "bill-lewis-rat-l-trap": ["buoyancy", "sound_profile"],
 "lucky-craft-lv-500": ["buoyancy", "sound_profile", "depth"],
 "strike-king-red-eyed-shad": ["buoyancy", "sound_profile"],
 "strike-king-red-eyed-shad-2tap": ["sound_profile"],
 "megabass-dog-x-diamante": ["buoyancy"],
}
def main():
    bk = PIPE / "scratch" / ("models_backup_p3_" + time.strftime("%Y%m%d%H%M%S")); shutil.copytree(DATA / "models", bk)
    applied = []; skipped = []
    for slug, fields in ACCEPT.items():
        r = json.load(open(DATA / "spec_research_p3" / (slug + ".json"), encoding="utf-8"))
        mp = DATA / "models" / (slug + ".json"); m = json.load(open(mp, encoding="utf-8")); sp = m["specs"]
        for f in fields:
            rv = r.get(f)
            if not rv or not rv.get("quote") or not rv.get("url"):
                skipped.append((slug, f, "no quote/url")); continue
            def put(key, val):
                if key in sp:
                    skipped.append((slug, key, "already present")); return
                sp[key] = {"value": val, "basis": "retailer", "source_url": rv["url"], "note": "p3 research quote: " + rv["quote"][:200]}
                applied.append((slug, key, val))
            if f == "buoyancy":
                v = rv["value"].lower()
                put("buoyancy", "floating" if "float" in v else "sinking" if "sink" in v else "suspending")
            elif f == "sound_profile":
                put("sound_profile", SOUND[rv["value"].lower()])
            elif f == "depth":
                if rv.get("min_ft") is not None: put("depth_min_ft", rv["min_ft"])
                if rv.get("max_ft") is not None: put("depth_max_ft", rv["max_ft"])
        mp.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    # WP90: 'silent' means no rattle; the rotating tail is the sound source (existing retailer note) -> prop-noise
    wp = DATA / "models" / "river2sea-whopper-plopper-90.json"; m = json.load(open(wp, encoding="utf-8"))
    if m["specs"].get("sound_profile", {}).get("value") == "silent":
        m["specs"]["sound_profile"]["value"] = "prop-noise"
        m["specs"]["sound_profile"]["note"] = "Retailer lists 'Rattle: No'; the rotating tail itself is the sound source (was tagged silent in S4). Owner: check whether yours is the separate 'Silent' version."
        wp.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); applied.append(("whopper-plopper-90", "sound_profile", "prop-noise"))
    print("applied %d, skipped %d, backup %s" % (len(applied), len(skipped), bk))
    for s in skipped: print("  skip", s)
if __name__ == "__main__": main()
