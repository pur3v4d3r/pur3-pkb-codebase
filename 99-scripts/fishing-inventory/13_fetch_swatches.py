#!/usr/bin/env python
"""Fetch per-color reference images for models that still have unconfirmed colorways.

Adapters: tacklewarehouse (data-stylethumb per color), shopify (/products.json variants with images).
Output (outside git): pipeline/data/swatches/<model_slug>/<NN>_<name>.jpg + index.json.
Polite: 1 request/second, generic UA, cached (skips existing). ASCII-only prints.
"""
import glob
import html
import json
import os
import re
import sys
import time
import urllib.request
from urllib.parse import urlparse, urljoin

PIPE = r"D:\01-projects\fishing-inventory\pipeline"
OUT = os.path.join(PIPE, "data", "swatches")
UA = {"User-Agent": "Mozilla/5.0 (personal inventory research)"}
LAST = [0.0]


def get(url, binary=False):
    wait = 1.0 - (time.time() - LAST[0])
    if wait > 0:
        time.sleep(wait)
    LAST[0] = time.time()
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        b = r.read()
    return b if binary else b.decode("utf8", "ignore")


def safe(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")[:60]


def tw_colors(page):
    code = re.search(r'data-gtm_detail_id="([^"]+)"', page)
    code = code.group(1) if code else None
    out = {}
    for m in re.finditer(r'<li\s*class="js-ordering-style"([^>]*)>(.*?)</li>', page, re.S):
        attrs, inner = m.group(1), m.group(2)
        if not re.search(r'style"\s*>\s*Colou?r', inner):
            continue
        nm = re.search(r'styleitem">([^<]+)<', inner)
        ic = re.search(r'data-styleitemcode="([^"]+)"', attrs)
        th = re.search(r'data-stylethumb="([^"]+)"', attrs)
        if not nm:
            continue
        name = html.unescape(nm.group(1)).strip()
        url = html.unescape(th.group(1)) if th else (
            "https://img.tacklewarehouse.com/watermark/rs.php?path=%s-%s-1.jpg" % (code, ic.group(1)) if code and ic else None)
        if url and name not in out:
            out[name] = url
    return out


def shopify_colors(url):
    p = urlparse(url)
    handle = re.search(r"/products/([^/?#]+)", p.path)
    base = "%s://%s" % (p.scheme, p.netloc)
    prods = []
    if handle:
        try:
            prods = [json.loads(get(base + "/products/%s.json" % handle.group(1)))["product"]]
        except Exception:
            prods = []
    out = {}
    for pr in prods:
        imgs = {i["id"]: i["src"] for i in pr.get("images", [])}
        for v in pr.get("variants", []):
            if v.get("image_id") in imgs:
                out.setdefault(v.get("option1") or v["title"], imgs[v["image_id"]])
    return out


def main():
    unc = set()
    for f in glob.glob(os.path.join(PIPE, "data", "items", "*.json")):
        i = json.load(open(f, encoding="utf-8"))
        if not i["color_confirmed"]:
            unc.add(i["model_slug"])
    os.makedirs(OUT, exist_ok=True)
    report = {}
    for f in sorted(glob.glob(os.path.join(PIPE, "data", "chart_verification", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        slug = d["model_slug"]
        if slug not in unc:
            continue
        url, host = d.get("chart_url") or "", urlparse(d.get("chart_url") or "").netloc
        mdir = os.path.join(OUT, slug)
        idx_path = os.path.join(mdir, "index.json")
        if os.path.exists(idx_path):
            report[slug] = len(json.load(open(idx_path))["colors"])
            continue
        try:
            if "tacklewarehouse" in host:
                cols = tw_colors(get(url))
            elif "6thsense" in host or "myshopify" in host:
                cols = shopify_colors(url)
            else:
                cols = {}
        except Exception as ex:
            print("ERR %s %s" % (slug, str(ex)[:80]))
            cols = {}
        if not cols:
            report[slug] = 0
            print("NONE %-45s %s" % (slug, host))
            continue
        os.makedirs(mdir, exist_ok=True)
        saved = []
        for n, (name, src) in enumerate(cols.items(), 1):
            fn = "%02d_%s.jpg" % (n, safe(name))
            try:
                data = get(src, binary=True)
                if len(data) < 1500:
                    continue
                open(os.path.join(mdir, fn), "wb").write(data)
                saved.append({"name": name, "file": fn, "src": src})
            except Exception as ex:
                print("  img ERR %s %s" % (name, str(ex)[:60]))
        json.dump({"model_slug": slug, "chart_url": url, "colors": saved}, open(idx_path, "w"), indent=1)
        report[slug] = len(saved)
        print("OK   %-45s %d colors" % (slug, len(saved)))
        sys.stdout.flush()
    print("models with images: %d / %d" % (sum(1 for v in report.values() if v), len(report)))


if __name__ == "__main__":
    main()
