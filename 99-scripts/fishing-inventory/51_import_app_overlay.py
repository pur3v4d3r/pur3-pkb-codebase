#!/usr/bin/env python3
"""51_import_app_overlay.py - bring a Fishing Field phone backup (zip) into the vault (Phase 7, task 3.3).

Dry run by default; add --apply to write. Safe to run twice.
- edits to lures: quantity / inventory_status / condition_notes go into the note's frontmatter and my_notes into its
  USER-NOTES block; 08_generate_notes.py keeps all of those. A value changed in the vault since the phone's content
  pack was built is reported as a conflict and left alone.
- removed on the phone: marked inventory_status: retired. Nothing is ever deleted.
- added on the phone: one intake note each under _private/phone-intake/ (gitignored: free text may name private spots),
  photo in _attachments/intake/ (gitignored). Identifying them is a later pipeline job.
The zip is data from outside the vault: ids and slugs are checked before any path is built from them."""
import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

VAULT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
ID = re.compile(r"phone-[0-9a-f-]{36}\Z")
STATUSES = {"in-box", "needs-hooks", "needs-tuning", "restock", "lost", "retired", "wishlist"}
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
NOTES = re.compile(r"(<!-- USER-NOTES-START -->)(.*?)(<!-- USER-NOTES-END -->)", re.S)


def scalar(value):
    return yaml.safe_dump(value, default_flow_style=True, width=10 ** 9, allow_unicode=True).removesuffix("\n...\n").strip()


def current(text, field):
    if field == "my_notes":
        m = NOTES.search(text)
        return m.group(2).replace("\r", "").strip() if m else None
    fm = yaml.safe_load(FM.match(text).group(1)) or {}
    v = fm.get(field)
    return "" if v is None else str(v)


def clean(field, value):
    """The form a value takes once stored, so a second run recognises it."""
    value = value.replace("\r", "").strip()
    return value.replace("<!--", "< !--") if field == "my_notes" else value  # typed text can't close the notes block


def put(text, field, value):
    nl = "\r\n" if "\r\n" in text else "\n"
    if field == "my_notes":
        body = value.replace("\n", nl)
        return NOTES.sub(lambda m: m.group(1) + nl + body + nl + m.group(3), text, count=1)
    block = FM.match(text).group(0)
    # multi-line text stays on one quoted line (JSON strings are valid YAML)
    stored = json.dumps(value, ensure_ascii=False) if "\n" in value else scalar(int(value) if field == "quantity" else value)
    line = "%s: %s" % (field, stored)
    body = FM.match(text).group(1)
    # Replace exactly the span the YAML parser reads, so values spread over several lines leave nothing behind.
    for key, node in yaml.compose(body).value:
        if key.value == field:
            old = body[key.start_mark.index:node.end_mark.index]
            new_body = body[:key.start_mark.index] + line + old[len(old.rstrip()):] + body[node.end_mark.index:]
            break
    else:
        new_body = body + nl + line
    return text.replace(block, block.replace(body, new_body, 1), 1)


def valid(field, value):
    if field == "quantity":
        return value.isdigit() and int(value) < 10000
    if field == "inventory_status":
        return value in STATUSES
    return field in ("condition_notes", "my_notes") and len(value) < 10000


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("backup")
    ap.add_argument("--apply", action="store_true", help="write the changes (default: only list them)")
    ap.add_argument("--vault", type=Path, default=VAULT)
    args = ap.parse_args()
    vault = args.vault
    lures = {p.stem: p for p in (vault / "lures").rglob("*.md")}
    done, conflicts, skipped = [], [], []

    with zipfile.ZipFile(args.backup) as z:
        data = json.loads(z.read("overlay.json"))
        if data.get("format") != 1:
            sys.exit("Unknown backup format")
        edits = list(data.get("item_edit", []))
        for d in data.get("deletion", []):
            edits = [e for e in edits if not (e["slug"] == d["slug"] and e["field"] == "inventory_status")]
            edits.append({"slug": d["slug"], "field": "inventory_status", "value": "retired", "base": None})

        texts = {}
        for e in edits:
            slug, field, value = e["slug"], e["field"], clean(e["field"], str(e["value"]))
            label = "%s %s" % (slug, field)
            if slug not in lures or not valid(field, value):
                skipped.append(label + " (unknown lure, field or value)")
                continue
            text = texts.get(slug) or lures[slug].read_bytes().decode("utf8")
            now = current(text, field)
            if now is None:
                skipped.append(label + " (note has no place for it)")
            elif now == value:
                continue  # already there
            elif e.get("base") is not None and now != str(e["base"]).strip():
                conflicts.append("%s: vault has %r, phone started from %r and set %r" % (label, now, e["base"], value))
            else:
                texts[slug] = put(text, field, value)
                done.append("%s: %r -> %r" % (label, now, value))

        intake, photos = vault / "_private" / "phone-intake", vault / "_attachments" / "intake"
        names = set(z.namelist())
        for n in data.get("new_item", []):
            if not ID.match(str(n.get("id", ""))):
                skipped.append("new lure with a bad id")
                continue
            photo = "%s.jpg" % n["id"]
            has_photo = "photos/" + photo in names
            title = " ".join(x for x in (n.get("brand"), n.get("model")) if x).strip() or "Unnamed lure"
            fm = {"type": "fishing-lure-intake", "tags": ["fishing", "fishing/intake"], "status": "seedling", "certainty": "speculative",
                  "created": str(n.get("created_at", ""))[:10], **{k: n.get(k) for k in ("brand", "model", "category", "color", "quantity", "barcode")}}
            note = "---\n%s---\n# %s\n\n> [!attention] Added on the phone\n> Not yet identified or checked.\n\n%s%s\n" % (
                yaml.safe_dump(fm, sort_keys=False, allow_unicode=True), title.replace("\n", " "),
                "![[%s]]\n\n" % photo if has_photo else "", str(n.get("notes", "")).replace("\r", ""))
            path = intake / (n["id"] + ".md")
            if path.exists():  # never overwrite a note that may have been worked on since; say what differs instead
                old = yaml.safe_load(FM.match(path.read_bytes().decode("utf8")).group(1)) or {}
                differs = [k for k in ("brand", "model", "category", "color", "quantity", "barcode") if old.get(k) != fm[k]]
                if has_photo and (photos / photo).exists() and (photos / photo).read_bytes() != z.read("photos/" + photo):
                    differs.append("photo")
                if differs:
                    conflicts.append("new lure %s was already imported; phone now differs in %s (edit %s by hand)" % (title, ", ".join(differs), path.name))
                if has_photo and not (photos / photo).exists():
                    done.append("missing photo: %s" % title)
                    if args.apply:
                        photos.mkdir(parents=True, exist_ok=True)
                        (photos / photo).write_bytes(z.read("photos/" + photo))
                continue
            done.append("new lure: %s%s" % (title, " (with photo)" if has_photo else ""))
            if args.apply:
                intake.mkdir(parents=True, exist_ok=True)
                path.write_text(note, encoding="utf8")
                if has_photo:
                    photos.mkdir(parents=True, exist_ok=True)
                    with z.open("photos/" + photo) as src, open(photos / photo, "wb") as dst:
                        shutil.copyfileobj(src, dst)

    if args.apply:
        for slug, text in texts.items():
            lures[slug].write_bytes(text.encode("utf8"))
    print("APPLIED" if args.apply else "DRY RUN (use --apply to write)")
    for head, rows in (("changes", done), ("conflicts, left alone", conflicts), ("skipped", skipped)):
        print("%s: %d" % (head, len(rows)))
        for r in rows:
            print("  " + r.encode("ascii", "replace").decode())
    if args.apply and texts:
        print("Next: python 08_generate_notes.py, then python 50_export_app_pack.py, then rebuild the app.")


if __name__ == "__main__":
    main()
