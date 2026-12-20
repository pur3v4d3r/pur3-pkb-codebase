#!/usr/bin/env python3
"""
add_batch.py - Fishing inventory pipeline: register a new photo batch (Batch 02+).

Read-only on RAW_IMAGES_DIR. Scans for raw photos (NEF/JPG/PNG) that are not yet in
data/photo_manifest.json, groups them by leaf folder, writes data/batches/<batch_id>_intake.json,
and (with --commit) sets current_batch in STATE.json. It does NOT run the pipeline; it prints the
exact next commands. See pipeline/BATCH_INTAKE_GUIDE.md.

Usage
  python add_batch.py                      # dry run: report new photos, proposed batch id
  python add_batch.py --batch batch_02     # dry run with explicit id
  python add_batch.py --commit             # write intake file + update STATE.json
ASCII-only prints.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

PIPE = Path(r"D:\01-projects\fishing-inventory\pipeline")
RAW = Path(r"D:\01-projects\fishing-inventory\inventory-images")
EXT = {".nef", ".jpg", ".jpeg", ".png"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="")
    ap.add_argument("--commit", action="store_true")
    a = ap.parse_args()

    manifest = json.loads((PIPE / "data" / "photo_manifest.json").read_text(encoding="utf8"))
    known = {r["raw_rel"].lower() for r in manifest}
    known_ids = {r["photo_id"] for r in manifest}
    state_p = PIPE / "STATE.json"
    state = json.loads(state_p.read_text(encoding="utf8"))

    used = sorted({r.get("batch_id") for r in manifest if r.get("batch_id")})
    nxt = "batch_%02d" % (max(int(b.split("_")[1]) for b in used) + 1) if used else "batch_01"
    batch = a.batch or nxt
    if not re.match(r"^batch_[0-9]{2}$", batch):
        print("ERROR: batch id must look like batch_02")
        return 2
    if batch in used:
        print("ERROR: %s already has photos in the manifest" % batch)
        return 2

    new, dup_ids = [], []
    for p in sorted(RAW.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in EXT:
            continue
        rel = p.relative_to(RAW).as_posix()
        if rel.lower() in known:
            continue
        if p.stem in known_ids:
            dup_ids.append(rel)  # same photo id under a different path
        new.append(rel)

    by_leaf = defaultdict(list)
    for rel in new:
        by_leaf[rel.rsplit("/", 1)[0]].append(rel.rsplit("/", 1)[1])
    soft = sum(len(v) for k, v in by_leaf.items() if k.startswith("soft-bait"))
    print("proposed batch: %s | new photos: %d in %d folders (soft-bait: %d)" % (batch, len(new), len(by_leaf), soft))
    for leaf, fs in sorted(by_leaf.items()):
        print("  %4d  %s" % (len(fs), leaf))
    if dup_ids:
        print("WARN: %d photo ids already known under another path: %s" % (len(dup_ids), ", ".join(dup_ids[:5])))
    unmapped = []
    try:
        import yaml
        norm = yaml.safe_load((PIPE / "config" / "normalization.yaml").read_text(encoding="utf8"))
        unmapped = [k for k in by_leaf if k not in (norm.get("leaves") or {})]
    except Exception as e:  # yaml missing or file unreadable
        print("WARN: could not read normalization.yaml: %s" % e)
    if unmapped:
        print("ACTION: add these leaf folders to config/normalization.yaml 'leaves' (brand/model/size priors):")
        for k in unmapped:
            print("   - " + k)

    if not a.commit:
        print("dry run only; re-run with --commit to record the batch")
        return 0
    if not new:
        print("nothing new; not committing")
        return 0
    out = PIPE / "data" / "batches"
    out.mkdir(parents=True, exist_ok=True)
    (out / ("%s_intake.json" % batch)).write_text(
        json.dumps({"batch_id": batch, "photos": new, "leaf_folders": sorted(by_leaf), "unmapped_leaves": unmapped}, indent=1),
        encoding="utf8")
    state["current_batch"] = batch
    state_p.write_text(json.dumps(state, indent=1, ensure_ascii=False), encoding="utf8")
    print("wrote data/batches/%s_intake.json; STATE.current_batch=%s" % (batch, batch))
    print("NEXT: python 01_prep_images.py --batch %s   (see BATCH_INTAKE_GUIDE.md)" % batch)
    return 0


if __name__ == "__main__":
    sys.exit(main())
