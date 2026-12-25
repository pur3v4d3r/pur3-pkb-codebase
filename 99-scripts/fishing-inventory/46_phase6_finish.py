#!/usr/bin/env python3
"""46_phase6_finish.py - Phase 6 A7: unlink missing notes, rewrite report links, write the LLM link list and the MOC,
then audit. Safe to re-run. ASCII-only prints."""
import importlib, re
from collections import Counter

s = importlib.import_module("41_phase6_seeds")
links = importlib.import_module("42_phase6_links")
MV = s.VAULT / "9999-fishing-inventory"
NOTES = MV / "permanent-notes"
have = {p.stem for p in NOTES.glob("*.md")}
planned = set(s.all_terms())
missing = planned - have
known = {k: v for k, v in links.targets().items() if v not in missing}
LINK = re.compile(r"\[\[([^\]\[|]+?)(?:(\\?\|)([^\]\[]*))?\]\]")


def relink(text, keep_unknown):
    """Point links at real filenames; escape the alias pipe inside table rows."""
    def line_fix(line):
        def sub(m):
            target, label = m.group(1).strip(), (m.group(3) or m.group(1)).strip()
            if target.startswith("#") or "#" in target:
                return m.group(0)
            hit = known.get(links.k(target))
            if not hit:
                return m.group(0) if keep_unknown else label
            if label == hit:
                return f"[[{hit}]]"
            pipe = "\\|" if line.lstrip().startswith("|") else "|"
            return f"[[{hit}{pipe}{label}]]"
        return LINK.sub(sub, line)

    out, fence = [], False
    for line in text.split("\n"):
        if re.match(r"^(> )?```", line):
            fence = not fence
            out.append(line)
        else:
            out.append(line if fence else line_fix(line))
    return "\n".join(out)


def rewrite(folder, keep_unknown):
    n = 0
    for f in sorted(folder.glob("*.md")):
        old = f.read_text(encoding="utf-8")
        new = relink(old, keep_unknown)
        if new != old:
            f.write_text(new, encoding="utf-8", newline="\n")
            n += 1
    return n


print("notes relinked", rewrite(NOTES, False))
print("reports relinked", rewrite(s.REPORTS, True))

groups = {}
group = None
for line in [l for f in sorted(s.P6.glob("A3*.md")) for l in f.read_text(encoding="utf-8").splitlines()]:
    if line.startswith("## "):
        group = line[3:].strip()
    elif line.startswith("- ") and line[2:].strip() in have:
        groups.setdefault(group, []).append(line[2:].strip())
listed = {x for v in groups.values() for x in v}
groups["from the winter bass reports"] = sorted(have - listed)

body = "".join(f"## {g.capitalize()}\n\n" + "\n".join(f"- [[{x}]]" for x in sorted(v)) + "\n\n" for g, v in groups.items() if v)
(MV / "fishing-wiki-links.md").write_text(
    "# Fishing permanent notes: link list\n\nWhen writing reports, link these concepts using the name exactly as written "
    "between the brackets (index: [[moc-fishing-permanent-notes]]), for example `[[florida-bass]]` or `[[florida-bass|Florida Bass]]`.\n\n" + body,
    encoding="utf-8", newline="\n")
(MV / "mocs" / "moc-fishing-permanent-notes.md").write_text(
    f"---\ntype: moc\ntags:\n- moc\n- fishing\naliases:\n- Fishing Permanent Notes\nstatus: seedling\ncertainty: provisional\n"
    f"created: '2026-12-24'\nmodified: '2026-12-24'\nlink-up: '[[moc-fishing-tackle-inventory]]'\n---\n# Fishing Permanent Notes\n\n"
    f"> [!abstract] {len(have)} concept notes. AI-generated from cited claims, report text and quoted web pages; provisional.\n\n"
    + body, encoding="utf-8", newline="\n")

# notes the writer left without outgoing links get two neighbours from their topic group (the audit requires them)
members = [sorted(v) for v in groups.values() if v]
for f in NOTES.glob("*.md"):
    t = f.read_text(encoding="utf-8")
    if len(set(re.findall(r"\[\[([^\]|\\]+)", t.split("\n---\n", 1)[-1]))) >= 2:
        continue
    g = next(g for g in members if f.stem in g)
    line = "**Same topic group:** " + " \u00b7 ".join(f"[[{g[(g.index(f.stem) + d) % len(g)]}]]" for d in (1, 2))
    t = t.replace("\n## Sources", f"\n{line}\n\n## Sources", 1) if "\n## Sources" in t else t.rstrip() + f"\n\n{line}\n"
    f.write_text(t, encoding="utf-8", newline="\n")
    print("added neighbours", f.stem)

stems = {p.stem.lower() for p in s.VAULT.rglob("*.md") if "node_modules" not in p.parts}
dead = Counter()
for f in list(NOTES.glob("*.md")) + list(s.REPORTS.glob("*.md")):
    text = re.sub(r"(?ms)^(> )?```.*?^(> )?```", "", f.read_text(encoding="utf-8"))
    for m in LINK.finditer(text):
        t = m.group(1).strip().rstrip("\\")
        if t.lower() not in stems and "#" not in t:
            dead[(f.parent.name[:12], t)] += 1
print("notes", len(have), "| planned but missing", sorted(missing))
print("unresolved links: notes", sum(v for (p, _), v in dead.items() if p == "permanent-no"),
      "| reports", sum(v for (p, _), v in dead.items() if p != "permanent-no"))
print(sorted({t for _, t in dead})[:40])
