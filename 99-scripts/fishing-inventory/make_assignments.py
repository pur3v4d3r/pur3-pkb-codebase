#!/usr/bin/env python3
"""
make_assignments.py - build <assignment> blocks for vision sub-agents from the manifest.

Usage (leaf selectors are folder_rel suffixes under hardbait-lures/<type>/):
  python make_assignments.py --type ratte-trap --agent A "6th-sense/quake" "bill-lewis"
  python make_assignments.py --type top-water --agent B "heddon/zara-spook" "heddon/spook-jr"

Writes data/_assignments/<agent>.txt (the file each agent reads). Prints ASCII only.
Exact photo ids come from data/photo_manifest.json (excluded photos are skipped).
"""
import argparse
import json
import sys
from pathlib import Path

WORKDIR = Path(r"D:\01-projects\fishing-inventory\pipeline")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True, help="raw type folder: crank-bait|ratte-trap|top-water|jerkbait")
    ap.add_argument("--agent", required=True, help="agent letter, used as the output file name")
    ap.add_argument("--session", type=int, default=3)
    ap.add_argument("--date", default="2026-12-20")
    ap.add_argument("leaves", nargs="+")
    a = ap.parse_args()

    manifest = json.loads((WORKDIR / "data" / "photo_manifest.json").read_text(encoding="utf-8"))
    out = ["<assignment>", f"session_number: {a.session}", f"identified_at: {a.date}", "leaf_folders:"]
    total = 0
    for sel in a.leaves:
        folder_rel = f"hardbait-lures/{a.type}/{sel}"
        recs = [r for r in manifest if r["folder_rel"] == folder_rel and not r["excluded"]]
        if not recs:
            print(f"ERROR no photos for {folder_rel}")
            return 1
        p = recs[0]["folder_prior"]
        prior = {k: p.get(k) for k in ("brand", "model", "size", "subcategory", "category", "verify")}
        if p.get("note"):
            prior["note"] = p["note"]
        fp = {"group": p["group"], "type": p["type_raw"], "maker": p["maker_raw"],
              "name": p["name_raw"], "size": p["size_raw"]}
        total += len(recs)
        out += [
            f"  - folder_rel: {folder_rel}",
            f"    leaf_slug: {recs[0]['leaf_slug']}",
            f"    contact_sheets: {[c.split(chr(92))[-1] for c in recs[0]['contact_sheets']]}",
            f"    folder_prior_for_json: {json.dumps(fp)}",
            f"    canonical_prior: {json.dumps(prior, ensure_ascii=False)}",
            f"    photo_count: {len(recs)}",
            f"    loose_crops: {[r['photo_id'] for r in recs if r['crop_flag'] != 'ok']}",
            f"    photo_ids: {json.dumps(sorted(r['photo_id'] for r in recs))}",
        ]
    out.append("</assignment>")
    dest = WORKDIR / "data" / "_assignments" / f"{a.agent}.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {dest.name}: {len(a.leaves)} leaves, {total} photos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
