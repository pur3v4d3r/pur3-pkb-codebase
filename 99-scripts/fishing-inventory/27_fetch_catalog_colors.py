#!/usr/bin/env python
"""Fetch the retailer catalog colorway list + thumbnail for each model (Tackle Warehouse / Shopify pages from
data/chart_verification chart_url). Images are PRIVATE local reference thumbnails: written to the gitignored
_attachments folder, never tracked or republished. Polite: 1 request/second, generic UA, cached, resumable.
Output: data/catalog_colors/<model_slug>.json + _attachments/catalog-<model>-<NN>-<name>.webp (<=240px). ASCII prints."""
import glob, importlib.util, io, json, os, re, sys, time
from urllib.parse import urlparse
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("sw", os.path.join(here, "13_fetch_swatches.py")); sw = importlib.util.module_from_spec(sp); sp.loader.exec_module(sw)
PIPE = sw.PIPE
OUT = os.path.join(PIPE, "data", "catalog_colors")
ATT = r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory\_attachments\catalog"
os.makedirs(OUT, exist_ok=True)
tot = 0
for f in sorted(glob.glob(os.path.join(PIPE, "data", "chart_verification", "*.json"))):
    d = json.load(open(f, encoding="utf-8")); slug = d["model_slug"]
    url = d.get("chart_url") or ""; host = urlparse(url).netloc
    jp = os.path.join(OUT, slug + ".json")
    if os.path.exists(jp):
        continue
    try:
        if "tacklewarehouse" in host: cols = sw.tw_colors(sw.get(url))
        elif "6thsense" in host or "myshopify" in host: cols = sw.shopify_colors(url)
        else: cols = {}
    except Exception as ex:
        print("ERR", slug, str(ex)[:80]); cols = {}
    if cols and len(set(cols.values())) == 1 and len(cols) > 1:
        print("SKIP %s: all variants share one image" % slug); cols = {}
    if not cols:
        json.dump({"model_slug": slug, "chart_url": url, "colors": [], "fetched": time.strftime("%Y-%m-%d")}, open(jp, "w"), indent=1); print("NONE", slug, host); continue
    saved = []
    for n, (name, src) in enumerate(cols.items(), 1):
        fn = "catalog-%s-%02d-%s.webp" % (slug, n, sw.safe(name))
        dest = os.path.join(ATT, fn)
        try:
            if not os.path.exists(dest):
                im = Image.open(io.BytesIO(sw.get(src, binary=True))).convert("RGB"); im.thumbnail((240, 240))
                im.save(dest, "WEBP", quality=78)
            saved.append({"name": name, "file": fn, "src": src})
        except Exception as ex:
            print("  img ERR %s %s" % (name, str(ex)[:60]))
    json.dump({"model_slug": slug, "chart_url": url, "colors": saved, "fetched": time.strftime("%Y-%m-%d")}, open(jp, "w"), indent=1)
    tot += len(saved); print("OK   %-45s %d colors" % (slug, len(saved))); sys.stdout.flush()
print("images", tot)
