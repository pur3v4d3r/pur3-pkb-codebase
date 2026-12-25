#!/usr/bin/env python3
"""47_visuals_llm.py - decision-flow data for technique notes: local model writes JSON, a second model judges each row
against the note text. Output: pipeline/data/visuals/<stem>.json. Usage: python 47_visuals_llm.py tech-slug [...] | --all"""
import importlib, json, re, sys

import visuals

s = importlib.import_module("41_phase6_seeds")
SYS = ("From this bass technique note, list 3 to 5 on-the-water situations and what to do, using only the note. situation: "
       "what the angler observes (max 40 characters). action: what to change or do (max 70 characters). Plain text.")
SCHEMA = s.obj({"flow": {"type": "array", "items": s.obj({"situation": s.STR, "action": s.STR})}})
JSYS = "For each numbered row, verdict 'ok' only if the note supports doing that action in that situation; otherwise 'bad'."
JSCHEMA = s.obj({"verdicts": {"type": "array", "items": s.obj({"n": {"type": "integer"},
                 "verdict": {"type": "string", "enum": ["ok", "bad"]}})}})


def run(path):
    body = re.sub(rf"(?s){visuals.START}.*?{visuals.END}", "", path.read_text(encoding="utf-8"))
    ctx = "\n".join(m.group(0) for h in ("Retrieve and presentation", "Common mistakes", "Conditions")
                    for m in [re.search(rf"(?ms)^## {h}.*?(?=^## |\Z)", body)] if m)
    ctx = re.sub(r"\(?https?://\S+|\[[^\]]*\]\(\)", "", ctx)[:14000]
    flow = s.chat(s.WRITER, SYS, ctx, SCHEMA, 900)["flow"][:5]
    rows = "\n".join(f"{n}. If {r['situation']}: {r['action']}" for n, r in enumerate(flow))
    ok = {v["n"] for v in s.chat(s.JUDGE, JSYS, f"NOTE:\n{ctx}\n\nROWS:\n{rows}", JSCHEMA, 900)["verdicts"] if v["verdict"] == "ok"}
    kept = [r for n, r in enumerate(flow) if n in ok]
    out = visuals.DATA / "visuals" / f"{path.stem}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"flow": kept, "rejected": [r for n, r in enumerate(flow) if n not in ok]}, indent=1), encoding="utf-8")
    print(f"{path.stem}: kept {len(kept)}/{len(flow)}", flush=True)


TSYS = ("Summarise the guide as a small tree for a bass angler. root: the topic (max 40 characters). 2 to 4 branches, each "
        "with a label (max 30 characters) and 2 to 3 leaves (max 60 characters each). Use only what the guide says. Plain text.")


def run_guide(path):
    ascii_mod = importlib.import_module("45_phase6_ascii")
    body = re.sub(rf"(?s){visuals.START}.*?{visuals.END}", "", path.read_text(encoding="utf-8"))
    body = re.sub(r"(?ms)^```.*?^```|\(?https?://\S+", "", body)[:14000]
    d = s.chat(s.WRITER, TSYS, body, ascii_mod.SCHEMA, 900)
    leaves = [(b, leaf) for b in d["branches"] for leaf in b["leaves"]]
    rows = "\n".join(f"{n}. {b['label']}: {leaf}" for n, (b, leaf) in enumerate(leaves))
    bad = {v["n"] for v in s.chat(s.JUDGE, "Verdict 'bad' for any row the guide does not support, else 'ok'.",
                                  f"GUIDE:\n{body}\n\nROWS:\n{rows}", JSCHEMA, 1500)["verdicts"] if v["verdict"] == "bad"}
    for b in d["branches"]:
        b["leaves"] = [leaf for n, (bb, leaf) in enumerate(leaves) if bb is b and n not in bad]
    tree = ascii_mod.draw(d) if any(b["leaves"] for b in d["branches"]) else ""
    out = visuals.DATA / "visuals" / f"{path.stem}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"tree": tree, "rejected": len(bad)}, indent=1), encoding="utf-8")
    print(f"{path.stem}: tree rows {len(leaves) - len(bad)}/{len(leaves)}", flush=True)


if __name__ == "__main__":
    files = sorted((visuals.VAULT / "techniques").rglob("tech-*.md"))
    for f in files + sorted((visuals.VAULT / "guides").glob("*.md")):
        if f.stem.startswith("template-") or f.stem == "guide-conditions-matrix":
            continue
        if "--all" in sys.argv or f.stem in sys.argv:
            try:
                (run if f.stem.startswith("tech-") else run_guide)(f)
            except Exception as e:
                print(f"{f.stem}: ERROR {type(e).__name__}: {str(e)[:100]}", flush=True)
