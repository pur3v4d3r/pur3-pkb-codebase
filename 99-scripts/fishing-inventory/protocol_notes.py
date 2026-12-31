"""protocol_notes.py - Phase 8: render application protocol notes and their MOCs from data/protocols (seeds + 55_llm_protocols.py output).
Called by 08_generate_notes.py. Only guides the judge marked 'supported' are rendered, always labelled AI-generated; cited facts stay in
the linked technique notes. Returns {Path-relative-string: text}."""
import json

GUIDES = [("quick_card", "Quick card", "quick-card"), ("protocol", "Field calibration protocol", "protocol"),
          ("checklist", "Pre-launch checklist", "checklist"), ("tree", "Troubleshooting decision tree", "decision-tree"),
          ("playbook", "Conditions playbook", "playbook"), ("sop", "Kayak execution SOP", "sop")]
CARD = [("tie_on", "Tie on"), ("where", "Where"), ("cadence", "Cadence"), ("bite_and_set", "Bite and set"), ("if_nothing", "If nothing")]
HUB = "moc-fishing-protocols"


def load(data_dir):
    """Topics in seed order, each with its supported guides; topics with none are left out."""
    topics = []
    for f in sorted((data_dir / "protocols" / "seeds").glob("[a-z]*.json")):
        fam = json.loads(f.read_text(encoding="utf8"))
        for t in fam["topics"]:
            out = data_dir / "protocols" / "out" / (t["slug"] + ".json")
            g = json.loads(out.read_text(encoding="utf8"))["guides"] if out.exists() else {}
            ok = {k: v["data"] for k, v in g.items() if v["status"] == "supported"}
            if ok:
                topics.append({**t, "family": fam["family"], "family_name": fam["name"], "guides": ok})
    return topics


def clean(s):
    return " ".join(str(s).replace("|", "/").replace("[[", "[").replace("]]", "]").split())


def quoted(lines):
    return "\n".join("> " + x if x else ">" for x in lines)


def body_of(key, d):
    if key == "quick_card":
        return [f"**{label}:** {clean(d[k])}\n" for k, label in CARD]
    if key == "playbook":
        return ["| Situation | Setup | Presentation |", "|---|---|---|"] + [
            f"| {clean(r['situation'])} | {clean(r['setup'])} | {clean(r['presentation'])} |" for r in d["rows"]]
    lines = [f"**Purpose:** {clean(d['purpose'])}", ""]
    if key in ("protocol", "sop"):
        lines += [f"{i}. **{clean(s['title']).rstrip('.:')}:** {clean(s['text'])}" for i, s in enumerate(d["steps"], 1)]
    elif key == "checklist":
        lines += [f"- [ ] **{clean(s['title']).rstrip('.:')}:** {clean(s['text'])}" for s in d["items"]]
    elif key == "tree":
        lines += [f"- **If** {clean(b['if']).rstrip('.')}, **then** {clean(b['then'])}" for b in d["branches"]]
    for k, label in (("use_cases", "Use cases"), ("example", "Example")):
        if d.get(k):
            lines += ["", f"**{label}:** {clean(d[k])}"]
    return lines


def build(ctx):
    wl, fm_block, TODAY, ROOT_MOC, trec = ctx["wl"], ctx["fm_block"], ctx["TODAY"], ctx["ROOT_MOC"], ctx["trec"]
    topics = load(ctx["data_dir"])
    out, fams = {}, {}
    for t in topics:
        fams.setdefault(t["family"], (t["family_name"], []))[1].append(t)
    base = {"status": "seedling", "certainty": "speculative", "created": TODAY, "modified": TODAY}
    for fam, (fam_name, ts) in fams.items():
        fam_moc = "moc-protocols-" + fam
        for i, t in enumerate(ts):
            techs = [s for s in t["src"] if s in trec]
            sib = [x for x in (ts[i - 1], ts[(i + 1) % len(ts)]) if x["slug"] != t["slug"]]
            fm = {"type": "fishing-protocol", "tags": ["fishing/protocol", f"fishing/protocol/{fam}", "fishing/bass", "fishing/kayak", "ai-generated"],
                  "aliases": [t["name"] + " protocol", t["name"] + " SOP"], **base, "link-up": f"[[{fam_moc}]]",
                  "link-related": [f"[[{HUB}]]"] + [f"[[tech-{s}]]" for s in techs[:3]], "protocol_slug": t["slug"], "family": fam,
                  "guide_count": len(t["guides"])}
            b = [f"# {t['name']} protocols\n",
                 f"> [!warning] AI-generated, not source material\n> Written by a local model from a hand-written brief and checked by a second model. "
                 f"Not tested on the water. Cited facts are in the technique notes linked below.\n",
                 f"[**Protocol-Topic**:: {t['name']}]\n[**Protocol-Family**:: {fam_name}]\n"]
            for key, title, kind in GUIDES:
                if key in t["guides"]:
                    fold = "" if key == "quick_card" else "-"
                    b.append(f"## {title}\n")
                    b.append(f"> [!{kind}]{fold} {t['name']}: {title.lower()} (AI-generated)\n" + quoted(body_of(key, t["guides"][key])) + "\n")
            b.append("## Related\n")
            rel = [wl("tech-" + s, trec[s]["name"] + " (cited technique note)") for s in techs] + [wl("proto-" + x["slug"], x["name"] + " protocols") for x in sib]
            rel += [wl(fam_moc, fam_name + " protocols"), wl(HUB, "All fishing protocols")]
            b.append("\n".join("- " + r for r in dict.fromkeys(rel)) + "\n")
            out[f"protocols/{fam}/proto-{t['slug']}.md"] = fm_block(fm) + "\n".join(b)
        fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/protocol", f"fishing/protocol/{fam}"], "aliases": [fam_name + " protocols"],
              **base, "link-up": f"[[{HUB}]]"}
        out[f"mocs/{fam_moc}.md"] = (fm_block(fm) + f"# MOC - {fam_name} protocols\n\n> [!abstract] Overview\n> {len(ts)} protocol pages. "
                                     f"Each has a quick card, a calibration protocol, a checklist, a decision tree, a conditions playbook and a kayak procedure. "
                                     f"Back to {wl(HUB, 'Fishing protocols')}.\n\n## Topics\n\n" +
                                     "\n".join(f"- {wl('proto-' + t['slug'], t['name'])}" for t in ts) + "\n")
    fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/protocol", "fishing/bass"], "aliases": ["Fishing protocols", "Protocol hub"],
          **base, "link-up": f"[[{ROOT_MOC}]]"}
    out[f"mocs/{HUB}.md"] = (fm_block(fm) + f"# Fishing protocols\n\n> [!abstract] Overview\n> Field protocols for Northeastern Florida largemouth bass, "
                             f"usually from a kayak: {len(topics)} topics in {len(fams)} groups. All are AI-generated and labelled as such.\n\n## Groups\n\n" +
                             "\n".join(f"- {wl('moc-protocols-' + f, n)} ({len(ts)})" for f, (n, ts) in fams.items()) +
                             f"\n\n## See also\n\n- {wl('moc-fishing-techniques', 'Fishing Techniques')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n")
    return out
