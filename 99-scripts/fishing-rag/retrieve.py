"""retrieve.py - hybrid retrieval over the index: dense (bge-m3 cosine) + BM25, fused with reciprocal-rank fusion (k=60),
optional note-type filter, at most `per_note` chunks per note for diversity."""
import json

import numpy as np

import common as C


class Index:
    def __init__(self):
        self.chunks = json.loads((C.INDEX_DIR / "chunks.json").read_text(encoding="utf8"))
        self.vecs = np.load(C.INDEX_DIR / "vectors.npy")
        self.facts = json.loads((C.INDEX_DIR / "facts.json").read_text(encoding="utf8"))
        self.bm = C.BM25([c["header"] + " " + c["heading"] + " " + c["text"] for c in self.chunks])

    def search(self, query, k=8, types=None, notes=None, per_note=2, pool=40):
        q = np.array(C.embed([query])[0], dtype="float32")
        q /= np.linalg.norm(q) + 1e-9
        dense = self.vecs @ q
        sparse = np.array(self.bm.scores(query))
        ok = np.array([(not types or c["type"] in types) and (not notes or c["note"] in notes) for c in self.chunks])
        fused = np.zeros(len(self.chunks))
        for sc in (dense, sparse):
            s = np.where(ok, sc, -1e9)
            for r, i in enumerate(np.argsort(-s)[:pool]):
                if ok[i]:
                    fused[i] += 1.0 / (60 + r + 1)
        out, seen = [], {}
        for i in np.argsort(-fused):
            if fused[i] <= 0 or len(out) >= k:
                break
            c = self.chunks[i]
            if seen.get(c["note"], 0) >= per_note:
                continue
            seen[c["note"]] = seen.get(c["note"], 0) + 1
            out.append({**c, "score": float(fused[i]), "dense": float(dense[i])})
        return out
