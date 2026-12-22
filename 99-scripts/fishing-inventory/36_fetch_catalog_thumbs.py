#!/usr/bin/env python
"""36_fetch_catalog_thumbs.py (--refresh overwrites existing thumbnails/records) - Phase 4: private colorway thumbnails for CATALOG models (data/catalog/*.json).
Adapter: strikeking.com product pages (JSON-LD hasVariant: name, 'Lure Color', first image). Other hosts: none usable
(Tackle Warehouse now returns 403 to automated fetches; other shops expose no per-colour images), recorded as 'no adapter'.
Images are PRIVATE reference thumbnails (240 px webp) in the gitignored _attachments/catalog folder, never tracked or republished;
source URL is kept in data. Polite: 1 request/second, generic UA, cached, resumable.
Output: data/catalog_colors/<catalog_slug>.json + _attachments/catalog/cat-<slug>-NN-<name>.webp. ASCII prints."""
import glob, importlib.util, io, json, os, re, sys, time, html
from urllib.parse import urlparse
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("sw", os.path.join(here, "13_fetch_swatches.py")); sw = importlib.util.module_from_spec(sp); sp.loader.exec_module(sw)
PIPE = sw.PIPE
OUT = os.path.join(PIPE, "data", "catalog_colors")
ATT = r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory\_attachments\catalog"
os.makedirs(OUT, exist_ok=True); os.makedirs(ATT, exist_ok=True)


def sk_colors(page):
    """strikeking.com: variant blocks inside the JSON-LD: name, first image, 'Lure Color'. Returns {color name: image url}."""
    i = page.find('"hasVariant"')
    if i < 0:
        return {}
    seg = page[i:]
    out = {}
    for m in re.finditer(r'"name":\s*"(?:[^"\\]|\\.)*",\s*"image":\s*\[\s*"([^"]+)"(.*?)"Lure Color":\s*"([^"]+)"', seg, re.S):
        if m.start() > 400000:
            break
        name = html.unescape(m.group(3)).strip()
        name = re.sub(r"^\d+\s*-\s*", "", name)  # drop the colour code prefix
        out.setdefault(name, m.group(1))
    return out


def main():
    tot = 0
    refresh = "--refresh" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for f in sorted(glob.glob(os.path.join(PIPE, "data", "catalog", "[!_]*.json"))):
        d = json.load(open(f, encoding="utf-8")); slug = d["catalog_slug"]
        if only and slug not in only:
            continue
        url = d.get("colors_page_url") or d.get("product_url") or ""
        host = urlparse(url).netloc
        jp = os.path.join(OUT, slug + ".json")
        if os.path.exists(jp) and not refresh:
            continue
        cols = {}
        if "strikeking.com" in host:
            try:
                cols = sk_colors(sw.get(url))
            except Exception as ex:
                print("ERR", slug, str(ex)[:80])
        if cols and len(set(cols.values())) == 1 and len(cols) > 1:
            cols = {}
        if not cols:
            json.dump({"catalog_slug": slug, "chart_url": url, "colors": [], "note": "no adapter or no per-colour images", "fetched": time.strftime("%Y-%m-%d")}, open(jp, "w"), indent=1)
            print("NONE", slug, host); continue
        saved = []
        for n, (name, src) in enumerate(cols.items(), 1):
            fn = "cat-%s-%02d-%s.webp" % (slug, n, sw.safe(name))
            dest = os.path.join(ATT, fn)
            try:
                if refresh or not os.path.exists(dest):
                    im = Image.open(io.BytesIO(sw.get(src, binary=True)))
                    if im.mode in ("RGBA", "LA", "P"):
                        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3]); im = bg
                    im = im.convert("RGB"); im.thumbnail((240, 240))
                    im.save(dest, "WEBP", quality=78)
                saved.append({"name": name, "file": fn, "src": src})
            except Exception as ex:
                print("  img ERR %s %s" % (name, str(ex)[:60]))
        json.dump({"catalog_slug": slug, "chart_url": url, "colors": saved, "fetched": time.strftime("%Y-%m-%d")}, open(jp, "w"), indent=1)
        tot += len(saved); print("OK   %-50s %d colors" % (slug, len(saved))); sys.stdout.flush()
    print("images", tot)


main()
