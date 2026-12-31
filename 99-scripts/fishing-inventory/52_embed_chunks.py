#!/usr/bin/env python3
"""52_embed_chunks.py - add the advisor's search index to content.db (Phase 7, task 1.4). 50 runs it at the end of every export.
Indexes only what is already in the content pack, so nothing private can get in. Index, matrix and list pages are left out:
they answer "look at the matrix", not "tie this on". The phone embeds questions with the same model file.
Run with tools/litert-venv (needs litert-lm-api and pyyaml)."""
import array
import hashlib
import re
import sqlite3
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "fishing-rag"))
from common import clean_body  # noqa: E402

ROOT = Path(r"D:\01-projects\fishing-inventory")
DB = ROOT / "app_pack" / "content.db"
MODEL = ROOT / "models" / "embed" / "embeddinggemma-2-text-270m.litertlm"
CACHE = ROOT / "pipeline" / "data" / "embed_cache.sqlite"   # outside app_pack, which is bundled into the app
MAX_CHARS = 1700
KINDS = {"fishing-technique", "fishing-location", "fishing-lure-model", "fishing-catalog-bait", "permanent-note", "fishing-protocol"}
# guides and index pages mix explanation with tables and lists: only their prose is indexed
PROSE_ONLY = {"fishing-guide", "moc"}
SKIP_HEADINGS = re.compile(r"see also|visual|^where|from my box|related|colorways|connections|open questions|example baits|not yet sourced|role in my", re.I)
LINK_ITEM = re.compile(r"\s*(?:>\s*)?[-*] +\[\[")
NOT_PROSE = re.compile(r"\s*(?:>\s*)?(?:\||[-*] +\[\[)")
CITATION = re.compile(r"\(?\[(?:source|[\w.-]+\.(?:com|org|gov|net|edu))[^\]]*\]\([^)]*\)\)?")  # web addresses only waste the model's memory


def sections(body):
    heading, lines = "", []
    for line in body.split("\n") + ["# end"]:
        if re.match(r"#{1,4}\s", line):
            yield heading, lines
            heading, lines = line.lstrip("# ").strip(), []
        else:
            lines.append(line)


def chunks(kind, body):
    for heading, lines in sections(body):
        if kind in PROSE_ONLY:
            lines = [l for l in lines if not NOT_PROSE.match(l)]
        if kind == "fishing-protocol" and (not heading or heading.endswith(" protocols")):
            continue  # the page header is only the AI-generated warning; each guide carries its own label
        full = [l for l in lines if l.strip()]
        if not full or SKIP_HEADINGS.search(heading) or sum(bool(LINK_ITEM.match(l)) for l in full) > 0.6 * len(full):
            continue
        text = clean_body(CITATION.sub("", "\n".join(lines)))
        if len(text) < (150 if kind in PROSE_ONLY else 80):
            continue
        piece = ""
        for para in text.split("\n\n"):
            for part in (para[i:i + MAX_CHARS] for i in range(0, len(para), MAX_CHARS)):
                if piece and len(piece) + len(part) > MAX_CHARS:
                    yield heading, piece.strip()
                    piece = ""
                piece += part + "\n\n"
        if piece.strip():
            yield heading, piece.strip()


def main():
    import litert_lm
    db = sqlite3.connect(DB)
    db.executescript("""DROP TABLE IF EXISTS chunk; DROP TABLE IF EXISTS chunk_search;
        CREATE TABLE chunk (id INTEGER PRIMARY KEY, doc_slug TEXT NOT NULL REFERENCES doc(slug), heading TEXT, text TEXT NOT NULL,
          vector BLOB NOT NULL);   -- 768 little-endian float32, length 1
        CREATE VIRTUAL TABLE chunk_search USING fts5(text, content='', tokenize='porter unicode61');""")
    seen, rows = set(), []
    for slug, kind, title, body in db.execute("SELECT slug, kind, title, body FROM doc ORDER BY slug"):
        if kind in KINDS | PROSE_ONLY:
            for h, t in chunks(kind, body):
                if t not in seen:
                    seen.add(t)
                    rows.append((slug, title, h, t))
    cache = sqlite3.connect(CACHE)
    cache.execute("CREATE TABLE IF NOT EXISTS vec (key TEXT PRIMARY KEY, vector BLOB)")
    model_id = "%s:%d" % (MODEL.name, MODEL.stat().st_size)
    engine = None
    new = 0
    for n, (slug, title, heading, text) in enumerate(rows, 1):
        prompt = "title: %s | text: %s" % (" - ".join(x for x in (title, heading) if x and x != title), text)
        key = hashlib.sha256((model_id + prompt).encode("utf8")).hexdigest()
        hit = cache.execute("SELECT vector FROM vec WHERE key=?", (key,)).fetchone()
        if hit:
            blob = hit[0]
        else:
            if engine is None:
                engine = litert_lm.EmbeddingEngine(str(MODEL), backend=litert_lm.Backend.GPU(), cache_dir=tempfile.mkdtemp())
            vector = engine.compute_embedding(prompt, litert_lm.EmbeddingOptions(normalize=True)).embedding
            assert len(vector) == 768
            blob = array.array("f", vector).tobytes()
            cache.execute("INSERT INTO vec VALUES (?,?)", (key, blob))
            new += 1
            if new % 200 == 0:
                cache.commit()
                print("embedded %d (%d/%d)" % (new, n, len(rows)), flush=True)
        db.execute("INSERT INTO chunk VALUES (?,?,?,?,?)", (n, slug, heading, text, blob))
        db.execute("INSERT INTO chunk_search(rowid, text) VALUES (?,?)", (n, "%s %s %s" % (title, heading, text)))
    cache.commit()
    version = hashlib.sha256(("".join(r[3] for r in rows) + model_id + db.execute(
        "SELECT value FROM meta WHERE key='content_version'").fetchone()[0]).encode("utf8")).hexdigest()[:16]
    db.execute("UPDATE meta SET value=? WHERE key='content_version'", (version,))
    db.commit()
    db.execute("VACUUM")
    by_kind = dict(db.execute("SELECT d.kind, COUNT(*) FROM chunk c JOIN doc d ON d.slug=c.doc_slug GROUP BY d.kind"))
    print("index: %d chunks (%d newly embedded) %s, content.db %.1f MB" % (len(rows), new, by_kind, DB.stat().st_size / 1e6))
    if engine:
        engine.close()


main()
