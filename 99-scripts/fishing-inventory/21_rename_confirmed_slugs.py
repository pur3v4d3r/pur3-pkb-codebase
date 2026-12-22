#!/usr/bin/env python
"""21_rename_confirmed_slugs.py - drop '-unconfirmed' from item slugs where color_confirmed is true.
Updates every data file that mentions the slug (word-boundary safe), renames data/items files and
_attachments webp files, deletes the stale generated notes (no user edits allowed: aborts if any item
note has USER-NOTES text or user-owned fields set). Dry run by default; --apply to execute.
After --apply run: 02_merge_items.py --scope all, 19_derive_fields.py, 08_generate_notes.py, 09_audit_pkb.py.
ASCII-only output."""
import argparse, json, re, shutil, sys, time
from pathlib import Path
PIPE = Path(r"D:/01-projects/fishing-inventory/pipeline"); DATA = PIPE / "data"
VAULT = Path(r"D:/10_pur3v4d3r's-vault/9999-fishing-inventory"); ATT = VAULT / "_attachments" / "lures"
SCAN = ["items", "items_staging", "vision", "chart_verification", "color_match", "depth_staging", "derived"]
SCAN_FILES = ["image_audit.json", "session4_changes.json"]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); ap.add_argument("--all", action="store_true", help="also rename still-unconfirmed items (flag lives in frontmatter color_confirmed)"); a = ap.parse_args()
    items = {}
    for f in (DATA / "items").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8")); items[d["item_slug"]] = d
    ren = {}
    for s, d in items.items():
        if (d.get("color_confirmed") or a.all) and "-unconfirmed" in s:
            ren[s] = s.replace("-unconfirmed", "", 1)
    taken = set(items) | set(ren.values())
    bad = [(o, n) for o, n in ren.items() if n in items]
    if bad or len(set(ren.values())) != len(ren):
        print("COLLISION", bad[:5]); sys.exit(1)
    # abort if user edits exist
    import yaml
    for s in ren:
        for p in VAULT.glob("lures/*/%s.md" % s):
            t = p.read_text(encoding="utf-8"); fm = yaml.safe_load(t.split("---")[1])
            m = re.search(r"USER-NOTES-START -->\s*(.*?)\s*<!-- USER-NOTES-END", t, re.S)
            if (m and m.group(1).strip()) or fm.get("storage_location") or fm.get("confidence_bait") or fm.get("condition_notes") != next(iter([items[s].get("condition_notes", "")])):
                print("USER EDITS in", p.name, "- aborting"); sys.exit(2)
    print("renames:", len(ren))
    if not a.apply:
        for o, n in list(ren.items())[:5]: print(" ", o, "->", n)
        return
    stamp = time.strftime("%Y%m%d%H%M%S"); bk = PIPE / "scratch" / ("rename21_backup_" + stamp)
    for d in SCAN:
        if (DATA / d).exists(): shutil.copytree(DATA / d, bk / "data" / d)
    shutil.copytree(VAULT, bk / "vault", ignore=shutil.ignore_patterns("_attachments"))
    # one combined regex, longest first
    keys = sorted(ren, key=len, reverse=True)
    rx = re.compile(r"(?<![a-z0-9-])(" + "|".join(re.escape(k) for k in keys) + r")(?=-actual|-official|[^a-z0-9-]|$)")
    sub = lambda t: rx.sub(lambda m: ren[m.group(1)], t)
    changed = 0
    files = [f for d in SCAN if (DATA / d).exists() for f in (DATA / d).rglob("*") if f.is_file() and f.suffix in (".json", ".md", ".jsonl")]
    files += [DATA / x for x in SCAN_FILES if (DATA / x).exists()]
    for f in files:
        t = f.read_text(encoding="utf-8"); n = sub(t)
        if n != t: f.write_text(n, encoding="utf-8"); changed += 1
    for o, n in ren.items():                       # rename data/items + staging files
        for p in list((DATA / "items").glob(o + ".json")) + list((DATA / "items_staging").rglob(o + ".json")):
            p.rename(p.with_name(n + ".json"))
    wr = 0
    for o, n in ren.items():                       # webp
        for p in ATT.glob(o + "-actual*.webp"):
            p.rename(p.with_name(p.name.replace(o, n, 1))); wr += 1
        for p in ATT.glob(o + "-official*.webp"):
            p.rename(p.with_name(p.name.replace(o, n, 1))); wr += 1
    dn = 0
    for o in ren:                                  # stale generated notes (regenerated under the new name)
        for p in VAULT.glob("lures/*/%s.md" % o): p.unlink(); dn += 1
    print("files rewritten %d, webp renamed %d, old notes deleted %d, backup %s" % (changed, wr, dn, bk))
if __name__ == "__main__": main()
