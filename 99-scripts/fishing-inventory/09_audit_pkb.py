#!/usr/bin/env python3
"""
09_audit_pkb.py - Fishing inventory pipeline, Stage 9 (Session 7): QA audit of the generated PKB folder.

Read-only. Checks 9999-fishing-inventory/ against data/models + data/items + SCHEMA.json:
  1 YAML frontmatter validity            6 portable-folder test (no ../, drive paths, md links to files)
  2 unresolved wiki-links / embeds       7 duplicate aliases / duplicate basenames
  3 orphan check (2+ in, 2+ out)         8 Dataview inline-field integrity
  4 enum checks vs SCHEMA.json           9 depth audit (thin models, missing tactics/specs)
  5 frontmatter vs JSON drift
Writes QA_REPORT.md into the pipeline workdir. Exit code 1 if any ERROR-level finding. ASCII-only prints.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

PIPE = Path(r"D:\01-projects\fishing-inventory\pipeline")
VAULT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
DATA = PIPE / "data"
SKIP_DIRS = {"_attachments", "_private", "_templates", "_scripts",
             "reports-and-reference-notes-by-gemeini-neon-high-thinking"}  # user-authored Gemini reports: not generated, not audited
USER_OWNED = {"quantity", "inventory_status", "storage_location", "confidence_bait", "condition_notes"}
THIN_WORDS = 600  # model-note body word floor for the depth audit

FENCE = re.compile(r"^```.*?^```", re.S | re.M)
WIKI = re.compile(r"(!?)\[\[([^\]\n]+?)\]\]")
INLINE_FIELD = re.compile(r"^\[\*\*([^\]*]+)\*\*::(.*)$")


def strip_code(t):
    return FENCE.sub("", t)


def split_fm(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    return m.group(1), text[m.end():]


def main():
    findings = []  # (level, check, file, msg)

    def add(level, check, f, msg):
        findings.append((level, check, str(f), msg))

    schema = json.loads((PIPE / "SCHEMA.json").read_text(encoding="utf8"))["$defs"]
    enums = {k: set(v["enum"]) for k, v in schema.items() if isinstance(v, dict) and "enum" in v}

    models = {json.loads(p.read_text(encoding="utf8"))["model_slug"]: json.loads(p.read_text(encoding="utf8"))
              for p in sorted((DATA / "models").glob("*.json"))}
    items = {json.loads(p.read_text(encoding="utf8"))["item_slug"]: json.loads(p.read_text(encoding="utf8"))
             for p in sorted((DATA / "items").glob("*.json"))}

    notes = {}  # rel posix path -> dict(fm, body, text)
    for p in sorted(VAULT.rglob("*.md")):
        rel = p.relative_to(VAULT)
        if rel.parts[0] in SKIP_DIRS:
            continue
        text = p.read_text(encoding="utf8")
        raw, body = split_fm(text)
        fm = None
        if raw is None:
            add("INFO", "yaml", rel, "no frontmatter (user-authored file, links not audited)")
        else:
            try:
                fm = yaml.safe_load(raw)
                if not isinstance(fm, dict):
                    add("ERROR", "yaml", rel, "frontmatter is not a mapping")
                    fm = None
            except yaml.YAMLError as e:
                add("ERROR", "yaml", rel, "YAML parse error: " + str(e).replace("\n", " ")[:120])
        notes[rel.as_posix()] = {"path": p, "rel": rel, "fm": fm or {}, "body": body, "text": text}

    base_to_notes = defaultdict(list)
    for k, n in notes.items():
        base_to_notes[n["rel"].stem.lower()].append(k)
    for b, ks in base_to_notes.items():
        if len(ks) > 1:
            add("ERROR", "dup-basename", ks[0], "duplicate note basename: " + ", ".join(ks))

    att_files = {}
    att_dir = VAULT / "_attachments"
    if att_dir.exists():
        for p in att_dir.rglob("*"):
            if p.is_file():
                att_files.setdefault(p.name.lower(), []).append(p)
    for n_, ps in att_files.items():
        if len(ps) > 1:
            add("ERROR", "dup-attachment", n_, "duplicate attachment filename in %d places" % len(ps))

    # ---- links / embeds / portability
    out_links = defaultdict(set)
    in_links = defaultdict(set)
    used_att = set()
    for k, n in notes.items():
        if not n["fm"]:
            continue  # user-authored / non-generated file: reported under yaml, links not audited
        body = strip_code(n["text"])
        for bang, inner in WIKI.findall(body):
            target = inner.split("|")[0].rstrip("\\").split("#")[0].strip()
            if "/" in target or "\\" in target or ".." in target or re.match(r"^[A-Za-z]:", target):
                add("ERROR", "portable", k, "link/embed with a path: [[%s]]" % inner)
            name = target.split("/")[-1]
            if bang:
                used_att.add(name.lower())
                if name.lower() not in att_files and name.lower() not in base_to_notes:
                    add("ERROR", "unresolved", k, "embed not found: ![[%s]]" % target)
            else:
                tk = base_to_notes.get(name.lower())
                if not tk:
                    add("ERROR", "unresolved", k, "wiki-link not found: [[%s]]" % target)
                else:
                    if tk[0] != k:
                        out_links[k].add(tk[0])
                        in_links[tk[0]].add(k)
        # frontmatter link fields count as links too
        for fld in ("link-up", "link-related"):
            v = n["fm"].get(fld)
            vals = [v] if isinstance(v, str) else (v or [])
            for s in vals:
                for _, inner in WIKI.findall(str(s)):
                    name = inner.split("|")[0].split("#")[0].strip()
                    tk = base_to_notes.get(name.lower())
                    if not tk:
                        add("ERROR", "unresolved", k, "frontmatter %s link not found: [[%s]]" % (fld, name))
                    elif tk[0] != k:
                        out_links[k].add(tk[0])
                        in_links[tk[0]].add(k)
        flat = strip_code(n["body"])
        if re.search(r"\]\((?!https?://)[^)]*\.(md|webp|jpg|png)\)", flat, re.I):
            add("ERROR", "portable", k, "markdown link to local file")
        if re.search(r"(?<![A-Za-z])[A-Za-z]:[\\/]", flat) or "../" in flat or "..\\" in flat:
            add("ERROR", "portable", k, "drive path or ../ in body")

    for name in att_files:
        if name not in used_att:
            add("WARN", "unused-attachment", name, "attachment never embedded")

    # ---- orphans (generated notes only)
    for k, n in notes.items():
        if not n["fm"]:
            continue
        o, i = len(out_links[k]), len(in_links[k])
        if o < 2 or i < 2:
            add("ERROR" if (o < 1 or i < 1) else "WARN", "orphan", k, "out=%d in=%d (need 2+/2+)" % (o, i))

    # ---- enums + drift
    item_notes, model_notes = {}, {}
    for k, n in notes.items():
        t = n["fm"].get("type")
        if t == "fishing-lure":
            item_notes[n["fm"].get("item_slug")] = (k, n)
        elif t == "fishing-lure-model":
            model_notes[n["fm"].get("model_slug")] = (k, n)

    for s in items:
        if s not in item_notes:
            add("ERROR", "drift", s, "item JSON has no note")
    for s in models:
        if s not in model_notes:
            add("ERROR", "drift", s, "model JSON has no note")
    for s, (k, n) in item_notes.items():
        if s not in items:
            add("ERROR", "drift", k, "item note has no JSON (stale file?)")
            continue
        fm, js = n["fm"], items[s]
        m = models[js["model_slug"]]
        for key, enum in (("color_family", "color_family"), ("inventory_status", "inventory_status"),
                          ("id_confidence", "id_confidence"), ("category", "category"), ("subcategory", "subcategory"),
                          ("buoyancy", "buoyancy"), ("sound_profile", "sound_profile")):
            if key in fm and fm[key] not in enums[enum]:
                add("ERROR", "enum", k, "%s=%r not in schema enum" % (key, fm[key]))
        pairs = [("model_slug", js["model_slug"]), ("color", re.sub(r"^unconfirmed\W*", "", js["color"], flags=re.I).strip() or js["color"]), ("color_family", js["color_family"]),
                 ("color_confirmed", js["color_confirmed"]), ("id_confidence", js["id_confidence"]),
                 ("needs_human_review", js["needs_human_review"]), ("brand", m["brand"]), ("model", m["model"]),
                 ("category", m["category"]), ("batch_id", js["batch_id"])]
        for key, want in pairs:
            if fm.get(key) != want:
                add("ERROR", "drift", k, "%s: note=%r json=%r" % (key, fm.get(key), want))
        for key in sorted(USER_OWNED):
            if key in ("quantity", "inventory_status") and fm.get(key) != js.get(key):
                add("INFO", "user-edit", k, "%s edited: note=%r json=%r (user-owned, preserved)" % (key, fm.get(key), js.get(key)))
        img = fm.get("image")
        if img and img.lower() not in att_files:
            add("ERROR", "unresolved", k, "frontmatter image missing: " + str(img))
        if not img:
            add("WARN", "image", k, "item has no primary image")
        if not any(str(t).startswith("fishing/lure") for t in fm.get("tags", [])):
            add("ERROR", "tags", k, "missing #fishing/lure tag (dashboards depend on it)")
    for s, (k, n) in model_notes.items():
        if s not in models:
            add("ERROR", "drift", k, "model note has no JSON")
            continue
        fm, js = n["fm"], models[s]
        for key, enum in (("category", "category"), ("subcategory", "subcategory"), ("buoyancy", "buoyancy"),
                          ("sound_profile", "sound_profile")):
            if key in fm and fm[key] not in enums[enum]:
                add("ERROR", "enum", k, "%s=%r not in schema enum" % (key, fm[key]))
        n_items = sum(1 for i in items.values() if i["model_slug"] == s)
        if fm.get("colorways_in_inventory") != n_items:
            add("ERROR", "drift", k, "colorways_in_inventory=%r json=%d" % (fm.get("colorways_in_inventory"), n_items))
        for key in ("length_in", "weight_oz", "depth_min_ft", "depth_max_ft", "buoyancy", "sound_profile"):
            want = js["specs"].get(key, {}).get("value") if js["specs"].get(key) else None
            if fm.get(key) != want:
                add("ERROR", "drift", k, "%s: note=%r json=%r" % (key, fm.get(key), want))

    # ---- duplicate aliases
    alias_map = defaultdict(set)
    for k, n in notes.items():
        al = n["fm"].get("aliases") or []
        for a in al if isinstance(al, list) else [al]:
            alias_map[str(a).strip().lower()].add(k)
    for a, ks in alias_map.items():
        if len(ks) > 1:
            add("ERROR", "dup-alias", sorted(ks)[0], "alias %r shared by %d notes: %s" % (a, len(ks), ", ".join(sorted(ks)[:4])))
        if a in base_to_notes and any(base_to_notes[a][0] != k for k in ks):
            add("WARN", "alias-vs-name", sorted(ks)[0], "alias %r equals another note's filename" % a)

    # ---- inline-field integrity
    for k, n in notes.items():
        for ln, line in enumerate(strip_code(n["body"]).splitlines(), 1):
            if line.startswith("[**"):
                if not line.rstrip().endswith("]"):
                    add("ERROR", "inline-field", k, "line %d: field not closed on same line: %s" % (ln, line[:70]))
                elif "]" in line.rstrip()[:-1] and "[[" not in line:
                    add("WARN", "inline-field", k, "line %d: stray ] inside field value" % ln)
                elif line.count("[") != line.count("]"):
                    add("WARN", "inline-field", k, "line %d: unbalanced brackets: %s" % (ln, line[:70]))

    # ---- depth audit
    thin = []
    for s, (k, n) in sorted(model_notes.items()):
        js = models.get(s)
        if not js:
            continue
        words = len(re.findall(r"\w+", strip_code(n["body"])))
        no_tac = not js.get("tactics")
        no_spec = not js.get("specs")
        no_rv = not js["body"].get("retrieve_variations")
        n_it = sum(1 for i in items.values() if i["model_slug"] == s)
        thin.append((s, words, no_tac, no_spec, no_rv, n_it))

    # ---- depth block (Phase 2, local-LLM text): schema, render drift, number/leak firewall
    NUMRE = re.compile(r"\d+(?:\.\d+)?")
    for kind, recs, notes_by in (("model", models, model_notes), ("item", items, item_notes)):
        for slug, rec in recs.items():
            d = rec.get("depth")
            note = notes_by.get(slug)
            body = note[1]["body"] if note else ""
            has_markers = "<!-- AI-DEPTH-START -->" in body
            if not d:
                if has_markers:
                    add("ERROR", "depth", slug, "AI-DEPTH markers in note but no depth block in JSON")
                continue
            ents = d.get("entries") or []
            meta = d.get("meta") or {}
            if not ents or not all(isinstance(e, dict) and e.get("heading") and e.get("text")
                                   and e.get("basis") in ("derived", "general-practice", "sourced") for e in ents):
                add("ERROR", "depth", slug, "depth.entries invalid (need heading, text, basis)")
                continue
            if not (meta.get("writer") and meta.get("judge") and meta.get("prompt_version") and meta.get("input_hash")):
                add("ERROR", "depth", slug, "depth.meta missing writer/judge/prompt_version/input_hash")
            if note and (body.count("<!-- AI-DEPTH-START -->") != 1 or body.count("<!-- AI-DEPTH-END -->") != 1):
                add("ERROR", "depth", slug, "note must contain exactly one AI-DEPTH block")
            src = json.dumps({k: v for k, v in rec.items() if k != "depth"}).lower()
            nums_in = set(NUMRE.findall(src))
            for e in ents:
                for n_ in NUMRE.findall(e["text"]):
                    if n_ not in nums_in:
                        add("ERROR", "depth-firewall", slug, "number %s in '%s' not found in record" % (n_, e["heading"]))
                if re.search(r"basis\s*=|\*\*|^#", e["text"], re.I | re.M):
                    add("ERROR", "depth-firewall", slug, "markup/meta leak in '%s'" % e["heading"])
                if e["basis"] == "general-practice" and NUMRE.search(e["text"]):
                    add("WARN", "depth-firewall", slug, "number in general-practice entry '%s'" % e["heading"])
            if note:
                flat = re.sub(r"\s+", " ", body)
                for e in ents:
                    if re.sub(r"\s+", " ", e["text"].replace("]", ")")) not in flat:
                        add("ERROR", "depth-drift", slug, "note text differs from JSON for '%s' (regenerate)" % e["heading"])

    # ---- Phase 3 checks: region caches, AI callouts, privacy, dashboards, substitutes
    import subprocess
    # (a) region cache claims must carry quote + https url; claims must have a field and text
    RC = DATA / "region_cache"
    nclaims = 0
    for f in sorted(RC.glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf8"))
        except Exception as e:
            add("ERROR", "region-cache", f.name, "invalid JSON: %s" % e); continue
        for w in (d.get("waters") or []):
            for c in (w.get("claims") or []):
                nclaims += 1
                if not (c.get("quote") and str(c.get("url", "")).startswith("http") and c.get("text") and c.get("field")):
                    add("ERROR", "region-cache", f.name, "%s: claim without quote/url/text/field (%s)" % (w.get("name"), str(c.get("text"))[:40]))
    # (b) AI callouts: present iff region_depth has entries; every entry body sits inside the caution callout
    RD = DATA / "region_depth"
    for f in sorted(RD.glob("loc-*.json")):
        slug = f.stem
        d = json.loads(f.read_text(encoding="utf8"))
        ents = d.get("entries") or []
        _hits = list((VAULT / "locations").rglob(slug + ".md"))
        note = _hits[0] if _hits else VAULT / "locations" / (slug + ".md")
        if not note.exists():
            add("ERROR", "ai-callout", slug, "region_depth JSON has no location note"); continue
        txt = note.read_text(encoding="utf8")
        if ents and "[!caution] AI-generated analysis - NOT source material" not in txt:
            add("ERROR", "ai-callout", slug, "AI entries exist but the not-source-material callout is missing"); continue
        for e in ents:
            first = e["text"].split(". ")[0][:50]
            for ln in txt.splitlines():
                if first in ln and not ln.lstrip().startswith(">"):
                    add("ERROR", "ai-callout", slug, "AI text outside callout: %s" % e["heading"]); break
    for note in sorted((VAULT / "locations").rglob("loc-*.md")):
        t = note.read_text(encoding="utf8")
        if re.search(r"\b(bag limit|size limit|slot limit|daily limit)\b", t, re.I):
            add("WARN", "regulation-restated", note.stem, "regulation wording present; link FWC regs instead of restating")
    # (c) privacy: no coordinates in tracked-style notes; private/attachments/webp untracked in git
    coord = re.compile(r"-?\b\d{1,2}\.\d{4,}\s*,\s*-?\d{2,3}\.\d{4,}\b")
    for p in VAULT.rglob("*.md"):
        if "_private" in p.parts:
            continue
        if coord.search(p.read_text(encoding="utf8")):
            add("ERROR", "privacy", p.relative_to(VAULT).as_posix(), "looks like GPS coordinates in a public note")
    try:
        tracked = subprocess.run(["git", "ls-files", "9999-fishing-inventory"], cwd=str(VAULT.parent), capture_output=True, text=True, timeout=60).stdout.splitlines()
        for t_ in tracked:
            if "/_private/" in t_ or "/_attachments/" in t_ or t_.endswith(".webp"):
                add("ERROR", "privacy", t_, "private/attachment file is tracked by git")
    except Exception as e:
        add("WARN", "privacy", "git", "could not list tracked files: %s" % e)
    for p in VAULT.rglob("*"):
        if "unconfirmed" in p.name.lower():
            add("ERROR", "naming", p.relative_to(VAULT).as_posix(), "filename contains 'unconfirmed'")
    # (d) Meta-Bind static check
    chk = Path(__file__).parent / "24_check_metabind.py"
    if chk.exists():
        r = subprocess.run([sys.executable, str(chk)], capture_output=True, text=True, timeout=120, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
        if r.returncode != 0:
            add("ERROR", "meta-bind", "dashboards", (r.stdout.strip().splitlines() or ["checker failed"])[-1])
    # (e) substitutes reference real models and are not self-references
    sf = DATA / "derived" / "substitutes.json"
    if sf.exists():
        sub = json.loads(sf.read_text(encoding="utf8"))
        for a, lst in sub.items():
            if a not in models:
                add("WARN", "substitutes", a, "stale model in substitutes.json (re-run 25)")
            for x in lst:
                if x["slug"] not in models or x["slug"] == a:
                    add("ERROR", "substitutes", a, "bad substitute %s" % x["slug"])
        for m_ in models:
            if m_ not in sub:
                add("WARN", "substitutes", m_, "model missing from substitutes.json (re-run 25)")
    # (f) Phase 4 technique layer
    _v = Path(__file__).parent / "29_validate_techniques.py"
    if _v.exists():
        r = subprocess.run([sys.executable, str(_v)], capture_output=True, text=True, timeout=120, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
        if r.returncode != 0:
            add("ERROR", "technique-schema", "data/techniques", " | ".join(r.stdout.strip().splitlines()[:3]))
    tdir = DATA / "techniques"
    seen_slugs = {}
    for f in sorted(tdir.glob("*.json")) if tdir.exists() else []:
        if f.name.startswith("_"):
            continue
        rec = json.loads(f.read_text(encoding="utf8"))
        hits = list((VAULT / "techniques").rglob("tech-" + rec["technique_slug"] + ".md"))
        if len(hits) != 1:
            add("ERROR", "technique-note", rec["technique_slug"], "expected exactly one note, found %d" % len(hits)); continue
        txt = hits[0].read_text(encoding="utf8")
        m_ = re.search(r"^technique_slug: (\S+)", txt, re.M)
        if not m_ or m_.group(1) != rec["technique_slug"]:
            add("ERROR", "technique-note", rec["technique_slug"], "frontmatter technique_slug mismatch")
        if rec["technique_slug"] in seen_slugs:
            add("ERROR", "technique-note", rec["technique_slug"], "duplicate slug")
        seen_slugs[rec["technique_slug"]] = 1
        for k in ("rigging", "gear", "retrieve", "mistakes", "north_florida", "conditions_claims"):
            for c in rec.get(k, []):
                if c["url"] not in txt or (c.get("quote") or "")[:40] not in txt:
                    add("ERROR", "technique-citation", rec["technique_slug"], "claim url/quote missing from note: %s" % c["text"][:40])
        for c in rec.get("ai_supplied", []):
            first = c["text"][:50]
            for ln in txt.splitlines():
                if first in ln and not ln.lstrip().startswith(">"):
                    add("ERROR", "technique-ai-callout", rec["technique_slug"], "AI-supplied text outside callout: %s" % first); break
            if re.search(r"\b(bag limit|creel|size limit|slot limit|licen[sc]e|closed season)\b", c["text"], re.I):
                add("ERROR", "technique-regulation", rec["technique_slug"], "AI text restates a regulation")
        for sec in (rec.get("ai_depth") or {}).get("sections", []):
            first = sec["text"][:120]  # 120 not 50: a section may open like a short cited claim without being a copy of it
            for ln in txt.splitlines():
                if first in ln and not ln.lstrip().startswith(">") and "](http" not in ln:  # a line with a source link is a cited claim the section happens to echo
                    add("ERROR", "technique-ai-callout", rec["technique_slug"], "ai_depth text outside callout: %s" % sec["heading"]); break
            if re.search(r"\b(bag limit|creel|size limit|slot limit|licen[sc]e|closed season)\b", sec["text"], re.I):
                add("ERROR", "technique-regulation", rec["technique_slug"], "ai_depth text restates a regulation")
        if (rec.get("ai_depth") or {}).get("sections") and "AI-generated analysis - NOT source material" not in txt:
            add("ERROR", "technique-ai-callout", rec["technique_slug"], "ai_depth exists but the labelled callout is missing")
        if "AI-supplied - NOT source material" not in txt and rec.get("ai_supplied"):
            add("ERROR", "technique-ai-callout", rec["technique_slug"], "ai_supplied exists but the labelled callout is missing")
    cdir = DATA / "catalog"
    for f in sorted(cdir.glob("*.json")) if cdir.exists() else []:
        if f.name.startswith("_"):
            continue
        rec = json.loads(f.read_text(encoding="utf8"))
        hits = list((VAULT / "catalog").rglob("cat-" + rec["catalog_slug"] + ".md"))
        if len(hits) != 1:
            add("ERROR", "catalog-note", rec["catalog_slug"], "expected exactly one note, found %d" % len(hits)); continue
        txt = hits[0].read_text(encoding="utf8")
        if "Catalog entry - owned class, not yet inventoried" not in txt:
            add("ERROR", "catalog-note", rec["catalog_slug"], "catalog badge missing")
        for c in rec["claims"]:
            if c["url"] not in txt or (c.get("quote") or "")[:40] not in txt:
                add("ERROR", "catalog-citation", rec["catalog_slug"], "claim url/quote missing from note: %s" % c["text"][:40])
        if re.search(r"\b(price|\$\d|in stock|buy now|add to cart)\b", " ".join(c["text"] for c in rec["claims"]), re.I):
            add("WARN", "catalog-price", rec["catalog_slug"], "price/stock wording in a claim")
    gap = VAULT / "dashboards" / "dashboard-shopping-gaps.md"
    if gap.exists() and "tech-" in gap.read_text(encoding="utf8"):
        add("ERROR", "technique-shopping", "dashboard-shopping-gaps", "technique notes must never feed shopping gaps")
    if gap.exists() and "cat-" in gap.read_text(encoding="utf8"):
        add("ERROR", "catalog-shopping", "dashboard-shopping-gaps", "catalog notes must never feed shopping gaps")
    print("phase3 checks: %d region claims scanned" % nclaims)

    # ---- report
    lv = defaultdict(int)
    for f in findings:
        lv[f[0]] += 1
    L = ["# QA_REPORT (Session 7, 09_audit_pkb.py)\n",
         "Notes scanned: %d (items %d, models %d). Attachments: %d.\n" % (len(notes), len(item_notes), len(model_notes), len(att_files)),
         "Totals: ERROR %d, WARN %d, INFO %d.\n" % (lv["ERROR"], lv["WARN"], lv["INFO"])]
    by_check = defaultdict(list)
    for f in findings:
        by_check[(f[1])].append(f)
    L.append("## Findings by check\n")
    if not findings:
        L.append("None.\n")
    for chk, fs in sorted(by_check.items()):
        L.append("### %s (%d)\n" % (chk, len(fs)))
        for lvl, _, f, msg in fs[:25]:
            L.append("- [%s] `%s`: %s" % (lvl, f, msg))
        if len(fs) > 25:
            L.append("- ... %d more" % (len(fs) - 25))
        L.append("")
    L.append("## Depth audit (models)\n")
    L.append("| model | body words | tactics | specs | retrieves | items |\n|---|---|---|---|---|---|")
    for s, w, nt, ns, nr, ni in sorted(thin, key=lambda r: r[1]):
        L.append("| %s | %d | %s | %s | %s | %d |" % (s, w, "MISSING" if nt else "ok", "MISSING" if ns else "ok", "MISSING" if nr else "ok", ni))
    L.append("")
    (PIPE / "QA_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf8")
    print("notes %d errors %d warns %d info %d" % (len(notes), lv["ERROR"], lv["WARN"], lv["INFO"]))
    for chk, fs in sorted(by_check.items()):
        print("  %s: %d" % (chk, len(fs)))
    print("thin/missing-tactics models: %d" % sum(1 for r in thin if r[2] or r[1] < THIN_WORDS))
    return 1 if lv["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
