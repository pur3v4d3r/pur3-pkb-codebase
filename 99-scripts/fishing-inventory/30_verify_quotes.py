#!/usr/bin/env python3
"""30_verify_quotes.py - Phase 4 P4-3b: re-fetch every cited URL in data/technique_cache/<slug>.json and check each claim's
quote appears verbatim (after whitespace/quote/case normalisation; '...' splits a quote into segments that must each match).
Annotates each claim with verified = yes | no | unfetchable and writes the file back (+ data/technique_cache/_verify_report.json).
Pages are untrusted text: parsed only, never executed. 1 request/second per host. ASCII-only prints.
Usage: python 30_verify_quotes.py [slug ...]"""
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

D = Path(r"D:\01-projects\fishing-inventory\pipeline\data\technique_cache")
LISTS = ["rigging", "gear", "retrieve", "mistakes", "north_florida", "conditions_claims"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
PAGES, LAST = {}, {}


def norm(t):
    t = html.unescape(t).lower()
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def fetch(url):
    if url in PAGES:
        return PAGES[url]
    host = urlparse(url).netloc
    wait = 1.0 - (time.time() - LAST.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    LAST[host] = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        raw = urllib.request.urlopen(req, timeout=25).read(3_000_000).decode("utf8", "replace")
        raw = re.sub(r"(?is)<(style)[^>]*>.*?</\1>", " ", raw)  # keep <script> text: many shops ship descriptions in JSON blobs
        raw = raw.replace("\\u2019", "'").replace("\\u2018", "'").replace("\\u201c", '"').replace("\\u201d", '"').replace("\\/", "/").replace("\\u0026", "&").replace("\\u003c", "<").replace("\\u003e", ">").replace("\\n", " ")
        txt = norm(re.sub(r"(?s)<[^>]+>", " ", raw))
    except Exception as e:
        txt = None
        print("  fetch fail", url[:70], str(e)[:40])
    PAGES[url] = txt
    return txt


def check(quote, page):
    segs = [norm(s) for s in re.split(r"\.\.\.|\u2026|\[\.\.\.\]", quote or "")]
    segs = [s for s in segs if len(s) >= 12]
    return bool(segs) and all(s in page for s in segs)


def rd(p):
    b = p.read_bytes()
    try:
        return b.decode("utf8")
    except UnicodeDecodeError:
        return b.decode("cp1252", "replace")  # some agents saved cp1252; rewritten as utf8 by the caller


def main():
    slugs = sys.argv[1:] or [p.stem for p in sorted(D.glob("*.json")) if not p.stem.startswith("_")]
    rep = {}
    for s in slugs:
        p = D / f"{s}.json"
        r = json.loads(rd(p))
        if any(c.get("verified") for k in LISTS for c in r.get(k, [])) and not sys.argv[1:]:
            continue  # already verified; pass slugs explicitly to re-check
        cnt = {"yes": 0, "no": 0, "unfetchable": 0}
        for k in LISTS:
            for c in r.get(k, []):
                url = c.get("url") or ""
                page = fetch(url) if url.startswith("http") else None
                v = "unfetchable" if page is None else ("yes" if check(c.get("quote"), page) else "no")
                c["verified"] = v
                cnt[v] += 1
        p.write_text(json.dumps(r, indent=2, ensure_ascii=False), encoding="utf8")
        rep[s] = cnt
        print(s, cnt)
    old = {}
    rp = D / "_verify_report.json"
    if rp.exists():
        old = json.loads(rp.read_text(encoding="utf8"))
    old.update(rep)
    rp.write_text(json.dumps(old, indent=2), encoding="utf8")


main()
