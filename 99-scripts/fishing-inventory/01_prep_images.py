#!/usr/bin/env python3
"""
01_prep_images.py - Fishing Inventory pipeline, Stage 1 (image prep).

Turns read-only Nikon NEF files into vision-ready working assets:

  working/full/<SKP>.jpg        embedded full-res JPEG, resized to 1600px long edge
  working/crops/<SKP>.jpg       auto-cropped lure (max 1200px long edge)
  working/contact/<leaf>__pNN.jpg  numbered contact sheets of crops per leaf folder
  data/photo_manifest.json      one record per photo (see SCHEMA / handoff)

Design notes
------------
* NEF files embed a full-resolution (4288x2848) JPEG preview. We locate JPEG SOI
  markers and keep the largest image Pillow can decode -> no rawpy/libraw needed.
* RAW_IMAGES_DIR is never written to.
* Crop: the scene is a white cloth with a black cm-grid cutting mat on one edge
  and a grey tray at the bottom. We find the bright cloth region (largest bright
  component, holes filled), then lure pixels = non-background pixels inside the
  cloth (dark OR saturated). Components near the largest one are unioned
  (hooks, split rings), padded, and mapped back to full resolution.
* Scale (D6c): the mat's 1 cm grid gives px/cm via the dominant period of the
  brightness projection profile inside the mat region. Lure length = PCA major
  axis of the main component (clear plastic bills are often NOT detected, so the
  value approximates body length; reliability flagged).
* Idempotent: photos already present in the manifest with existing outputs are
  skipped unless --force.

Usage
-----
  python 01_prep_images.py                     # process everything in scope
  python 01_prep_images.py --limit 20          # quick trial
  python 01_prep_images.py --only _SKP6535,_SKP6458 --force
  python 01_prep_images.py --contact-only      # rebuild contact sheets from manifest

Prints are ASCII-only (Windows cp1252 consoles).
"""
from __future__ import annotations

import argparse
import io
import json
import logging
import math
import re
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy import ndimage as ndi

# --------------------------------------------------------------------------- paths
RAW_DIR = Path(r"D:\01-projects\fishing-inventory\inventory-images")
WORKDIR = Path(r"D:\01-projects\fishing-inventory\pipeline")
FULL_DIR = WORKDIR / "working" / "full"
CROP_DIR = WORKDIR / "working" / "crops"
CONTACT_DIR = WORKDIR / "working" / "contact"
MANIFEST = WORKDIR / "data" / "photo_manifest.json"
NORMALIZATION = WORKDIR / "config" / "normalization.yaml"
CROP_OVERRIDES = WORKDIR / "config" / "crop_overrides.yaml"
LOG_DIR = WORKDIR / "logs"

BATCH_ID = "batch_01"
FULL_LONG_EDGE = 1600
CROP_LONG_EDGE = 1200
ANALYSIS_W = 1072          # analysis resolution (full is 4288 -> factor 4)
PAD_FRAC = 0.06

log = logging.getLogger("prep")


# --------------------------------------------------------------------------- NEF
def extract_embedded_jpeg(nef: Path) -> Image.Image:
    """Return the largest decodable embedded JPEG inside a NEF."""
    data = nef.read_bytes()
    best: Image.Image | None = None
    for m in re.finditer(b"\xff\xd8\xff", data):
        try:
            im = Image.open(io.BytesIO(data[m.start():]))
            if best is None or im.size[0] * im.size[1] > best.size[0] * best.size[1]:
                im.load()
                best = im
        except Exception:
            continue
    if best is None:
        raise ValueError(f"no embedded JPEG in {nef}")
    best = ImageOps.exif_transpose(best).convert("RGB")
    return best


# --------------------------------------------------------------------------- analysis
def _hsv_arrays(img: Image.Image):
    a = np.asarray(img, dtype=np.float32) / 255.0
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    sat = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    return mx, sat


def _longest_run(mask1d: np.ndarray, gap: int = 15):
    m = ndi.binary_closing(mask1d, structure=np.ones(gap))
    lab, n = ndi.label(m)
    if n == 0:
        return 0, len(mask1d)
    sizes = ndi.sum(m, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    idx = np.nonzero(lab == k)[0]
    return int(idx[0]), int(idx[-1]) + 1


def find_roi(v: np.ndarray, s: np.ndarray):
    """Rectangle (x0,y0,x1,y1) of usable white cloth: excludes cutting mat side + tray."""
    h, w = v.shape
    x_lo, x_hi = 0, w
    # mat = large dark area; its white grid lines are bridged by closing first
    dark = ndi.binary_closing(v < 0.35, iterations=4)
    dark = ndi.binary_opening(dark, iterations=3)
    lab, n = ndi.label(dark)
    mat_side = None
    if n:
        sizes = ndi.sum(dark, lab, range(1, n + 1))
        k = int(np.argmax(sizes)) + 1
        if sizes[k - 1] > 0.05 * v.size:
            sl = ndi.find_objects(lab)[k - 1]
            mx0, mx1 = sl[1].start, sl[1].stop
            if (mx0 + mx1) / 2 > w / 2:
                x_hi, mat_side = max(mx0 - 6, 1), "right"
            else:
                x_lo, mat_side = min(mx1 + 6, w - 1), "left"
    level = np.percentile(v[:, x_lo:x_hi], 92)
    bright = (v > 0.75 * level) & (s < 0.16)
    sub = bright[:, x_lo:x_hi]
    y0, y1 = _longest_run(sub.mean(axis=1) > 0.12)
    x0r, x1r = _longest_run(bright[y0:y1, x_lo:x_hi].mean(axis=0) > 0.12)
    return (x_lo + x0r, y0, x_lo + x1r, y1), mat_side


def find_lure_bbox(img_small: Image.Image):
    """Return (bbox(x0,y0,x1,y1) at analysis scale, main_component_mask, flag)."""
    v, s = _hsv_arrays(img_small)
    h, w = v.shape
    (rx0, ry0, rx1, ry1), mat_side = find_roi(v, s)
    roi = np.zeros_like(v, dtype=bool)
    m = 6
    roi[ry0 + m:ry1 - m, rx0 + m:rx1 - m] = True
    if roi.sum() < 0.1 * v.size:
        return None, None, "roi-too-small"
    bg_level = float(np.median(v[roi]))
    v2 = np.where(roi, v, bg_level)
    # grey closing removes dark objects narrower than the window -> local background
    background = ndi.grey_closing(v2, size=(131, 131))
    background = ndi.uniform_filter(background, 31)
    diff = background - v
    fg = roi & ((diff > 0.11) | ((s > 0.22) & (v < 0.98)))
    fg = ndi.binary_opening(fg, iterations=1)
    fg = ndi.binary_closing(fg, iterations=3)
    lab, n = ndi.label(fg)
    if n == 0:
        return None, None, "no-foreground"
    sizes = np.asarray(ndi.sum(fg, lab, range(1, n + 1)), dtype=float)
    objs = ndi.find_objects(lab)
    edge_tol = m + 3

    def is_artifact(sl) -> bool:
        """Cloth-edge shading, fold/seam lines: touch the ROI border or are thin lines."""
        cx0, cx1, cy0, cy1 = sl[1].start, sl[1].stop, sl[0].start, sl[0].stop
        if cx0 <= rx0 + edge_tol or cy0 <= ry0 + edge_tol or cx1 >= rx1 - edge_tol or cy1 >= ry1 - edge_tol:
            return True
        bw, bh = cx1 - cx0, cy1 - cy0
        return bh <= 6 and bw > 60          # horizontal seam fragment

    valid = np.array([sl is not None and not is_artifact(sl) for sl in objs])
    cand_clean = np.where(valid, sizes, 0)
    # edge candidates: the lure itself may touch the ROI edge (long bill, plopper
    # tail, feathered treble reaching the mat). Exclude ROI-spanning or thin blobs.
    rw, rh = rx1 - rx0, ry1 - ry0
    edge_sizes = []
    for i, sl in enumerate(objs):
        if sl is None or valid[i]:
            edge_sizes.append(0.0)
            continue
        bw, bh = sl[1].stop - sl[1].start, sl[0].stop - sl[0].start
        spans_roi = bw > 0.8 * rw or bh > 0.8 * rh
        thin = min(bw, bh) < 25
        edge_sizes.append(0.0 if (spans_roi or thin) else sizes[i])
    cand_edge = np.asarray(edge_sizes)
    edge_main = False
    if cand_edge.max() >= 1500 and cand_edge.max() > 3 * cand_clean.max():
        cand, edge_main = cand_edge, True
        valid = valid | (cand_edge > 0)
    else:
        cand = cand_clean
    if cand.max() < 400:
        return None, None, "foreground-too-small"
    main_idx = int(np.argmax(cand)) + 1
    main = lab == main_idx
    mx0, mx1 = objs[main_idx - 1][1].start, objs[main_idx - 1][1].stop
    my0, my1 = objs[main_idx - 1][0].start, objs[main_idx - 1][0].stop
    span = max(mx1 - mx0, my1 - my0)
    reach = 0.35 * span
    x0, y0, x1, y1 = mx0, my0, mx1, my1
    for i, sl in enumerate(objs, start=1):
        if sl is None or i == main_idx or sizes[i - 1] < 25 or not valid[i - 1]:
            continue
        cx0, cx1, cy0, cy1 = sl[1].start, sl[1].stop, sl[0].start, sl[0].stop
        dx = max(mx0 - cx1, cx0 - mx1, 0)
        dy = max(my0 - cy1, cy0 - my1, 0)
        if math.hypot(dx, dy) <= reach:
            x0, y0, x1, y1 = min(x0, cx0), min(y0, cy0), max(x1, cx1), max(y1, cy1)
    flag = "ok"
    if (x1 - x0) * (y1 - y0) > 0.6 * w * h:
        flag = "bbox-too-large"
    elif cand.max() < 3000:
        flag = "suspect-small-main"      # likely a speck, not the lure -> review
    elif (x1 - x0) < 0.8 * (y1 - y0):
        flag = "suspect-small-main"      # all lures were shot lying ~horizontal; tall box = hook/edge sliver
    elif edge_main:
        flag = "ok-edge-lure"
    return (x0, y0, x1, y1), main, flag


def major_axis_len(mask: np.ndarray) -> float:
    ys, xs = np.nonzero(mask)
    if len(xs) < 10:
        return 0.0
    pts = np.stack([xs, ys], axis=1).astype(np.float64)
    pts -= pts.mean(axis=0)
    _, vecs = np.linalg.eigh(np.cov(pts.T))
    proj = pts @ vecs[:, -1]
    return float(proj.max() - proj.min())


def estimate_px_per_cm(img_full: Image.Image):
    """Dominant grid period inside the dark mat region (full-res px per cm)."""
    g = np.asarray(img_full.convert("L"), dtype=np.float32)
    small = g[::8, ::8]
    dark = ndi.binary_closing(small < 90, iterations=4)
    dark = ndi.binary_opening(dark, iterations=3)
    lab, n = ndi.label(dark)
    if n == 0:
        return None, "no-mat"
    sizes = ndi.sum(dark, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    if sizes[k - 1] < 0.04 * dark.size:
        return None, "mat-too-small"
    sl = ndi.find_objects(lab)[k - 1]
    y0, y1 = sl[0].start * 8, sl[0].stop * 8
    x0, x1 = sl[1].start * 8, sl[1].stop * 8
    # shrink to avoid mat border
    my, mx = (y1 - y0) // 10, (x1 - x0) // 10
    region = g[y0 + my:y1 - my, x0 + mx:x1 - mx]
    if region.shape[0] < 400 or region.shape[1] < 400:
        return None, "mat-region-small"
    periods = []
    for axis in (0, 1):
        prof = region.mean(axis=axis)
        prof = prof - ndi.uniform_filter1d(prof, 301)
        spec = np.abs(np.fft.rfft(prof * np.hanning(len(prof))))
        freqs = np.fft.rfftfreq(len(prof))
        # plausible 1 cm period at full res: 80..300 px
        band = (freqs > 1 / 300) & (freqs < 1 / 80)
        if not band.any():
            continue
        f = freqs[band][int(np.argmax(spec[band]))]
        periods.append(1.0 / f)
    if not periods:
        return None, "no-period"
    if len(periods) == 2 and abs(periods[0] - periods[1]) / max(periods) > 0.06:
        return float(np.mean(periods)), "axes-disagree"
    return float(np.mean(periods)), "ok"


# --------------------------------------------------------------------------- worker
def process_one(rec: dict, force: bool, override: str | None = None) -> dict:
    sk = rec["photo_id"]
    full_p = FULL_DIR / f"{sk}.jpg"
    crop_p = CROP_DIR / f"{sk}.jpg"
    if not force and full_p.exists() and crop_p.exists() and rec.get("crop_bbox_full"):
        return rec
    img = extract_embedded_jpeg(RAW_DIR / rec["raw_rel"])
    W, H = img.size
    rec["full_res"] = [W, H]

    full = img.copy()
    full.thumbnail((FULL_LONG_EDGE, FULL_LONG_EDGE), Image.LANCZOS)
    full.save(full_p, quality=88, optimize=True)

    scale = W / ANALYSIS_W
    small = img.resize((ANALYSIS_W, round(H / scale)), Image.BILINEAR)
    bbox, main, flag = find_lure_bbox(small)
    if override == "roi":
        flag = "manual-override"
    if override == "full":
        bbox, flag = (0, 0, ANALYSIS_W, round(H / scale)), "manual-full-frame"
    if bbox is None or flag in ("suspect-small-main", "manual-override"):
        # SAFE fallback: whole cloth ROI, extended 8% toward the mat so feathers /
        # hooks lying over the mat edge stay in frame. Always contains the lure.
        v, s = _hsv_arrays(small)
        (rx0, ry0, rx1, ry1), side = find_roi(v, s)
        ext = int(0.08 * ANALYSIS_W)
        if side == "right":
            rx1 = min(ANALYSIS_W, rx1 + ext)
        elif side == "left":
            rx0 = max(0, rx0 - ext)
        x0, y0 = int(rx0 * scale), int(ry0 * scale)
        x1, y1 = min(W, int(rx1 * scale)), min(H, int(ry1 * scale))
        flag = flag if flag.startswith(("suspect", "manual")) else f"fallback:{flag}"
        flag = flag + "|roi-crop"
        length_px = None
    else:
        bx0, by0, bx1, by1 = bbox
        pw, ph = (bx1 - bx0) * PAD_FRAC, (by1 - by0) * PAD_FRAC
        pad = max(pw, ph, 12)
        x0 = max(0, int((bx0 - pad) * scale))
        y0 = max(0, int((by0 - pad) * scale))
        x1 = min(W, int((bx1 + pad) * scale))
        y1 = min(H, int((by1 + pad) * scale))
        length_px = major_axis_len(main) * scale if main is not None else None
    crop = img.crop((x0, y0, x1, y1))
    crop.thumbnail((CROP_LONG_EDGE, CROP_LONG_EDGE), Image.LANCZOS)
    crop.save(crop_p, quality=90, optimize=True)

    ppcm, scale_flag = estimate_px_per_cm(img)
    rec.update({
        "full_path": str(full_p),
        "crop_path": str(crop_p),
        "crop_bbox_full": [x0, y0, x1, y1],
        "crop_flag": flag,
        "px_per_cm": round(ppcm, 2) if ppcm else None,
        "scale_flag": scale_flag,
        "main_len_px": round(length_px, 1) if length_px else None,
        "measured_main_len_cm": round(length_px / ppcm, 2) if (length_px and ppcm) else None,
        "measured_main_len_in": round(length_px / ppcm / 2.54, 2) if (length_px and ppcm) else None,
        "processed_at": datetime.now().isoformat(timespec="seconds"),
    })
    return rec


# --------------------------------------------------------------------------- manifest
def load_norm() -> dict:
    return yaml.safe_load(NORMALIZATION.read_text(encoding="utf-8"))


def folder_prior(leaf_rel: str, norm: dict) -> dict:
    parts = leaf_rel.split("/")
    leaf = norm["leaves"].get(leaf_rel, {}) or {}
    group = parts[0]
    typ = parts[1] if len(parts) > 1 and group != "soft-bait" else group
    maker = parts[2] if group != "soft-bait" and len(parts) > 2 else (parts[1] if len(parts) > 1 else None)
    return {
        "group": group,
        "type_raw": typ,
        "maker_raw": maker,
        "name_raw": parts[3] if len(parts) > 3 else None,
        "size_raw": parts[4] if len(parts) > 4 else None,
        "category": norm["type_map"].get(typ),
        "brand": norm["brand_map"].get(maker),
        "model": leaf.get("model"),
        "size": leaf.get("size"),
        "subcategory": leaf.get("subcategory"),
        "verify": leaf.get("verify", True),
        "note": leaf.get("note"),
    }


def build_base_manifest(existing: dict) -> list[dict]:
    from PIL import Image as _I
    norm = load_norm()
    excl = tuple(norm.get("excluded_prefixes", []))
    out = []
    for nef in sorted(RAW_DIR.rglob("*")):
        if nef.suffix.lower() != ".nef":
            continue
        rel = nef.relative_to(RAW_DIR).as_posix()
        leaf_rel = nef.parent.relative_to(RAW_DIR).as_posix()
        sk = nef.stem
        rec = dict(existing.get(sk, {}))
        if not rec.get("exif_datetime"):
            try:
                rec["exif_datetime"] = _I.open(nef).getexif().get(306)
            except Exception:
                rec["exif_datetime"] = None
        rec.update({
            "photo_id": sk,
            "raw_rel": rel,
            "raw_path": str(nef),
            "folder_rel": leaf_rel,
            "leaf_slug": leaf_rel.replace("/", "__"),
            "folder_prior": folder_prior(leaf_rel, norm),
            "batch_id": BATCH_ID,
            "excluded": leaf_rel.startswith(excl) or rel.startswith(excl),
        })
        out.append(rec)
    return out


def save_manifest(records: list[dict]) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    tmp = MANIFEST.with_suffix(".tmp")
    tmp.write_text(json.dumps(records, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(MANIFEST)


# --------------------------------------------------------------------------- contact sheets
def build_contact_sheets(records: list[dict], cols=6, rows=4, tw=400, th=300) -> int:
    CONTACT_DIR.mkdir(parents=True, exist_ok=True)
    for old in CONTACT_DIR.glob("*.jpg"):
        old.unlink()
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
    by_leaf: dict[str, list[dict]] = {}
    for r in records:
        if r.get("excluded") or not r.get("crop_path"):
            continue
        by_leaf.setdefault(r["leaf_slug"], []).append(r)
    n_sheets = 0
    per = cols * rows
    for leaf, recs in by_leaf.items():
        recs.sort(key=lambda r: r["photo_id"])
        pages = [recs[i:i + per] for i in range(0, len(recs), per)]
        for pi, page in enumerate(pages, start=1):
            nrows = math.ceil(len(page) / cols)
            sheet = Image.new("RGB", (cols * tw, nrows * th + 40), "white")
            dr = ImageDraw.Draw(sheet)
            dr.text((8, 8), f"{leaf}  page {pi}/{len(pages)}  ({len(recs)} photos)", fill="black", font=font)
            for i, r in enumerate(page):
                im = Image.open(r["crop_path"])
                im.thumbnail((tw - 8, th - 8))
                x = (i % cols) * tw + 4
                y = (i // cols) * th + 44
                sheet.paste(im, (x, y))
                label = r["photo_id"].replace("_SKP", "")
                dr.rectangle([x, y, x + 70, y + 28], fill="yellow")
                dr.text((x + 4, y + 2), label, fill="black", font=font)
            p = CONTACT_DIR / f"{leaf}__p{pi:02d}.jpg"
            sheet.save(p, quality=85)
            for r in page:
                r.setdefault("contact_sheets", [])
                if str(p) not in r["contact_sheets"]:
                    r["contact_sheets"] = [str(p)]
            n_sheets += 1
    return n_sheets


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", type=str, default="")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--contact-only", action="store_true")
    ap.add_argument("--batch", default="batch_01", help="batch id stamped on NEW manifest records")
    args = ap.parse_args()
    global BATCH_ID
    BATCH_ID = args.batch

    for d in (FULL_DIR, CROP_DIR, CONTACT_DIR, LOG_DIR):
        d.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.FileHandler(LOG_DIR / "01_prep_images.log", encoding="utf-8"),
                  logging.StreamHandler(sys.stdout)])

    existing = {}
    if MANIFEST.exists():
        existing = {r["photo_id"]: r for r in json.loads(MANIFEST.read_text(encoding="utf-8"))}
    records = build_base_manifest(existing)

    if not args.contact_only:
        todo = [r for r in records if not r["excluded"]]
        if args.only:
            want = set(args.only.split(","))
            todo = [r for r in todo if r["photo_id"] in want]
        if args.limit:
            todo = todo[:args.limit]
        log.info("processing %d photos (force=%s)", len(todo), args.force)
        idx = {r["photo_id"]: i for i, r in enumerate(records)}
        done = errs = 0
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            overrides = {}
            if CROP_OVERRIDES.exists():
                overrides = yaml.safe_load(CROP_OVERRIDES.read_text(encoding="utf-8")) or {}
            futs = {ex.submit(process_one, r, args.force or r["photo_id"] in overrides,
                              overrides.get(r["photo_id"])): r["photo_id"] for r in todo}
            for fut in as_completed(futs):
                sk = futs[fut]
                try:
                    records[idx[sk]] = fut.result()
                    done += 1
                except Exception as e:  # keep going, record the error
                    errs += 1
                    records[idx[sk]]["error"] = repr(e)
                    log.error("%s failed: %r", sk, e)
                if (done + errs) % 50 == 0:
                    log.info("progress %d/%d", done + errs, len(todo))
                    save_manifest(records)
        log.info("done=%d errors=%d", done, errs)

    n = build_contact_sheets(records)
    save_manifest(records)
    flags: dict[str, int] = {}
    for r in records:
        if r.get("crop_flag"):
            flags[r["crop_flag"]] = flags.get(r["crop_flag"], 0) + 1
    log.info("contact sheets: %d | crop flags: %s", n, flags)
    return 0


if __name__ == "__main__":
    sys.exit(main())
