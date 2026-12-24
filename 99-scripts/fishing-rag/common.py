"""common.py - shared helpers for the fishing-vault RAG system (Phase 5b).
Design (from rag-architecture-expert + nlp-llm-integration-expert prompts): section-aware chunking with a metadata header, hybrid retrieval
(dense bge-m3 + BM25, reciprocal-rank fusion), a STRUCTURED facts table for filters/scoring, and a citation-gated generator.
Index lives OUTSIDE the repo (INDEX_DIR). Private notes (_private/) are indexed only with build_index.py --private. ASCII prints."""
import json
import math
import re
import urllib.request
from pathlib import Path

import yaml

VAULT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
INDEX_DIR = Path(r"D:\01-projects\fishing-inventory\rag_index")
OLLAMA = "http://localhost:11434"
EMBED_MODEL = "bge-m3"
ANSWER_MODEL = "qwen3.8:27b"
SKIP_DIRS = {"_attachments", "_templates", "_scripts", "__fishing-inventory-mini-vault-codebase-packs",
             "reports-and-reference-notes-by-gemeini-neon-high-thinking"}  # AI-written reports: kept out of the index so answers stay grounded in cited notes
SKIP_TYPES = {"dashboard", "template"}
SEASONS = ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"]
CLARITIES = ["clear", "stained", "tannic", "muddy"]
FENCE = re.compile(r"^```.*?^```", re.S | re.M)
FM = re.compile(r"^---\n(.*?)\n---\n", re.S)


def post(path, body, timeout=900):
    req = urllib.request.Request(OLLAMA + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def embed(texts):
    """bge-m3 via Ollama; returns list of vectors (L2-normalised later by the caller)."""
    return post("/api/embed", {"model": EMBED_MODEL, "input": texts})["embeddings"]


def chat(system, user, model=ANSWER_MODEL, schema=None, temperature=0.2, num_predict=1800, num_ctx=12288, seed=7):
    body = {"model": model, "stream": False, "think": False,
            "options": {"temperature": temperature, "seed": seed, "num_ctx": num_ctx, "num_predict": num_predict},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if schema:
        body["format"] = schema
    return post("/api/chat", body)["message"]["content"]


def tokens(text):
    return re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", text.lower())


def parse_note(path):
    t = path.read_text(encoding="utf8", errors="replace")
    m = FM.match(t)
    fm = {}
    if m:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            fm = {}
        t = t[m.end():]
    return fm, t


def iter_notes(include_private=False):
    for p in sorted(VAULT.rglob("*.md")):
        rel = p.relative_to(VAULT).parts
        if any(d in SKIP_DIRS for d in rel[:-1]) or p.name.startswith("_"):
            continue
        if rel[0] == "_private":
            if not include_private or rel[-1].startswith("_") or "tasks" in rel:
                continue
        yield p


def clean_body(t):
    t = FENCE.sub("", t)
    t = re.sub(r"!\[\[[^\]]*\]\]", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"^\s*>\s?(\[![^\]]*\][+-]?)?\s?", "", t, flags=re.M)
    t = re.sub(r"\[\*\*([^\]*]+)\*\*::\s*(.*?)\]", r"\1: \2", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def note_title(fm, path):
    al = fm.get("aliases")
    return (al[0] if isinstance(al, list) and al else None) or path.stem


def facet_header(fm, path):
    parts = [note_title(fm, path), "(" + str(fm.get("type", "note")) + ")"]
    for k in ("category", "subcategory", "family", "brand", "seasons", "clarities", "cover", "depth_mode", "color_family", "inventory_status"):
        v = fm.get(k)
        if v not in (None, "", []):
            parts.append("%s=%s" % (k, ",".join(map(str, v)) if isinstance(v, list) else v))
    return " ".join(parts)


def chunk_note(path, max_chars=1700):
    fm, body = parse_note(path)
    if fm.get("type") in SKIP_TYPES:
        return []
    body = clean_body(body)
    header = facet_header(fm, path)
    secs, cur_h, cur = [], "", []
    for ln in body.split("\n"):
        if re.match(r"^#{1,4}\s", ln):
            if cur:
                secs.append((cur_h, "\n".join(cur).strip()))
            cur_h, cur = ln.lstrip("# ").strip(), []
        else:
            cur.append(ln)
    if cur:
        secs.append((cur_h, "\n".join(cur).strip()))
    out = []
    for h, txt in secs:
        if len(txt) < 40:
            continue
        paras, buf = txt.split("\n\n"), ""
        pieces = []
        for pr in paras:
            if len(buf) + len(pr) > max_chars and buf:
                pieces.append(buf); buf = ""
            buf += pr + "\n\n"
        if buf.strip():
            pieces.append(buf)
        for i, pc in enumerate(pieces):
            out.append({"note": path.stem, "path": str(path.relative_to(VAULT)).replace("\\", "/"), "type": fm.get("type", "note"),
                        "title": note_title(fm, path), "heading": h, "text": pc.strip(), "header": header,
                        "private": path.relative_to(VAULT).parts[0] == "_private"})
    return out


class BM25:
    def __init__(self, docs, k1=1.4, b=0.75):
        self.k1, self.b = k1, b
        self.tf = [self._tf(d) for d in docs]
        self.len = [sum(t.values()) for t in self.tf]
        self.avg = sum(self.len) / max(1, len(self.len))
        df = {}
        for t in self.tf:
            for w in t:
                df[w] = df.get(w, 0) + 1
        n = len(docs)
        self.idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}

    @staticmethod
    def _tf(doc):
        d = {}
        for w in tokens(doc):
            d[w] = d.get(w, 0) + 1
        return d

    def scores(self, query):
        q = tokens(query)
        out = []
        for t, L in zip(self.tf, self.len):
            s = 0.0
            for w in q:
                f = t.get(w)
                if f:
                    s += self.idf.get(w, 0) * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * L / self.avg))
            out.append(s)
        return out
