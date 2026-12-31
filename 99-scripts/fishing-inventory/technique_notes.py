"""technique_notes.py - build technique notes, family MOCs, the techniques hub and the conditions guide from
data/techniques/*.json (Phase 4). Called by 08_generate_notes.py with a ctx dict of helpers. Pure function of the JSON + models:
- cited claims (verified verbatim by 30_verify_quotes.py) are rendered as facts with a source link; the verbatim wording sits in a
  collapsed callout per section;
- AI-supplied claims (32_llm_fill.py, second-model judged) are rendered ONLY inside a labelled callout, never mixed with cited text;
- the baits of the technique's categories in the vault are linked; categories without photographed baits say 'owned, not yet
  inventoried' (never a purchase suggestion);
- links: family MOC, hub, related techniques (declared + reverse + family neighbours), season MOCs, waters by cover overlap.
Returns {Path-relative-string: text}."""
import json
import re
from collections import defaultdict
from urllib.parse import urlparse

SECT = [("rigging", "Rigging and setup"), ("gear", "Gear and specs"), ("retrieve", "Retrieve and presentation"),
        ("mistakes", "Common mistakes"), ("conditions_claims", "Conditions: season, clarity, depth, temperature"),
        ("north_florida", "Florida notes")]
AI_LABEL = {"rigging": "Rigging", "gear": "Gear", "retrieve": "Retrieve", "mistakes": "Mistakes", "conditions": "Conditions"}
FAM_BLURB = {
    "jigs-heavy-cover": "Jigs and the heavy-cover presentations built around them: flipping, pitching, punching, swimming and bladed jigs.",
    "worm-rigs": "Plastic worms and stickworms on the rigs that present them: Texas, Carolina, wacky, Neko, ned, shaky head, drop shot and more.",
    "creature-craw-small-baits": "Lizards, craws, creature baits, grubs and tubes, plus how to choose soft-plastic colors.",
    "swimbaits-flukes": "Flukes, paddle-tail and hollow-belly swimbaits, slow-sink shads, glide baits and hard-body swimbaits.",
    "hard-baits": "Crankbaits, lipless crankbaits, jerkbaits and topwater baits, including cadence and retrieve variations.",
    "wire-baits-frogs": "Spinnerbaits, buzzbaits and hollow-body frogs worked over cover and vegetation.",
}


def host(u):
    return urlparse(u).netloc.replace("www.", "")


def build(ctx):
    wl, fm_block, VAULT_REL = ctx["wl"], ctx["fm_block"], "techniques"
    TODAY, ROOT_MOC, models, mlink, model_title = ctx["TODAY"], ctx["ROOT_MOC"], ctx["models"], ctx["mlink"], ctx["model_title"]
    tax, recs, locs, PHASES = ctx["tax"], ctx["recs"], ctx["locs"], ctx["PHASES"]
    HUB = "moc-fishing-techniques"
    out = {}
    order = [t["slug"] for t in tax["techniques"]]
    tslug = lambda s: "tech-" + s
    fam_moc = lambda f: "moc-technique-" + f
    by_fam = defaultdict(list)
    for s in order:
        by_fam[recs[s]["family"]].append(s)
    rel = {s: [] for s in order}
    for s in order:
        for x in recs[s].get("related_techniques", []):
            if x in rel and x != s:
                rel[s].append(x)
                rel[x].append(s)
    for f, ss in by_fam.items():
        for i, s in enumerate(ss):
            for j in (i - 1, i + 1):
                if 0 <= j < len(ss):
                    rel[s].append(ss[j])
    rel = {s: list(dict.fromkeys(v)) for s, v in rel.items()}
    from collections import Counter
    acount = Counter(a.lower() for s in order for a in set([recs[s]["name"]] + recs[s].get("aliases", [])))
    acount.update(a.lower() for f in by_fam for a in [ctx["FAMS"][f]])

    # ---- technique notes
    for s in order:
        r = recs[s]
        cond = r.get("conditions") or {}
        cats = r["model_categories"]
        mods = sorted([k for k, m in models.items() if m["category"] in cats], key=lambda k: (models[k]["category"], k))
        n_cited = sum(len(r.get(k, [])) for k, _ in SECT)
        n_ai = len(r.get("ai_supplied", []))
        seasons = cond.get("seasons") or []
        fm = {"type": "fishing-technique",
              "tags": ["fishing/technique", f"fishing/technique/{r['family']}", "fishing/bass"] + [f"fishing/{c}" for c in cats[:2]],
              "aliases": ([a for a in dict.fromkeys([r["name"]] + r.get("aliases", [])) if acount[a.lower()] == 1][:5] or [tslug(s)]),
              "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY,
              "link-up": f"[[{fam_moc(r['family'])}]]",
              "link-related": [f"[[{HUB}]]"] + [f"[[{tslug(x)}]]" for x in rel[s][:3]],
              "technique_slug": s, "family": r["family"], "flagship": bool(r.get("flagship")),
              "seasons": seasons, "clarities": cond.get("clarities") or [],
              "depth_min_ft": cond.get("depth_min_ft"), "depth_max_ft": cond.get("depth_max_ft"),
              "cover": r.get("cover") or [], "forage": r.get("forage") or [], "target_species": r.get("target_species") or [],
              "bait_classes": r["bait_classes"], "model_categories": cats,
              "owned": r.get("owned", "yes-class"), "inventory_status": r.get("inventory_status", "owned-not-photographed"),
              "baits_in_vault": len(mods), "claim_count": n_cited, "ai_claim_count": n_ai, "source_count": len(r.get("sources", []))}
        b = [f"# {r['name']}\n"]
        b.append(f"> [!abstract] Overview\n> {r.get('summary') or 'Research pending.'}\n> Part of {wl(fam_moc(r['family']), 'the ' + ctx['FAMS'][r['family']] + ' family')}. "
                 f"Back to {wl(HUB, 'Fishing Techniques')}.\n")
        b.append(f"[**Technique**:: {r['name']}]\n[**Family**:: {ctx['FAMS'][r['family']]}]\n[**Baits-in-vault**:: {len(mods)}]\n[**Cited-claims**:: {n_cited}]\n")
        if seasons or cond.get("clarities") or cond.get("depth_max_ft") is not None:
            bits = []
            if seasons:
                bits.append("seasons: " + ", ".join(wl(f"moc-season-{x}", x) if any(p == x for p, _ in PHASES) else x for x in seasons))
            if cond.get("clarities"):
                bits.append("water: " + ", ".join(cond["clarities"]))
            if cond.get("depth_max_ft") is not None:
                bits.append(f"depth: {cond.get('depth_min_ft') if cond.get('depth_min_ft') is not None else '?'} to {cond['depth_max_ft']} ft")
            if cond.get("temp_min_f") is not None or cond.get("temp_max_f") is not None:
                bits.append(f"water temperature: {cond.get('temp_min_f', '?')} to {cond.get('temp_max_f', '?')} F")
            if r.get("cover"):
                bits.append("cover: " + ", ".join(r["cover"]))
            if r.get("forage"):
                bits.append("forage: " + ", ".join(r["forage"]))
            b.append("> [!key-claim] At a glance (from cited sources)\n" + "\n".join("> - " + x for x in bits) + "\n")
        for key, title in SECT:
            cl = r.get(key, [])
            if not cl:
                continue
            b.append(f"## {title}\n")
            for c in cl:
                extra = f" ({c['value']} {c['unit']})" if c.get("value") not in (None, "") and c.get("unit") else ""
                b.append(f"- {c['text'].rstrip('.')}.{extra} [{host(c['url'])}]({c['url']})")
            b.append("")
            q = "\n".join("> - " + (c.get("quote") or "").replace("\n", " ") + f" ({host(c['url'])})" for c in cl)
            b.append(f"> [!evidence]- Source wording (verbatim, verified against the page)\n{q}\n")
        if n_cited < 3:
            b.append("> [!warning] Thin research\n> Fewer than three verified claims were found for this technique.\n")
        ad = (r.get("ai_depth") or {}).get("sections") or []
        if ad:
            b.append("## Deep dive (AI-generated analysis)\n")
            body = []
            for sec in ad:
                body.append(f"> ### {sec['heading']}")
                body.append(">")
                body += ["> " + para if para.strip() else ">" for para in sec["text"].split("\n")]
                body.append(">")
            b.append("> [!caution]+ AI-generated analysis - NOT source material, may be off\n"
                     "> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.\n>\n" + "\n".join(body) + "\n")
        if r.get("ai_supplied"):
            b.append("## AI-supplied extra detail\n")
            lines = []
            for fld in ("rigging", "gear", "retrieve", "mistakes", "conditions"):
                cs = [c for c in r["ai_supplied"] if c["field"] == fld]
                if cs:
                    lines.append(f"> **{AI_LABEL[fld]}**")
                    lines += [f"> - {c['text']} *(judge: {c['judge']['verdict']})*" for c in cs]
            b.append("> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off\n" +
                     "> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.\n" + "\n".join(lines) + "\n")
        # baits
        b.append("## Baits for this technique in my vault\n")
        if mods:
            b.append("\n".join(f"- {mlink(k)} ({ctx['CAT_LABEL'].get(models[k]['category'], models[k]['category'])})" for k in mods[:14]) +
                     (f"\n- and {len(mods) - 14} more in {', '.join(wl(ctx['moc_cat'](c), ctx['CAT_LABEL'][c]) for c in cats if c in ctx['CAT_LABEL'])}" if len(mods) > 14 else "") + "\n")
        else:
            b.append("> [!info] Owned, not yet inventoried\n> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. "
                     "This is an inventory to-do, not a gap.\n")
        cats_ = [c_ for c_ in ctx.get("catalog", {}).values() if s in c_["technique_slugs"]]
        if cats_:
            b.append("## Catalog baits for this technique (owned class, not yet inventoried)\n\n" +
                     "\n".join(f"- {wl('cat-' + c_['catalog_slug'], c_['brand'] + ' ' + c_['line'])}" for c_ in cats_[:12]) + "\n")
        pics = []
        for c_ in cats_:
            cl_ = [x for x in (ctx.get("catcol", {}).get(c_["catalog_slug"]) or {}).get("colors", []) if ctx["att_ok"](x["file"])]
            if cl_:
                pics.append((c_, cl_[0]))
        if pics:
            pics = pics[:9]
            b.append("## Example baits (private reference photos)\n")
            b.append("> [!info]- Photos of catalog baits fished with this technique\n> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.\n>")
            b.append("> | | | |\n> |---|---|---|")
            for k0 in range(0, len(pics), 3):
                row = pics[k0:k0 + 3] + [None] * (3 - len(pics[k0:k0 + 3]))
                b.append("> | " + " | ".join((f"![[{x['file']}\\|140]]<br>{wl('cat-' + c_['catalog_slug'], c_['brand'] + ' ' + c_['line'])}" if (c_ := cx[0]) and (x := cx[1]) else "") if cx else "" for cx in row) + " |")
            b.append("")
        # waters
        if r.get("cover"):
            ws = [w for w in locs if set(w["cover_tags"]) & set(r["cover"])]
            ws.sort(key=lambda w: (-len(set(w["cover_tags"]) & set(r["cover"])), w["slug"]))
            if ws:
                b.append("## Waters with matching cited cover\n\n" + "\n".join(
                    f"- {wl(w['slug'], w['title'])} (cited cover: {', '.join(sorted(set(w['cover_tags']) & set(r['cover'])))})" for w in ws[:8]) + "\n")
        pr = ctx.get("protos", {}).get(s)
        if pr:
            b.append("## Field protocols (AI-generated)\n\n" + "\n".join(f"- {wl('proto-' + k, n + ' protocols')}" for k, n in pr) + "\n")
        b.append("## Related techniques\n\n" + "\n".join(f"- {wl(tslug(x), recs[x]['name'])}" for x in rel[s][:8]) + "\n")
        if r.get("unfound"):
            b.append("> [!attention]- Not found / dropped\n" + "\n".join("> - " + u for u in r["unfound"][:8]) + "\n")
        srcs = r.get("sources", [])
        if srcs:
            b.append("> [!methodology-and-sources]- Sources\n" + "\n".join(f"> - {x.get('title') or host(x['url'])}: {x['url']} (quality: {x.get('quality', '?')})" for x in srcs) + "\n")
        b.append("---\n\n# Related Topics for PKB Expansion\n")
        topics = [(wl(tslug(x), recs[x]["name"]), "Neighbouring technique; compare when the water or mood changes.") for x in rel[s][:2]]
        topics.append((wl(fam_moc(r["family"]), ctx["FAMS"][r["family"]]), "The whole family on one map."))
        topics.append((wl("dashboard-which-technique", "Which technique now"), "Filter every technique by season, clarity, depth and cover."))
        for i, (a, why) in enumerate(topics[:4], 1):
            b.append(f"{i}. **{a}**\n   - *Connection*: {why}\n")
        out[f"{VAULT_REL}/{r['family']}/{tslug(s)}.md"] = fm_block(fm) + "\n".join(b) + "\n"

    # ---- family MOCs
    for f, ss in by_fam.items():
        fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/technique", f"fishing/technique/{f}"], "aliases": [ctx["FAMS"][f]],
              "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{HUB}]]"}
        t = f"# MOC - {ctx['FAMS'][f]}\n\n> [!abstract] Overview\n> {FAM_BLURB[f]} {len(ss)} techniques. Back to {wl(HUB, 'Fishing Techniques')} and {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n"
        t += "## Techniques\n\n" + "\n".join(
            f"- {wl(tslug(s), recs[s]['name'])}{' (flagship)' if recs[s].get('flagship') else ''}: {len(recs[s].get('rigging', [])) + len(recs[s].get('gear', [])) + len(recs[s].get('retrieve', [])) + len(recs[s].get('mistakes', [])) + len(recs[s].get('conditions_claims', [])) + len(recs[s].get('north_florida', []))} cited claims" for s in ss) + "\n\n"
        t += "## See also\n\n" + "\n".join(f"- {wl(fam_moc(g), ctx['FAMS'][g])}" for g in by_fam if g != f) + f"\n- {wl('dashboard-which-technique', 'Which technique now')}\n"
        out[f"mocs/{fam_moc(f)}.md"] = fm_block(fm) + t

    # ---- hub
    fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/technique", "fishing/bass"], "aliases": ["Fishing Techniques", "Technique hub"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]"}
    n_all = len(order)
    t = (f"# Fishing Techniques\n\n> [!abstract] Overview\n> {n_all} techniques in {len(by_fam)} families. Every factual line is tied to a source page "
         f"(verified verbatim) or sits in a clearly labelled AI-supplied callout. Baits are linked to the inventory in {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n")
    t += "[**Technique-Count**:: " + str(n_all) + "]\n[**Flagships**:: " + str(sum(1 for s in order if recs[s].get('flagship'))) + "]\n\n"
    t += "## Families\n\n" + "\n".join(f"- {wl(fam_moc(f), ctx['FAMS'][f])} ({len(ss)}): {FAM_BLURB[f]}" for f, ss in by_fam.items()) + "\n\n"
    t += "## Flagships\n\n" + "\n".join(f"- {wl(tslug(s), recs[s]['name'])}" for s in order if recs[s].get("flagship")) + "\n\n"
    t += f"## Tools\n\n- {wl('dashboard-which-technique', 'Which technique now')}\n- {wl('dashboard-technique-baits', 'Technique to baits')}\n- {wl('dashboard-inventory-pending', 'Inventory pending')}\n- {wl('guide-technique-by-conditions', 'Technique by conditions')}\n- {wl('guide-technique-glossary', 'Technique glossary')}\n- {wl('moc-fishing-protocols', 'Fishing protocols')}\n- {wl('moc-catalog-baits', 'Catalog baits')}\n- {wl('moc-region-north-florida', 'North Florida region')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
    out[f"mocs/{HUB}.md"] = fm_block(fm) + t

    # ---- conditions guide
    fm = {"type": "fishing-guide", "tags": ["fishing", "fishing/guide", "fishing/technique"], "aliases": ["Technique by conditions"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{HUB}]]"}
    t = "# Technique by conditions\n\n> [!abstract] Overview\n> Which techniques have cited conditions for each season and water clarity. Only techniques with cited conditions appear; empty cells mean no source said so, not that the technique fails there.\n\n"
    seas = [p for p, _ in PHASES]
    t += "## By season\n\n"
    for p, lab in PHASES:
        xs = [s for s in order if p in (recs[s].get("conditions") or {}).get("seasons", [])]
        t += f"### {lab}\n\n" + ("\n".join(f"- {wl(tslug(s), recs[s]['name'])}" for s in xs) if xs else "- none cited") + "\n\n"
    t += "## By water clarity\n\n"
    for c in ("clear", "stained", "tannic", "muddy"):
        xs = [s for s in order if c in (recs[s].get("conditions") or {}).get("clarities", [])]
        t += f"### {c.title()}\n\n" + ("\n".join(f"- {wl(tslug(s), recs[s]['name'])}" for s in xs) if xs else "- none cited") + "\n\n"
    t += f"## See also\n\n- {wl(HUB, 'Fishing Techniques')}\n- {wl('guide-conditions-matrix', 'Conditions matrix')}\n- {wl('dashboard-which-technique', 'Which technique now')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
    out["guides/guide-technique-by-conditions.md"] = fm_block(fm) + t
    fm = {"type": "fishing-guide", "tags": ["fishing", "fishing/guide", "fishing/technique"], "aliases": ["Technique glossary"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{HUB}]]"}
    t = "# Technique glossary\n\n> [!abstract] Overview\n> Every technique with its alternative names and one-line summary. Summaries are paraphrased from cited sources; see each note for the quotes.\n\n"
    for f_, ss in by_fam.items():
        t += f"## {ctx['FAMS'][f_]}\n\n"
        for s_ in sorted(ss, key=lambda x: recs[x]["name"].lower()):
            al = [a_ for a_ in recs[s_].get("aliases", []) if a_.lower() != recs[s_]["name"].lower()]
            t += f"- {wl(tslug(s_), recs[s_]['name'])}" + (f" (also: {', '.join(al[:4])})" if al else "") + f": {recs[s_].get('summary', '').split('. ')[0].rstrip('.')}.\n"
        t += "\n"
    t += f"## See also\n\n- {wl(HUB, 'Fishing Techniques')}\n- {wl('glossary-fishing-terms', 'Glossary')}\n- {wl('guide-technique-by-conditions', 'Technique by conditions')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
    out["guides/guide-technique-glossary.md"] = fm_block(fm) + t
    return out
