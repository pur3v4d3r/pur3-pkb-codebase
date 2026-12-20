#!/usr/bin/env python3
"""05_tight_crops.py - Session 5: tight crops for photos whose Stage-1 crop was loose (roi/full-frame).
Reads working/full/<id>.jpg (1600px), writes working/crops_tight/<id>.jpg, updates manifest
(crop_tight_bbox_full, crop_tight_path). Never touches RAW. ASCII prints only."""
import importlib.util, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

W = Path(r"D:\01-projects\fishing-inventory\pipeline")
spec = importlib.util.spec_from_file_location("prep", Path(__file__).with_name("01_prep_images.py"))
prep = importlib.util.module_from_spec(spec); spec.loader.exec_module(prep)

def tight(img: Image.Image):
    w, h = img.size
    small = img.copy(); small.thumbnail((800, 800))
    sw, sh = small.size
    v, s = prep._hsv_arrays(small)
    (rx0, ry0, rx1, ry1), side = prep.find_roi(v, s)
    roi = np.zeros(v.shape, bool); m = 6
    roi[ry0+m:ry1-m, rx0+m:rx1-m] = True
    # exclude dark cutting mat: any column/row band that is mostly dark & wide
    dark = v < 0.35
    colfrac = dark.mean(axis=0); rowfrac = dark.mean(axis=1)
    for x in range(sw):
        if colfrac[x] > 0.6: roi[:, max(0,x-3):x+4] = False
    for y in range(sh):
        if rowfrac[y] > 0.6: roi[max(0,y-3):y+4, :] = False
    # mask everything right/left of mat: mat columns -> kill whole side beyond first mat column
    mat_cols = np.where(colfrac > 0.6)[0]
    if len(mat_cols):
        if mat_cols.min() > sw * 0.5: roi[:, mat_cols.min()-8:] = False
        elif mat_cols.max() < sw * 0.5: roi[:, :mat_cols.max()+8] = False
    bg = ndi.gaussian_filter(v, 25)
    gy, gx = np.gradient(ndi.gaussian_filter(v, 1.2))
    grad = np.hypot(gx, gy)
    roi[int(sh*0.90):, :] = False
    fg = roi & ((v < 0.55) | (s > 0.30) | (grad > 0.07))
    fg = ndi.binary_opening(fg, iterations=2)
    fg = ndi.binary_closing(fg, iterations=6)
    lab, n = ndi.label(fg)
    if n == 0: return None
    sizes = ndi.sum(fg, lab, range(1, n+1))
    big = int(np.argmax(sizes)) + 1
    objs = ndi.find_objects(lab)
    sl = objs[big-1]; x0, x1, y0, y1 = sl[1].start, sl[1].stop, sl[0].start, sl[0].stop
    for i, o in enumerate(objs, 1):
        if i == big or sizes[i-1] < 40: continue
        ox0, ox1, oy0, oy1 = o[1].start, o[1].stop, o[0].start, o[0].stop
        gap_x = max(0, max(x0, ox0) - min(x1, ox1)); gap_y = max(0, max(y0, oy0) - min(y1, oy1))
        if gap_x < 0.10*sw and gap_y < 0.08*sh:
            x0, x1, y0, y1 = min(x0, ox0), max(x1, ox1), min(y0, oy0), max(y1, oy1)
    if os.environ.get('TIGHT_ALL'):
        keep=[i for i in range(1,n+1) if sizes[i-1] > 0.002*sw*sh]
        bx=[(objs[i-1][1].start,objs[i-1][1].stop,objs[i-1][0].start,objs[i-1][0].stop) for i in keep]
        x0,x1,y0,y1=min(b[0] for b in bx),max(b[1] for b in bx),min(b[2] for b in bx),max(b[3] for b in bx)
    px, py = int((x1-x0)*0.10)+10, int((y1-y0)*0.15)+10
    x0, y0, x1, y1 = max(0,x0-px), max(0,y0-py), min(sw,x1+px), min(sh,y1+py)
    k = w / sw
    return [int(x0*k), int(y0*k), int(x1*k), int(y1*k)], (x1-x0)*(y1-y0)/(sw*sh)

def main():
    mp = W/"data"/"photo_manifest.json"
    man = json.load(open(mp, encoding="utf-8"))
    only = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    done = bad = 0
    for r in man:
        f = str(r.get("crop_flag"))
        if r.get("excluded") or not r.get("full_path"): continue
        if only is not None:
            if r["photo_id"] not in only: continue
        elif not ("roi" in f or "full" in f): continue
        img = Image.open(r["full_path"]).convert("RGB")
        res = tight(img)
        if res is None or res[1] < 0.04 or res[1] > 0.8:
            r["crop_tight_flag"] = "failed"; bad += 1; print("FAIL", r["photo_id"], res and round(res[1],3)); continue
        bb, frac = res
        out = W/"working"/"crops_tight"/f'{r["photo_id"]}.jpg'
        img.crop(bb).save(out, quality=92)
        r["crop_tight_bbox_1600"] = bb; r["crop_tight_path"] = str(out); r["crop_tight_flag"] = "auto"; done += 1
    json.dump(man, open(mp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("tight ok", done, "failed", bad)
main()
