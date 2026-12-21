#!/usr/bin/env python
"""Attach retailer reference photos ('official') to items with a confirmed colorway name.
Matches item color -> reference color by normalized name within the model's usable swatch set.
Writes <item_slug>-official.webp into _attachments/lures (gitignored), sets images.official/official_source_url/
official_verified in data/items. Idempotent. ASCII-only prints."""
import glob, json, os, re
from PIL import Image

PIPE = r"D:\01-projects\fishing-inventory\pipeline"
ATT = r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory\_attachments\lures"
SW = os.path.join(PIPE, "data", "swatches")
norm = lambda s: re.sub(r"[^a-z0-9]+", "", s.lower())


def main():
    usable = set(json.load(open(os.path.join(SW, "_usable.json"))))
    idx = {m: json.load(open(os.path.join(SW, m, "index.json"))) for m in usable}
    n = miss = 0
    for f in sorted(glob.glob(os.path.join(PIPE, "data", "items", "*.json"))):
        i = json.load(open(f, encoding="utf-8"))
        if not i["color_confirmed"] or i["model_slug"] not in usable:
            continue
        meta = idx[i["model_slug"]]
        hit = next((c for c in meta["colors"] if norm(c["name"]) == norm(i["color"])), None)
        if not hit:
            miss += 1
            continue
        out = "%s-official.webp" % i["item_slug"]
        im = Image.open(os.path.join(SW, i["model_slug"], hit["file"])).convert("RGB")
        im.thumbnail((900, 700))
        q = 82
        while True:
            im.save(os.path.join(ATT, out), "WEBP", quality=q)
            if os.path.getsize(os.path.join(ATT, out)) <= 150_000 or q <= 40:
                break
            q -= 10
        i["images"]["official"] = out
        i["images"]["official_source_url"] = meta["chart_url"]
        i["images"]["official_verified"] = True
        json.dump(i, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        n += 1
    print("official photos attached: %d, confirmed-but-no-name-match: %d" % (n, miss))


if __name__ == "__main__":
    main()
