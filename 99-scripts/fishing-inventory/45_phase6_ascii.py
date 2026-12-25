#!/usr/bin/env python3
"""45_phase6_ascii.py - add one plain-text tree diagram per permanent note. The model returns a small outline as JSON and
this script draws it, so alignment and width are fixed by code. Skips notes already done. ASCII-only prints.
Usage: python 45_phase6_ascii.py FOLDER"""
import importlib, re, sys, textwrap
from pathlib import Path

s = importlib.import_module("41_phase6_seeds")
MARK = "<!-- ascii-tree -->"
SYS = ("Summarise the fishing note as a small tree for a bass angler. root: the concept (max 40 characters). 2 to 4 "
       "branches, each with a label (max 30 characters) and 2 to 3 leaves (max 60 characters each). Use only what the note "
       "says. Plain text, no markdown, no symbols. purpose: one sentence on what the tree shows.")
SCHEMA = s.obj({"purpose": s.STR, "root": s.STR, "branches": {"type": "array", "items": s.obj(
    {"label": s.STR, "leaves": {"type": "array", "items": s.STR}})}})


def clean(t):
    return re.sub(r"[\[\]`]", "", " ".join(str(t).split()))


def draw(d):
    out = [clean(d["root"]).upper()[:76], "\u2502"]
    br = [b for b in d["branches"] if b["leaves"]][:4]
    for i, b in enumerate(br):
        last = i == len(br) - 1
        out.append(("\u2514\u2500\u2500 " if last else "\u251c\u2500\u2500 ") + clean(b["label"])[:70])
        stem = "    " if last else "\u2502   "
        leaves = b["leaves"][:3]
        for j, leaf in enumerate(leaves):
            end = j == len(leaves) - 1
            wrapped = textwrap.wrap(clean(leaf), 68) or [""]
            out.append(stem + ("\u2514\u2500\u2500 " if end else "\u251c\u2500\u2500 ") + wrapped[0])
            out += [stem + ("    " if end else "\u2502   ") + w for w in wrapped[1:]]
        if not last:
            out.append("\u2502")
    return "\n".join(out)


def main(folder):
    for f in sorted(folder.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.search(r"(?m)^# (?!#)", text.split("\n---\n", 1)[-1])
        if MARK in text or not m or "## Core Explanation" not in text:
            continue
        core = text[text.index("## Core Explanation"):].split("## Sources")[0]
        try:
            d = s.chat(s.WRITER, SYS, core[:9000], SCHEMA, 900)
            block = f"{MARK}\n**At a glance:** {clean(d['purpose'])}\n\n```text\n{draw(d)}\n```\n\n"
        except Exception as e:
            print(f"{f.stem}: ERROR {type(e).__name__}".encode("ascii", "replace").decode())
            continue
        pos = len(text) - len(text.split("\n---\n", 1)[-1]) + m.start()
        f.write_text(text[:pos] + block + text[pos:], encoding="utf-8", newline="\n")
        print(f"{f.stem}: ok", flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
