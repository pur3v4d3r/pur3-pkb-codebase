#!/usr/bin/env python3
"""50_export_app_pack.py - build the Android content pack (content.db + images/) from pipeline JSON and vault notes.
Public material only: nothing under _private/ is read. Output is outside the repo. Run: python 50_export_app_pack.py"""
import hashlib
import json
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "fishing-rag"))
from common import VAULT, clean_body, parse_note  # noqa: E402

DATA = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
OUT = Path(r"D:\01-projects\fishing-inventory\app_pack")
EMBED_PYTHON = Path(r"D:\01-projects\fishing-inventory\tools\litert-venv\Scripts\python.exe")
DOC_DIRS = ["lures", "models", "catalog", "techniques", "locations", "guides", "seasons", "permanent-notes", "protocols", "mocs"]
ROOT_DOCS = ["moc-fishing-tackle-inventory", "moc-region-north-florida"]  # index notes kept outside mocs/
SKIP_DOCS = {"guide-plugin-workflows", "guide-using-ai-and-quickadd", "template-trip-log"}  # Obsidian-only
EMBED = re.compile(r"!\[\[([^\]|]+\.(?:webp|png|jpe?g))(?:\\?\|[^\]]*)?\]\]", re.I)


def records(folder):
    return [json.loads(p.read_text(encoding="utf8")) for p in sorted((DATA / folder).glob("*.json")) if not p.name.startswith("_")]


def as_list(v):
    return [] if v in (None, "") else v if isinstance(v, list) else [v]


def reading_body(t):
    t = re.sub(r"^```(?:dataviewjs|dataview|meta-bind)[^\n]*\n.*?^```\s*?$", "", t, flags=re.S | re.M)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"</?span[^>]*>", "", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def load_notes():
    notes = {}
    for d in DOC_DIRS + [""]:
        for p in sorted((VAULT / d).rglob("*.md")) if d else [VAULT / (n + ".md") for n in ROOT_DOCS]:
            if p.stem in SKIP_DOCS or p.name.startswith("_"):
                continue
            fm, body = parse_note(p)
            if d == "locations" and fm.get("type") != "fishing-location":
                continue
            if p.stem in notes:
                raise SystemExit("duplicate note name: " + p.stem)
            h1 = re.search(r"^# (.+)$", body, re.M)
            aliases = as_list(fm.get("aliases"))
            title = h1.group(1).strip() if h1 else str(aliases[0]) if aliases else p.stem
            notes[p.stem] = {"fm": fm, "raw": body, "title": re.sub(r"<[^>]+>", "", title).removeprefix("MOC - "), "dir": d or "mocs", "aliases": aliases}
    return notes


def build(db, notes):
    db.executescript((HERE / "app_schema.sql").read_text(encoding="utf8"))
    ins = lambda table, row: db.execute("INSERT INTO %s VALUES (%s)" % (table, ",".join("?" * len(row))), row)
    tag = lambda table, key, kind, values: [db.execute("INSERT OR IGNORE INTO %s VALUES (?,?,?)" % table, (key, kind, str(v))) for v in as_list(values)]

    for m in records("models"):
        s, t, fm = m["model_slug"], m.get("tactics") or {}, notes[m["model_slug"]]["fm"]
        buoy = ((m.get("specs") or {}).get("buoyancy") or {}).get("value")
        ins("model", (s, m["brand"], m["model"], m.get("size_label"), m["category"], m.get("subcategory"), buoy, fm.get("depth_mode"),
                      t.get("retrieve"), t.get("line_rec"), t.get("rod_rec"), t.get("reel_ratio_rec"), t.get("knot_rec")))
        for kind, key in (("season", "season"), ("clarity", "water_clarity"), ("cover", "cover"), ("forage", "forage"), ("species", "target_species")):
            tag("model_tag", s, kind, t.get(key))

    for it in records("items"):
        s = it["item_slug"]
        n = notes[s]
        fm = n["fm"]
        mine = re.search(r"<!-- USER-NOTES-START -->(.*?)<!-- USER-NOTES-END -->", n["raw"], re.S)
        image = (it.get("images") or {}).get("actual")
        # the note's frontmatter wins for user-owned fields (same rule as 08), so vault and phone edits reach the app
        own = lambda k, d=None: fm[k] if fm.get(k) is not None else it.get(k, d)
        ins("item", (s, it["model_slug"], n["title"], it.get("color"), int(bool(it.get("color_confirmed"))), it.get("color_family"),
                     it.get("color_description"), own("quantity", 1), own("inventory_status"), own("condition_notes"),
                     it.get("id_confidence"), int(bool(it.get("needs_human_review"))), fm.get("regional_fit_tannic"),
                     fm.get("regional_fit_stained"), fm.get("regional_fit_clear"), image, mine.group(1).strip() if mine else ""))

    for c in records("catalog"):
        ins("catalog_line", (c["catalog_slug"], c["brand"], c["line"], c.get("category"), c.get("bait_class"), c.get("inventory_status")))
        for t in as_list(c.get("technique_slugs")):
            db.execute("INSERT OR IGNORE INTO catalog_technique VALUES (?,?)", (c["catalog_slug"], t))

    for t in records("techniques"):
        s = t["technique_slug"]
        fm = notes["tech-" + s]["fm"]
        ins("technique", (s, t["name"], t.get("family"), int(bool(t.get("flagship"))), t.get("summary")))
        for kind, key in (("season", "seasons"), ("clarity", "clarities"), ("cover", "cover"), ("bait_class", "bait_classes")):
            tag("technique_tag", s, kind, fm.get(key))

    for slug, n in notes.items():
        fm = n["fm"]
        if n["dir"] == "locations":
            ws = slug.removeprefix("loc-")
            ins("water", (ws, n["title"], ", ".join(map(str, as_list(fm.get("counties")))), fm.get("system"), int(fm.get("fishable") is not False), fm.get("access")))
            for cv in as_list(fm.get("cover_tags")):
                db.execute("INSERT OR IGNORE INTO water_cover VALUES (?,?)", (ws, cv))
        body = reading_body(n["raw"])
        kind = str(fm.get("type", "note"))
        ins("doc", (slug, kind, n["title"], body))
        for f in sorted(set(EMBED.findall(body))):
            ins("doc_image", (slug, f.strip()))
        tags = " ".join(map(str, as_list(fm.get("tags")) + n["aliases"]))
        # index pages list every lure name, so only their titles are searchable
        ins("search", (slug, kind, n["title"], tags.replace("/", " "), "" if n["dir"] == "mocs" else clean_body(body)))


def add_points(db):
    """Task 1.3 research: data/water_research/coords.json. Water-level coordinates of public waters only."""
    known = {r[0] for r in db.execute("SELECT slug FROM water")}
    for w in json.loads((DATA / "water_research" / "coords.json").read_text(encoding="utf8")):
        if w["slug"] not in known:
            raise SystemExit("coords for unknown water: " + w["slug"])
        for p in w.get("points", []):
            db.execute("INSERT INTO water_point VALUES (?,?,?,?,?)", (w["slug"], p["lat"], p["lon"], p.get("label"), p.get("source_url")))


def check(db, notes, images):
    one = lambda q: db.execute(q).fetchone()[0]
    expect = {"item": len(records("items")), "model": len(records("models")), "catalog_line": len(records("catalog")),
              "technique": len(records("techniques")), "water": sum(n["dir"] == "locations" for n in notes.values()), "doc": len(notes)}
    errors = ["%s: %d rows, expected %d" % (t, one("SELECT COUNT(*) FROM " + t), v) for t, v in expect.items() if one("SELECT COUNT(*) FROM " + t) != v]
    if db.execute("PRAGMA foreign_key_check").fetchall():
        errors.append("foreign key violations")
    wanted = {r[0] for r in db.execute("SELECT file FROM doc_image UNION SELECT image FROM item WHERE image IS NOT NULL")}
    errors += ["missing image: " + f for f in sorted(wanted - set(images))]
    purchases = VAULT / "_private" / "purchases.json"
    if purchases.exists() and one("SELECT COUNT(*) FROM doc WHERE body LIKE '%\"price_usd\"%:%'"):
        errors.append("purchase data found in docs")
    return errors, wanted


def main():
    notes = load_notes()
    images = {p.name: p for p in (VAULT / "_attachments").rglob("*") if p.is_file()}
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / "content.db.tmp"
    tmp.unlink(missing_ok=True)
    db = sqlite3.connect(tmp)
    build(db, notes)
    add_points(db)
    errors, wanted = check(db, notes, images)
    if errors:
        db.close()
        raise SystemExit("EXPORT FAILED\n" + "\n".join(errors[:30]))
    version = hashlib.sha256("\n".join(db.iterdump()).encode("utf8")).hexdigest()[:16]
    db.execute("INSERT INTO meta VALUES ('schema_version','1')")
    db.execute("INSERT INTO meta VALUES ('content_version',?)", (version,))
    db.commit()
    db.execute("VACUUM")
    counts = {t: db.execute("SELECT COUNT(*) FROM " + t).fetchone()[0] for t in ("item", "model", "catalog_line", "technique", "water", "doc")}
    db.close()
    tmp.replace(OUT / "content.db")
    img_out = OUT / "images"
    if img_out.exists():
        shutil.rmtree(img_out)
    img_out.mkdir()
    for f in wanted:
        shutil.copy2(images[f], img_out / f)
    size = sum(p.stat().st_size for p in img_out.iterdir()) + (OUT / "content.db").stat().st_size
    print("version", version, counts, "images", len(wanted), "size_mb", round(size / 1e6, 1), flush=True)
    # the advisor's search index, task 1.4; its own environment because it needs the on-device model library
    subprocess.run([str(EMBED_PYTHON), "-B", str(HERE / "52_embed_chunks.py")], check=True)


if __name__ == "__main__":
    main()
