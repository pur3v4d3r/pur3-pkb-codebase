#!/usr/bin/env python3
"""22_extra_views.py - make webp for EVERY photo of an item (not only the first photo group).
Order = flatten(photo_groups); primary = flat[0] (<slug>-actual.webp); flat[1:] = <slug>-actual-altN.webp
(N = position, same numbering 06_make_webp used for group 0, so existing files are kept).
Updates images.actual_alt_views in data/items_staging AND data/items. Idempotent. Never touches RAW.
ASCII prints only."""
import json, glob
from pathlib import Path
from PIL import Image

W = Path(r"D:/01-projects/fishing-inventory/pipeline")
OUT = Path(r"D:/10_pur3v4d3r's-vault/9999-fishing-inventory/_attachments/lures")
man = {r["photo_id"]: r for r in json.load(open(W / "data/photo_manifest.json", encoding="utf-8"))}

def src_for(pid):
    r = man[pid]; p = r.get("crop_tight_path")
    return Path(p) if p and Path(p).exists() else Path(r["crop_path"])

def save_webp(src, dst, maxpx=1200):
    im = Image.open(src).convert("RGB"); im.thumbnail((maxpx, maxpx), Image.LANCZOS)
    for q in (85, 80, 75, 70, 65, 60, 55, 50, 45, 40):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= 150 * 1024: return
    im.thumbnail((900, 900)); im.save(dst, "WEBP", quality=60, method=6)

new = 0; items = 0; over = []
files = sorted(glob.glob(str(W / "data/items_staging/*/*.json"))) + sorted(glob.glob(str(W / "data/items/*.json")))
for f in files:
    d = json.load(open(f, encoding="utf-8")); slug = d["item_slug"]
    flat = [p for g in d["provenance"]["photo_groups"] for p in g]
    names = []
    for k, pid in enumerate(flat[1:], start=1):
        n = f"{slug}-actual-alt{k}.webp"; dst = OUT / n
        if not dst.exists():
            save_webp(src_for(pid), dst); new += 1
            if dst.stat().st_size > 150 * 1024: over.append(n)
        names.append(n)
    if d["images"].get("actual_alt_views") != names:
        d["images"]["actual_alt_views"] = names
        json.dump(d, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    items += 1
print("records %d, new webp %d, over 150KB %d" % (items, new, len(over)))
