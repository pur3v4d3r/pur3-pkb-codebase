#!/usr/bin/env python3
"""06_make_webp.py - Session 5: final crops -> <item_slug>-actual.webp (<=150 KB) in
9999-fishing-inventory/_attachments/lures/ (gitignored), set images.actual/actual_alt_views
in data/items_staging, write data/image_audit.json. Never touches RAW. ASCII prints only.
Primary = first photo of the item's first photo_group; other photos of that group = alt views."""
import json, shutil, glob
from pathlib import Path
from PIL import Image

W = Path(r"D:\01-projects\fishing-inventory\pipeline")
OUT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory\_attachments\lures")
OUT.mkdir(parents=True, exist_ok=True)
FALLBACK = "6369 6373 6375 6412 6476 6482 6484 6499 6913 6915 6916 6917 6920 6441 6371 6439 6433 6394".split()
man = {r["photo_id"]: r for r in json.load(open(W/"data/photo_manifest.json", encoding="utf-8"))}
for i in FALLBACK:  # tight auto failed/partial: loose roi crop is already near-tight (close-up photos)
    pid = "_SKP"+i; r = man[pid]
    src = W/"working/crops"/f"{pid}.jpg"
    dst = W/"working/crops_tight"/f"{pid}.jpg"
    shutil.copy(src, dst); r["crop_tight_path"] = str(dst); r["crop_tight_flag"] = "fallback-loose-accepted"
json.dump(list(man.values()), open(W/"data/photo_manifest.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def src_for(pid):
    r = man[pid]
    p = r.get("crop_tight_path")
    if p and Path(p).exists(): return Path(p), r.get("crop_tight_flag", "tight")
    return Path(r["crop_path"]), "stage1"

def save_webp(src, dst, maxpx=1200):
    im = Image.open(src).convert("RGB"); im.thumbnail((maxpx, maxpx), Image.LANCZOS)
    for q in (85, 80, 75, 70, 65, 60, 55, 50, 45, 40):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= 150*1024: return q
    im.thumbnail((900, 900)); im.save(dst, "WEBP", quality=60, method=6); return -1

audit = {"items": 0, "files": 0, "over_150kb": [], "flags": {}, "missing": []}
for f in sorted(glob.glob(str(W/"data/items_staging/*/*.json"))):
    d = json.load(open(f, encoding="utf-8")); slug = d["item_slug"]
    grp = d["provenance"]["photo_groups"][0]
    names = []
    for k, pid in enumerate(grp):
        if pid not in man: audit["missing"].append(pid); continue
        s, flag = src_for(pid)
        name = f"{slug}-actual.webp" if k == 0 else f"{slug}-actual-alt{k}.webp"
        q = save_webp(s, OUT/name)
        sz = (OUT/name).stat().st_size
        if sz > 150*1024: audit["over_150kb"].append(name)
        audit["flags"][flag] = audit["flags"].get(flag, 0) + 1
        names.append(name); audit["files"] += 1
    d["images"]["actual"] = names[0]
    d["images"]["actual_alt_views"] = names[1:]
    json.dump(d, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    audit["items"] += 1
audit["total_bytes"] = sum(p.stat().st_size for p in OUT.glob("*.webp"))
json.dump(audit, open(W/"data/image_audit.json", "w"), indent=2)
print(json.dumps({k: (v if k != "flags" else v) for k, v in audit.items()}))
