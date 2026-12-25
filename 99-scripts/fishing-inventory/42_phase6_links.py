#!/usr/bin/env python3
"""42_phase6_links.py - make wiki-links in generated permanent notes resolve by filename.

[[Florida Bass]] -> [[florida-bass|Florida Bass]] using the A1 triage mapping (merge/existing rows), planned Phase 6 names
and note files already in the vault. Links with no target become plain text. The seed 'Source:' line is removed (the seed
is JSON, not a note). Fenced code blocks are left alone. Safe to re-run.
Usage: python 42_phase6_links.py FOLDER [--dry-run]   ASCII-only prints.
"""
import re, sys
from pathlib import Path

VAULT = Path(r"D:\10_pur3v4d3r's-vault")
P6 = Path(r"D:\01-projects\fishing-inventory\pipeline\phase6")
LINK = re.compile(r"\[\[([^\]\[]*)\]\]")


def k(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def targets():
    known = {p.stem.lower(): p.stem for p in VAULT.rglob("*.md") if "node_modules" not in p.parts and "_pilot" not in str(p)}
    for line in [l for f in sorted(P6.glob("A3*.md")) for l in f.read_text(encoding="utf-8").splitlines()]:
        if line.startswith("- "):
            known.setdefault(line[2:].strip(), line[2:].strip())
    for line in (P6 / "A1_link_triage.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.split("|")]
        if len(c) > 5 and c[3] in ("new", "merge", "existing"):
            known.setdefault(c[4], c[4])
            for form in c[1].split(" / "):
                if c[3] != "new":
                    known[k(form)] = c[4]
    return known


def fix(text, known):
    stats = {"linked": 0, "plain": 0}

    def sub(m):
        inner = m.group(1)
        target, _, label = inner.partition("|")
        target, label = target.strip().rstrip("\\"), label.strip() or target.strip()
        hit = known.get(k(target))
        if not hit:
            stats["plain"] += 1
            return label
        stats["linked"] += 1
        return f"[[{hit}]]" if label == hit else f"[[{hit}|{label}]]"

    text = re.sub(r"(?m)^\*\*Source:\*\* \[\[[^\]]*synthetic-seed[^\]]*\]\]\n?", "", text)
    parts = re.split(r"(?ms)(^(?:> )?```.*?^(?:> )?```[ \t]*$)", text)
    return "".join(p if i % 2 else LINK.sub(sub, p) for i, p in enumerate(parts)), stats


if __name__ == "__main__":
    folder, dry = Path(sys.argv[1]), "--dry-run" in sys.argv
    known = targets()
    for f in sorted(folder.rglob("*.md")):
        old = f.read_text(encoding="utf-8")
        new, st = fix(old, known)
        new = re.sub(r"(?m)^domain: other$", "domain: fishing", new, count=1)
        new = re.sub(r"(?m)^  - other$", "  - fishing", new, count=1)
        if new != old and not dry:
            f.write_text(new, encoding="utf-8", newline="\n")
        print(f"{f.name}: linked={st['linked']} plain={st['plain']}".encode("ascii", "replace").decode())
