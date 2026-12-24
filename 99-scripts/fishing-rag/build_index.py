#!/usr/bin/env python3
"""build_index.py - build the RAG index for the fishing mini-vault.
Outputs to INDEX_DIR: chunks.json (text + metadata), vectors.npy (float32, L2-normalised), facts.json (structured models/techniques/items
table used for filters and trip scoring), manifest.json (hash of inputs so unchanged vaults are skipped).
Usage: python build_index.py [--private] [--force]   (--private also indexes _private/trips and spots: stays on this PC, index is outside git)"""
import hashlib
import json
import sys

import numpy as np

import common as C


def build_facts(include_private):
    models, items, techs, trips = {}, {}, {}, []
    for p in C.iter_notes(include_private):
        fm, _ = C.parse_note(p)
        t = fm.get("type")
        if t == "fishing-lure-model":
            models[fm["model_slug"]] = {k: fm.get(k) for k in ("model_slug", "brand", "model", "size_label", "category", "subcategory", "buoyancy", "seasons",
                                        "clarities", "cover", "depth_mode", "regional_fit_tannic", "regional_fit_stained", "regional_fit_clear")} | {"note": p.stem, "title": C.note_title(fm, p)}
        elif t == "fishing-lure":
            items.setdefault(fm.get("model_slug"), []).append({"color": fm.get("color"), "family": fm.get("color_family"), "qty": fm.get("quantity") or 0,
                                                              "status": fm.get("inventory_status"), "note": p.stem})
        elif t == "fishing-technique":
            techs[fm["technique_slug"]] = {k: fm.get(k) for k in ("technique_slug", "family", "flagship", "seasons", "clarities", "cover", "bait_classes")} | {"note": p.stem, "title": C.note_title(fm, p)}
        elif t == "fishing-trip":
            trips.append({k: fm.get(k) for k in ("date", "water", "clarity", "time_of_day", "fish_caught", "lures_used", "best_lure", "techniques_used", "best_technique")} | {"note": p.stem})
    for slug, m in models.items():
        its = items.get(slug, [])
        m["owned_qty"] = sum(i["qty"] for i in its if i["status"] in (None, "in-box"))
        m["colors"] = sorted({i["family"] for i in its if i.get("family")})
        m["item_notes"] = [i["note"] for i in its][:12]
    return {"models": models, "techniques": techs, "trips": trips}


def main():
    priv, force = "--private" in sys.argv, "--force" in sys.argv
    C.INDEX_DIR.mkdir(parents=True, exist_ok=True)
    chunks = []
    for p in C.iter_notes(priv):
        chunks += C.chunk_note(p)
    h = hashlib.sha256((C.EMBED_MODEL + str(priv) + "".join(c["text"] for c in chunks)).encode()).hexdigest()[:16]
    man = C.INDEX_DIR / "manifest.json"
    if not force and man.exists() and json.loads(man.read_text())["hash"] == h:
        print("index unchanged (%d chunks)" % len(chunks)); return
    vecs = []
    for i in range(0, len(chunks), 24):
        batch = [(c["header"] + "\n" + c["heading"] + "\n" + c["text"])[:3500] for c in chunks[i:i + 24]]
        vecs += C.embed(batch)
        print("embedded", min(i + 24, len(chunks)), "/", len(chunks))
    m = np.array(vecs, dtype="float32")
    m /= np.linalg.norm(m, axis=1, keepdims=True) + 1e-9
    np.save(C.INDEX_DIR / "vectors.npy", m)
    (C.INDEX_DIR / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf8")
    facts = build_facts(priv)
    (C.INDEX_DIR / "facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=1), encoding="utf8")
    man.write_text(json.dumps({"hash": h, "chunks": len(chunks), "private": priv, "embed_model": C.EMBED_MODEL,
                               "models": len(facts["models"]), "techniques": len(facts["techniques"]), "trips": len(facts["trips"])}))
    print("done: chunks %d, models %d, techniques %d, trips %d, private %s" % (len(chunks), len(facts["models"]), len(facts["techniques"]), len(facts["trips"]), priv))


main()
