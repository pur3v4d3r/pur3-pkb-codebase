#!/usr/bin/env python3
"""visuals.py - Phase 6 Part B: visual blocks for fishing notes, drawn by code from note data.

apply(rel_path, text) returns the note with a '## Visual summary' block (replacing an earlier one). Called by
08_generate_notes.write() so visuals survive regeneration. Model-written content (technique decision flow only) comes from
pipeline/data/visuals/<stem>.json, produced and judged by 47_visuals_llm.py.
Usage: python visuals.py NOTE.md [...]
"""
import json, re, sys
from pathlib import Path

import yaml

VAULT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
DATA = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
START, END = "<!-- VISUALS-START -->", "<!-- VISUALS-END -->"
PHASES = ["pre-spawn", "spawn", "post-spawn", "summer", "fall", "winter"]
CLAR = ["tannic", "stained", "muddy", "clear"]


def fence(lang, body):
    return f"```{lang}\n{body.rstrip()}\n```"


def box(title, rows, width=62):
    out = ["┌" + "─" * width + "┐", "│ " + title[: width - 2].ljust(width - 2) + " │", "├" + "─" * width + "┤"]
    for k, v in rows:
        words, line = str(v).split(), ""
        lines = []
        for w in words:
            if line and len(line) + len(w) + 1 > width - 16:
                lines.append(line)
                line = w
            else:
                line = f"{line} {w}".strip()
        lines.append(line or "-")
        for i, l in enumerate(lines):
            out.append("│ " + (k if i == 0 else "").ljust(12) + "  " + l[: width - 16].ljust(width - 16) + " │")
    return "\n".join(out + ["└" + "─" * width + "┘"])


def depth_strip(lo, hi, top=20):
    cells = "".join("█" if lo <= i + 0.5 <= hi else "·" for i in range(top))
    return (f"Depth (ft)  0    5    10   15   20\n            |{'    |' * 4}\n"
            f"            {cells}\n            {lo} to {hi} ft" + (" (scale stops at 20)" if hi > top else ""))


def marks(all_values, on):
    return "  ".join(("● " if v in (on or []) else "○ ") + v for v in all_values)


def chart(labels, series, stacked=False):
    body = "type: bar\nlabels: " + json.dumps(labels) + "\nseries:\n" + "".join(
        f"  - title: {json.dumps(t)}\n    data: {json.dumps(d)}\n" for t, d in series)
    return fence("chart", body + "beginAtZero: true\nwidth: 80%" + ("\nstacked: true" if stacked else ""))


def mm(s):
    return re.sub(r'["\[\]{}|<>`]', "", " ".join(str(s).split()))[:90]


def technique(stem, fm, body):
    lo, hi = fm.get("depth_min_ft"), fm.get("depth_max_ft")
    rows = [("Seasons", marks(PHASES, fm.get("seasons"))), ("Water", marks(CLAR, fm.get("clarities"))),
            ("Cover", ", ".join(fm.get("cover") or [])), ("Forage", ", ".join(fm.get("forage") or []))]
    art = box("WHEN TO THROW IT", rows)
    if lo is not None and hi is not None:
        art += "\n\n" + depth_strip(lo, hi)
    out = ["### When to throw it", fence("text", art)]
    side = DATA / "visuals" / f"{stem}.json"
    if side.exists():
        flow = json.loads(side.read_text(encoding="utf-8")).get("flow") or []
        if flow:
            g = ['flowchart LR', '  Q{"What are you seeing?"}']
            for i, s in enumerate(flow):
                g.append(f'  Q -->|"{mm(s["situation"])}"| A{i}["{mm(s["action"])}"]')
            out += ["### On the water", fence("mermaid", "\n".join(g)),
                    "*AI-drawn from this note's claims and checked by a second model.*"]
    out += ["### Is today a match?",
            fence("meta-bind", "INPUT[select(option(pre-spawn), option(spawn), option(post-spawn), option(summer), "
                               "option(fall), option(winter), title(Season)):filter_season]"),
            fence("meta-bind", "INPUT[select(option(tannic), option(stained), option(muddy), option(clear), "
                               "title(Water)):filter_clarity]"),
            fence("dataviewjs", """const c = dv.current();
const has = (a, v) => Array.from(a || []).includes(v);
const s = has(c.seasons, c.filter_season), w = has(c.clarities, c.filter_clarity);
dv.paragraph(`Season ${c.filter_season}: **${s ? "listed" : "not listed"}** | Water ${c.filter_clarity}: **${w ? "listed" : "not listed"}** for this technique.`);"""),
            "### Lures I own for it",
            fence("dataviewjs", """const cats = Array.from(dv.current().model_categories || []);
const models = dv.pages("#fishing/lure-model").where(p => cats.includes(p.subcategory) || cats.includes(p.category));
if (!models.length) dv.paragraph("No photographed models for this technique yet.");
else dv.table(["Model", "Lures", "Depth ft", "Buoyancy"], models.sort(p => p.total_quantity, "desc").map(p =>
  [p.file.link, p.total_quantity, `${p.depth_min_ft ?? "?"}-${p.depth_max_ft ?? "?"}`, p.buoyancy]));""")]
    return out, {"filter_season": (fm.get("seasons") or ["winter"])[0], "filter_clarity": (fm.get("clarities") or ["stained"])[0]}


def model(stem, fm, body):
    lo, hi = fm.get("depth_min_ft"), fm.get("depth_max_ft")
    rows = [("Type", fm.get("subcategory") or fm.get("category")), ("Length", f"{fm['length_in']} in" if fm.get("length_in") else "unknown"),
            ("Weight", f"{fm['weight_oz']} oz" if fm.get("weight_oz") else "unknown"), ("Buoyancy", fm.get("buoyancy") or "unknown"),
            ("Seasons", marks(PHASES, fm.get("seasons"))), ("Water", marks(CLAR, fm.get("clarities"))),
            ("In my box", f"{fm.get('total_quantity', 0)} lures, {fm.get('colorways_in_inventory', 0)} colorways")]
    art = box("SPEC CARD", rows)
    if lo is not None and hi is not None:
        art += "\n\n" + depth_strip(lo, hi)
    fam = {}
    for p in (VAULT / "lures").rglob(f"{stem}*.md"):
        y = front(p.read_text(encoding="utf-8"))[0]
        if y.get("model_slug") == stem:
            fam[y.get("color_family", "other")] = fam.get(y.get("color_family", "other"), 0) + int(y.get("quantity") or 0)
    out = ["### Spec card", fence("text", art)]
    if fam:
        keys = sorted(fam, key=lambda k: -fam[k])
        out += ["### Colors I carry", chart(keys, [("Lures", [fam[k] for k in keys])])]
    out += ["### Colorways", fence("dataviewjs", """const me = dv.current().model_slug;
const items = dv.pages("#fishing/lure").where(p => p.model_slug === me);
dv.table(["Colorway", "Family", "Qty", "Tannic", "Stained", "Clear"], items.sort(p => p.color_family).map(p =>
  [p.file.link, p.color_family, p.quantity, p.regional_fit_tannic, p.regional_fit_stained, p.regional_fit_clear]));""")]
    return out, {}


def item(stem, fm, body):
    ratings = json.loads((DATA / "derived" / "items.json").read_text(encoding="utf-8")).get(stem, {})
    scores = (ratings.get("regional_fit_nefl") or {}).get("scores") or {}
    labels = (ratings.get("regional_fit_nefl") or {}).get("labels") or {}
    if not scores:
        return [], {}
    bars = "\n".join(f"{k.ljust(8)} {'█' * (scores[k] * 6)}{'░' * (18 - scores[k] * 6)}  {labels.get(k, '')}"
                     for k in ("tannic", "stained", "clear") if k in scores)
    art = "REGIONAL FIT BY WATER COLOR (north Florida)\n\n" + bars
    return ["### Water fit", fence("text", art),
            "*General-practice rating from model traits and color family, not a tested result.*"], {}


def location(stem, fm, body):
    rows = [("System", fm.get("system") or "unknown"), ("County", ", ".join(fm.get("counties") or [])),
            ("Cover", ", ".join(fm.get("cover_tags") or []) or "none cited"), ("Cited facts", fm.get("claim_count", 0))]
    out = ["### Water profile", fence("text", box((fm.get("aliases") or [stem])[0].upper(), rows))]
    sec = re.search(r"(?ms)^## Connected and nearby waters\n(.*?)(?=^## |\Z)", body)
    near = re.findall(r"\[\[(loc-[^\]|\\]+)\\?\|?([^\]]*)\]\]", sec.group(1)) if sec else []
    if near:
        me = mm((fm.get("aliases") or [stem])[0])
        g = ["flowchart LR", f'  A["{me}"]'] + [f'  A --- N{i}["{mm(lbl or slug)}"]' for i, (slug, lbl) in enumerate(dict(near).items())]
        out += ["### Connected and nearby", fence("mermaid", "\n".join(g))]
    out += ["### Techniques that match this water's cover", fence("dataviewjs", """const cover = Array.from(dv.current().cover_tags || []);
const rows = dv.pages("#fishing/technique").array().map(p => [p, Array.from(p.cover || []).filter(c => cover.includes(c))])
  .filter(r => r[1].length).sort((a, b) => b[1].length - a[1].length).slice(0, 12);
if (!rows.length) dv.paragraph("No cited cover to match.");
else dv.table(["Technique", "Matching cover"], rows.map(r => [r[0].file.link, r[1].join(", ")]));""")]
    return out, {}


def season(stem, fm, body):
    phase = stem.replace("moc-season-", "")
    line = "  →  ".join(f"[{p.upper()}]" if p == phase else p for p in PHASES[:3]) + "\n  →  " + \
           "  →  ".join(f"[{p.upper()}]" if p == phase else p for p in PHASES[3:])
    fams = {}
    for p in (VAULT / "techniques").rglob("tech-*.md"):
        y = front(p.read_text(encoding="utf-8"))[0]
        if phase in (y.get("seasons") or []):
            fams[y.get("family", "other")] = fams.get(y.get("family", "other"), 0) + 1
    keys = sorted(fams, key=lambda k: -fams[k])
    out = ["### Where this sits in the year", fence("text", line)]
    if keys:
        out += ["### Techniques listed for this phase, by family", chart(keys, [("Techniques", [fams[k] for k in keys])])]
    out += [fence("dataviewjs", """const phase = dv.current().file.name.replace("moc-season-", "");
const t = dv.pages("#fishing/technique").where(p => Array.from(p.seasons || []).includes(phase));
dv.table(["Technique", "Water", "Depth ft"], t.sort(p => p.family).map(p =>
  [p.file.link, Array.from(p.clarities || []).join(", "), `${p.depth_min_ft ?? "?"}-${p.depth_max_ft ?? "?"}`]));""")]
    return out, {}


def catalog(stem, fm, body):
    slugs = fm.get("technique_slugs") or []
    tech = next((front(p.read_text(encoding="utf-8"))[0] for t in slugs
                 for p in (VAULT / "techniques").rglob(f"tech-{t}.md")), {})
    rows = [("Brand", fm.get("brand")), ("Line", fm.get("line")), ("Class", fm.get("bait_class")), ("Technique", ", ".join(slugs) or "-")]
    if tech:
        rows += [("Seasons", marks(PHASES, tech.get("seasons"))), ("Water", marks(CLAR, tech.get("clarities")))]
    art = box("CATALOG CARD (not yet inventoried)", rows)
    if tech.get("depth_min_ft") is not None and tech.get("depth_max_ft") is not None:
        art += "\n\n" + depth_strip(tech["depth_min_ft"], tech["depth_max_ft"])
    out = ["### Bait card", fence("text", art)]
    if tech:
        out.append("*Seasons, water and depth are those of the technique, not tested for this product.*")
    out += ["### Same category", fence("dataviewjs", """const me = dv.current();
dv.table(["Bait", "Brand", "Class"], dv.pages("#fishing/catalog").where(p => p.category === me.category && p.file.name !== me.file.name)
  .sort(p => p.brand).map(p => [p.file.link, p.brand, p.bait_class]));""")]
    return out, {}


def guide(stem, fm, body):
    if stem != "guide-conditions-matrix":
        side = DATA / "visuals" / f"{stem}.json"
        tree = json.loads(side.read_text(encoding="utf-8")).get("tree") if side.exists() else None
        if not tree:
            return [], {}
        return ["### At a glance", fence("text", tree), "*AI-summarised from this guide and checked by a second model.*"], {}
    grid = {}
    for sec in re.split(r"(?m)^## ", body)[1:]:
        name = sec.split("\n", 1)[0].strip()
        found = dict((w.lower(), int(n)) for w, n in re.findall(r"\*\*(\w+) water\*\* \((\d+) lures\)", sec))
        if found:
            grid[name] = found
    if not grid:
        return [], {}
    top = max(n for r in grid.values() for n in r.values()) or 1
    shade = lambda n: " ░▒▓█"[0 if not n else 1 + min(3, int(3.999 * n / top))] * 3
    cols = ["clear", "stained", "muddy", "tannic"]
    art = "LURES PER CONDITION".ljust(14) + "\n\n" + " " * 12 + "".join(c.ljust(12) for c in cols) + "\n"
    art += "\n".join(s.ljust(12) + "".join(f"{shade(r.get(c, 0))} {str(r.get(c, 0)).ljust(8)}" for c in cols) for s, r in grid.items())
    return ["### Coverage at a glance", fence("text", art),
            chart(list(grid), [(c.capitalize(), [grid[s].get(c, 0) for s in grid]) for c in cols])], {}


def front(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (yaml.safe_load(m.group(1)) or {}, m) if m else ({}, None)


KINDS = [("techniques/", "tech-", technique), ("models/", "", model), ("lures/", "", item), ("locations/", "loc-", location),
         ("seasons/", "moc-season-", season), ("guides/", "guide-", guide),
         ("guides/", "glossary-", guide), ("catalog/", "cat-", catalog)]


def apply(rel, text):
    rel = rel.replace("\\", "/")
    stem = rel.rsplit("/", 1)[-1][:-3]
    fn = next((f for d, pre, f in KINDS if rel.startswith(d) and stem.startswith(pre)), None)
    fm, m = front(text)
    if not fn or not m:
        return text
    body = re.sub(rf"(?s){START}.*?{END}\n*", "", text[m.end():])
    blocks, defaults = fn(stem, fm, body)
    if not blocks:
        return text
    head = m.group(1)
    old = VAULT / rel  # keep the angler's own picks when the generator rewrites the note
    prev = front(old.read_text(encoding="utf-8"))[0] if old.exists() else {}
    defaults = {k: prev.get(k, v) for k, v in defaults.items()}
    for k, v in defaults.items():
        if k not in fm:
            head += f"\n{k}: {v}"
    at = re.search(r"(?m)^## ", body)
    at = at.start() if at else len(body)
    block = f"{START}\n## Visual summary\n\n" + "\n\n".join(blocks) + f"\n{END}\n\n"
    return f"---\n{head}\n---\n" + body[:at] + block + body[at:]


if __name__ == "__main__":
    for a in sys.argv[1:]:
        p = Path(a).resolve()
        p.write_text(apply(str(p.relative_to(VAULT)), p.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
        print("ok", p.name)
