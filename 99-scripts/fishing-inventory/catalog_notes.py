"""catalog_notes.py - catalog-tier notes (Phase 4 P4-1b): lightweight records for the manufacturers' key lines the user owns but has
not photographed. Built from data/catalog/<slug>.json (only verbatim-verified claims). Never item notes; never counted as shopping gaps.
Outputs {rel-path: text}: catalog/<category>/cat-<slug>.md, mocs/moc-catalog-baits.md, mocs/moc-catalog-<category>.md."""
import re
from collections import defaultdict
from urllib.parse import urlparse

CAT_NAMES = {"soft-plastic": "Soft Plastics", "jig": "Jigs", "swimbait": "Swimbaits", "spinnerbait": "Spinnerbaits",
             "buzzbait": "Buzzbaits", "chatterbait": "Bladed Jigs (ChatterBait)", "frog": "Frogs"}
host = lambda u: urlparse(u).netloc.replace("www.", "")


def build(ctx):
    wl, fm_block, TODAY, ROOT_MOC = ctx["wl"], ctx["fm_block"], ctx["TODAY"], ctx["ROOT_MOC"]
    cat, trec, brand_moc = ctx["catalog"], ctx["trec"], ctx["brand_moc"]
    out, HUB = {}, "moc-catalog-baits"
    cslug = lambda s: "cat-" + s
    bslug = lambda b: re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
    by_cat = defaultdict(list)
    for s, r in cat.items():
        by_cat[r["category"]].append(s)
    badge = ("> [!info] Catalog entry - owned class, not yet inventoried\n"
             "> This is a reference record for a manufacturer line. It is not a photographed item and not a statement that a specific product is in the box. "
             "It is an inventory to-do, never a shopping gap.\n")
    for s, r in sorted(cat.items()):
        techs = [t for t in r["technique_slugs"] if t in trec]
        cc = [c for c in (ctx.get("catcol", {}).get(s) or {}).get("colors", []) if ctx["att_ok"](c["file"])]
        fm = {"type": "fishing-catalog-bait",
              "tags": ["fishing/catalog", f"fishing/{r['category']}", f"fishing/brand/{bslug(r['brand'])}", "fishing/inventory-pending"],
              "aliases": [f"{r['brand']} {r['line']}"], "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY,
              "link-up": f"[[moc-catalog-{r['category']}]]",
              "link-related": [f"[[{HUB}]]"] + [f"[[tech-{t}]]" for t in techs[:3]],
              "catalog_slug": s, "brand": r["brand"], "line": r["line"], "category": r["category"], "bait_class": r.get("bait_class", ""),
              "catalog": True, "owned": r.get("owned", "yes-class"), "inventory_status": r.get("inventory_status", "owned-not-photographed"),
              "has_thumbnails": bool(cc), "technique_slugs": techs, "claim_count": len(r["claims"]), "unverified_claim_count": len(r.get("unverified_claims", []))}
        b = [f"# {r['brand']} {r['line']}\n", badge,
             f"[**Brand**:: {r['brand']}]\n[**Line**:: {r['line']}]\n[**Bait-class**:: {r.get('bait_class') or 'unknown'}]\n[**Cited-claims**:: {len(r['claims'])}]\n"]
        b.append("## What the maker says\n")
        if not r["claims"]:
            b.append("No claim for this line could be re-verified against the live page; see the agent-reported leads below.")
        for c in r["claims"]:
            ex = f" ({c['value']} {c['unit']})" if c.get("value") not in (None, "") and c.get("unit") else ""
            b.append(f"- {c['text'].rstrip('.')}.{ex} [{host(c['url'])}]({c['url']})")
        b.append("")
        q = "\n".join("> - " + (c.get("quote") or "").replace("\n", " ") + f" ({host(c['url'])})" for c in r["claims"])
        b.append(f"> [!evidence]- Source wording (verbatim, verified against the page)\n{q}\n")
        if r.get("unverified_claims"):
            uq = "\n".join(f"> - {c['text'].rstrip('.')}. [{host(c['url'])}]({c['url']})" for c in r["unverified_claims"])
            b.append("> [!warning]- Reported by a research agent - NOT independently verified\n> The page blocks automated checking (for example a bot wall), so these could not be re-fetched and matched. Treat as leads and check the product page.\n" + uq + "\n")
        cc = [c for c in (ctx.get("catcol", {}).get(s) or {}).get("colors", []) if ctx["att_ok"](c["file"])]
        if cc:
            b.append(f"> [!info]- All catalog colorways ({len(cc)}) - private reference photos\n> Thumbnails come from the maker's own page and live in a gitignored local folder; they are not republished. Source: [{host(r.get('colors_page_url') or r['product_url'])}]({r.get('colors_page_url') or r['product_url']}).\n>")
            b.append("> | | | | |\n> |---|---|---|---|")
            for k0 in range(0, len(cc), 4):
                row = cc[k0:k0 + 4] + [None] * (4 - len(cc[k0:k0 + 4]))
                b.append("> | " + " | ".join((f"![[{c['file']}\\|110]]<br>{re.sub(r'[|\\[\\]]', '/', c['name'])}" if c else "") for c in row) + " |")
            b.append("")
        links = [f"- Product page: {r['product_url']}"] if r.get("product_url") else []
        if r.get("colors_page_url"):
            links.append(f"- Colors (retailer page, not copied here): {r['colors_page_url']}")
        if links:
            b.append("## Links\n\n" + "\n".join(links) + "\n")
        b.append("## Techniques for this bait\n\n" + ("\n".join(f"- {wl('tech-' + t, trec[t]['name'])}" for t in techs) if techs else "- none matched yet") + "\n")
        peers = [x for x in by_cat[r["category"]] if x != s][:6]
        b.append("## Other catalog baits in this category\n\n" + ("\n".join(f"- {wl(cslug(x), cat[x]['brand'] + ' ' + cat[x]['line'])}" for x in peers) or "- none") + "\n")
        if r.get("unfound"):
            b.append("> [!attention]- Not found\n" + "\n".join("> - " + u for u in r["unfound"][:6]) + "\n")
        bm = brand_moc(r["brand"])
        b.append("---\n\n# Related Topics for PKB Expansion\n")
        topics = [(wl(f"moc-catalog-{r['category']}", CAT_NAMES[r["category"]] + " (catalog)"), "Every catalog entry of this bait type."),
                  (wl(HUB, "Catalog baits"), "All owned-not-inventoried reference records.")]
        topics += [(wl("tech-" + t, trec[t]["name"]), "A technique this bait is fished with.") for t in techs[:2]]
        if bm:
            topics.append((wl(bm, r["brand"] + " brand map"), "Photographed models from this maker."))
        for i, (a, why) in enumerate(topics[:4], 1):
            b.append(f"{i}. **{a}**\n   - *Connection*: {why}\n")
        out[f"catalog/{r['category']}/{cslug(s)}.md"] = fm_block(fm) + "\n".join(b) + "\n"
    for c_, ss in by_cat.items():
        fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/catalog", f"fishing/{c_}"], "aliases": [CAT_NAMES[c_] + " (catalog)"],
              "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{HUB}]]"}
        t = f"# MOC - {CAT_NAMES[c_]} (catalog)\n\n> [!abstract] Overview\n> {len(ss)} catalog entries. Owned class, not yet inventoried. Back to {wl(HUB, 'Catalog baits')} and {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n"
        byb = defaultdict(list)
        for s in ss:
            byb[cat[s]["brand"]].append(s)
        for b_, xs in sorted(byb.items()):
            t += f"## {b_}\n\n" + "\n".join(f"- {wl(cslug(x), cat[x]['line'])}" for x in sorted(xs)) + "\n\n"
        t += "## See also\n\n" + "\n".join(f"- {wl('moc-catalog-' + o, CAT_NAMES[o] + ' (catalog)')}" for o in by_cat if o != c_) + "\n"
        out[f"mocs/moc-catalog-{c_}.md"] = fm_block(fm) + t
    fm = {"type": "moc", "tags": ["moc", "fishing", "fishing/catalog", "fishing/inventory-pending"], "aliases": ["Catalog baits"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]"}
    t = (f"# Catalog baits\n\n> [!abstract] Overview\n> {len(cat)} reference records for manufacturer lines in the tackle box that have not been photographed. "
         f"Specs come only from maker or retailer pages (verified verbatim). Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')} and {wl('moc-fishing-techniques', 'Fishing Techniques')}.\n\n")
    t += badge + "\n[**Catalog-Count**:: " + str(len(cat)) + "]\n\n## By bait type\n\n" + "\n".join(f"- {wl('moc-catalog-' + c_, CAT_NAMES[c_] + ' (catalog)')} ({len(ss)})" for c_, ss in by_cat.items()) + "\n\n"
    byb = defaultdict(list)
    for s, r in cat.items():
        byb[r["brand"]].append(s)
    t += "## By brand\n\n" + "\n".join(f"- {b_}: " + ", ".join(wl(cslug(x), cat[x]["line"]) for x in sorted(xs)) for b_, xs in sorted(byb.items())) + "\n\n"
    t += f"## See also\n\n- {wl('dashboard-inventory-pending', 'Inventory pending')}\n- {wl('guide-box-analytics', 'Box gaps and redundancy')}\n"
    out[f"mocs/{HUB}.md"] = fm_block(fm) + t
    return out
