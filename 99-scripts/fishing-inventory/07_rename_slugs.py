#!/usr/bin/env python3
"""07_rename_slugs.py - drop 'unconfirmed' from item slugs where color_confirmed, rename webp files
together, update images.actual / actual_alt_views in items_staging. Idempotent. ASCII-only prints.
Then run: python 02_merge_items.py --scope all
"""
import json, re, sys
from pathlib import Path

WORK = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
STAGING = WORK / "items_staging"
ATT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory\_attachments\lures")

def main():
    recs = []
    for f in STAGING.rglob("*.json"):
        d = json.loads(f.read_text(encoding="utf8"))
        recs.append((f, d))
    taken = {d["item_slug"] for _, d in recs}
    ren = {}
    for f, d in recs:
        s = d["item_slug"]
        if d.get("color_confirmed") and "-unconfirmed" in s:
            n = s.replace("-unconfirmed", "", 1)
            if n in taken and n != s:
                print("COLLISION", s, n); sys.exit(1)
            ren[s] = n
    print("renames:", len(ren))
    for f, d in recs:
        s = d["item_slug"]
        if s not in ren:
            continue
        n = ren[s]
        d["item_slug"] = n
        im = d.get("images") or {}
        for key in ("actual",):
            if im.get(key):
                im[key] = im[key].replace(s, n, 1)
        im["actual_alt_views"] = [a.replace(s, n, 1) for a in im.get("actual_alt_views", [])]
        for old_name in [f.name]:
            pass
        out = f.with_name(n + ".json")
        out.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf8")
        if out != f:
            f.unlink()
    moved = 0
    for w in ATT.glob("*.webp"):
        for o, n in ren.items():
            if w.name.startswith(o + "-actual"):
                w.rename(w.with_name(n + w.name[len(o):])); moved += 1; break
    print("webp renamed:", moved)

main()
