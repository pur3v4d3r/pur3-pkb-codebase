#!/usr/bin/env python3
"""
08_generate_notes.py - Fishing inventory pipeline, Stage 8 (Session 6): JSON records -> Obsidian notes.

Reads  data/models/*.json, data/items/*.json   (pipeline workdir)
Writes 9999-fishing-inventory/
         moc-fishing-tackle-inventory.md
         mocs/   moc-category-*, moc-brand-*, moc-color-*
         dashboards/  inventory, needs-review, inventory-value
         models/<category>/<model_slug>.md
         lures/<category>/<item_slug>.md
         _private/purchases.json   (gitignored sidecar; existing values preserved)

Rules: filename-only image embeds, links stay inside the folder, protected USER-NOTES block and
user-owned frontmatter (quantity, inventory_status, storage_location, confidence_bait,
condition_notes) are read back from an existing note before regeneration. Idempotent.
ASCII-only prints.
"""
import os
import importlib.util
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

WORK = Path(r"D:\01-projects\fishing-inventory\pipeline\data")
VAULT = Path(r"D:\10_pur3v4d3r's-vault\9999-fishing-inventory")
ATT = VAULT / "_attachments" / "lures"
TODAY = "2026-12-20"
UN_START, UN_END = "<!-- USER-NOTES-START -->", "<!-- USER-NOTES-END -->"
USER_OWNED = ["quantity", "inventory_status", "storage_location", "confidence_bait", "condition_notes"]

CAT_LABEL = {"crankbait": "Crankbaits", "lipless-crankbait": "Lipless Crankbaits",
             "jerkbait": "Jerkbaits", "topwater": "Topwater Baits"}
FAM_LABEL = {"shad-natural": "Shad / Natural", "chartreuse-bright": "Chartreuse / Bright",
             "craw-red": "Craw / Red", "bluegill-green": "Bluegill / Green", "black-blue": "Black / Blue",
             "bone-white": "Bone / White", "chrome-flash": "Chrome / Flash",
             "perch-firetiger": "Perch / Fire Tiger", "translucent-ghost": "Translucent / Ghost",
             "custom-specialty": "Custom / Specialty"}
FAM_GUIDE = {
    "shad-natural": ("clear to lightly stained water, overcast to bright sun",
                     "Shad-pattern baits (silver or pearl sides, gray or olive back) imitate the most common open-water forage. They are the default when fish are feeding on baitfish, and they stay believable in clear water where louder colors spook fish. Go lighter and more translucent as the water clears."),
    "chartreuse-bright": ("stained to muddy water, low light, wind-roughened surface",
                          "Chartreuse and other high-visibility colors cut through stain and low light and trigger reaction strikes. They also work as a contrast pick on a bright day over green water. Reach for them when natural colors are not getting bit or when visibility is under about two feet."),
    "craw-red": ("stained water, pre-spawn and early summer, rock and clay banks",
                 "Red, orange and brown craw patterns imitate crawfish, which bass target heavily in spring and around rock. Bounce these off chunk rock, riprap and gravel. Red also gives a subtle aggression trigger when the bait is deflected off cover."),
    "bluegill-green": ("clear to stained water around docks, grass and spawning flats",
                       "Green-sunfish and bluegill patterns (olive back, orange or yellow belly, dark gill spot) are a match-the-hatch choice around shallow cover, docks and bedding areas, especially when bass are keying on bluegill in late spring and summer."),
    "black-blue": ("muddy, stained or dark water; low light, night, and heavy cover",
                   "Dark patterns throw a strong silhouette in stained water and low light. Black and blue is a standard choice in muddy water and for night or heavy-cover fishing where silhouette matters more than detail."),
    "bone-white": ("clear water, bright conditions, topwater and jerkbait presentations",
                   "Bone, white and pearl read as a baitfish belly flash from below, which is why they are classic topwater and jerkbait colors. They are best in clear to lightly stained water and when bass are looking up."),
    "chrome-flash": ("bright sun, clear to lightly stained water, wind-ruffled surface",
                     "Chrome and holographic finishes maximize flash. Strong sun and ripples break up the light and make the bait flicker like a fleeing shad. Tone it down in very clear, calm, or low-light conditions where flash can spook fish."),
    "perch-firetiger": ("stained water and spring pre-spawn; shallow cover where perch and sunfish live",
                        "Perch and fire tiger patterns add contrasting bars and a bright orange or chartreuse belly. They imitate perch and small sunfish and work as an attention-getting contrast color in stained water."),
    "translucent-ghost": ("very clear water, high pressure, finicky or post-front fish",
                          "Ghost and translucent finishes are the stealth option. They show little more than a faint outline, which suits ultra-clear water, heavily pressured fish, and bluebird days when bass are cautious."),
    "custom-specialty": ("situational; use as a change-up",
                         "Custom, specialty and one-off finishes do not fit a single forage pattern. Treat them as change-ups when fish have seen the standard colors, and judge them by their dominant back and belly colors rather than the pattern name."),
}


def jdump_yaml(d):
    return yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=False)


def wl(slug, label=None):
    return f"[[{slug}|{label}]]" if label else f"[[{slug}]]"


_CF_FAMILY_RULES = [  # ordered keyword rules: color NAME -> color_family (general practice, name-based, reviewable)
    ("perch-firetiger", r"fire ?tiger|perch|tiger"),
    ("bluegill-green", r"blue ?gill|bream|sunfish"),
    ("chartreuse-bright", r"chartreuse|\bchart\b|\bchar\b|citrus|lime|neon|yellow"),
    ("craw-red", r"craw|\bred\b|orange|brown|pumpkin|rust|copper|root ?beer|bama|chili"),
    ("translucent-ghost", r"ghost|clear|translucent|crystal|phantom|smoke"),
    ("chrome-flash", r"chrome|silver|holo|foil|mirror|gunmetal|sexy"),
    ("bone-white", r"bone|white|pearl|ivory|albino|cream"),
    ("black-blue", r"black|blue|midnight|purple|june|grape|dark"),
    ("shad-natural", r"shad|herring|baitfish|minnow|shiner|smelt|alewife|natural|green|olive|oyster"),
]


def name_family(name):
    n = name.lower()
    for fam, rx in _CF_FAMILY_RULES:
        if re.search(rx, n):
            return fam
    return None


def sval(spec, key):
    v = spec.get(key)
    return v["value"] if v else None


def model_title(m):
    t = f"{m['brand']} {re.sub(r' *[(][^)]*unconfirmed[^)]*[)]', '', m['model'], flags=re.I).strip()}"
    sz = m.get("size_label")
    if sz and str(sz).lower() not in m["model"].lower():
        t += f" {sz}"
    return t


def read_existing(path):
    """(user-owned frontmatter dict, user-notes inner text or None)"""
    if not path.exists():
        return {}, None
    t = path.read_text(encoding="utf8")
    own = {}
    mfm = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if mfm:
        try:
            fm = yaml.safe_load(mfm.group(1)) or {}
            own = {k: fm[k] for k in USER_OWNED if fm.get(k) is not None}
            if fm.get("created"):
                own["_created"] = str(fm["created"])
        except yaml.YAMLError:
            own = {"_bad": True}
    mu = re.search(re.escape(UN_START) + r"\n?(.*?)\n?" + re.escape(UN_END), t, re.S)
    return own, (mu.group(1) if mu else None)


_TBL_LINK = re.compile(r"\[\[([^\]|\\]+)\|([^\]]*)\]\]")


def write(path, text):
    """Inside markdown table rows an unescaped | in [[target|alias]] splits the cell; escape it as \\|."""
    text = "\n".join(_TBL_LINK.sub(lambda m: "[[%s\\|%s]]" % (m.group(1), m.group(2)), ln) if ln.lstrip().startswith("|") else ln
                     for ln in text.split("\n"))
    if path.is_relative_to(VAULT) and os.environ.get("FISHING_VISUALS") != "0":
        import visuals  # set FISHING_VISUALS=0 to generate without them
        text = visuals.apply(str(path.relative_to(VAULT)), text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf8", newline="\n")


def fm_block(d):
    return "---\n" + jdump_yaml(d) + "---\n"


def clean(v):
    """Make a value safe inside a single-line Dataview inline field."""
    return re.sub(r"\s*\n\s*", " ", str(v)).replace("]", ")")


def dc(i):
    """Display color: strip a leading 'Unconfirmed -' marker (status lives in the color_confirmed frontmatter flag)."""
    c = i["color"]
    return re.sub(r"^unconfirmed\W*", "", c, flags=re.I).strip() or c


def span(color, txt):
    return f"<span style='color: {color};'>{txt}</span>"


DEPTH_START, DEPTH_END = "<!-- AI-DEPTH-START -->", "<!-- AI-DEPTH-END -->"


def render_depth(rec, heading):
    """Render the optional Phase-2 `depth` block (local-LLM, grounded-only). Empty if absent."""
    d = rec.get("depth")
    if not d or not d.get("entries"):
        return []
    out = [f"## {heading}\n", DEPTH_START]
    for e in d["entries"]:
        tag = " *(general practice)*" if e.get("basis") == "general-practice" else ""
        h = clean(e["heading"]).rstrip(" .:;")
        h += "" if h.endswith(("?", "!")) else "."
        out.append(f"**{h}**{tag} {clean(e['text'])}\n")
    meta = d.get("meta", {})
    out.append("> [!methodology-and-sources]- How this section was made\n"
               f"> Drafted by a local model ({meta.get('writer', '?')}) from this note's own recorded fields, "
               f"then fact-checked by a second model ({meta.get('judge', '?')}). Entries marked general practice "
               "are generic technique, not facts about this specific lure.\n")
    out.append(DEPTH_END + "\n")
    return out


def main():
    models = {}
    for f in sorted((WORK / "models").glob("*.json")):
        m = json.loads(f.read_text(encoding="utf8"))
        models[m["model_slug"]] = m
    items = [json.loads(f.read_text(encoding="utf8")) for f in sorted((WORK / "items").glob("*.json"))]
    _dp = WORK / "derived"
    _sp19 = importlib.util.spec_from_file_location("d19", str(Path(__file__).resolve().parent / "19_derive_fields.py"))
    _d19 = importlib.util.module_from_spec(_sp19); _sp19.loader.exec_module(_d19)
    CF19 = _d19.CF
    CATCOL = {f_.stem: json.loads(f_.read_text(encoding="utf8")) for f_ in sorted((WORK / "catalog_colors").glob("*.json"))} if (WORK / "catalog_colors").exists() else {}
    SUBS = json.loads((_dp / "substitutes.json").read_text(encoding="utf8")) if (_dp / "substitutes.json").exists() else {}
    DER_M = json.loads((_dp / "models.json").read_text(encoding="utf8")) if (_dp / "models.json").exists() else {}
    DER_I = json.loads((_dp / "items.json").read_text(encoding="utf8")) if (_dp / "items.json").exists() else {}
    by_model = defaultdict(list)
    for i in items:
        by_model[i["model_slug"]].append(i)
    TAX = json.loads((WORK / "techniques" / "_taxonomy.json").read_text(encoding="utf8")) if (WORK / "techniques" / "_taxonomy.json").exists() else {"families": {}, "techniques": []}
    TREC = {t["slug"]: json.loads((WORK / "techniques" / f"{t['slug']}.json").read_text(encoding="utf8")) for t in TAX["techniques"]}
    TFAMS = {k: v["name"] for k, v in TAX["families"].items()}
    CATCOLC = {f_.stem: json.loads(f_.read_text(encoding="utf8")) for f_ in sorted((WORK / "catalog_colors").glob("*.json")) if f_.stem in {x.stem for x in (WORK / "catalog").glob("*.json")}} if (WORK / "catalog_colors").exists() and (WORK / "catalog").exists() else {}
    _att_ok = lambda fn_: (VAULT / "_attachments" / "catalog" / fn_).exists()
    CATALOG = {f_.stem: json.loads(f_.read_text(encoding="utf8")) for f_ in sorted((WORK / "catalog").glob("*.json")) if not f_.name.startswith("_")} if (WORK / "catalog").exists() else {}
    TECH_BY_CAT = defaultdict(list)
    for _t in TAX["techniques"]:
        for _c in TREC[_t["slug"]]["model_categories"]:
            TECH_BY_CAT[_c].append(_t["slug"])
    missing = [i["item_slug"] for i in items if i["model_slug"] not in models]
    assert not missing, missing

    brand_slug = lambda b: re.sub(r"[^a-z0-9]+", "-", b.lower()).strip("-")
    moc_cat = lambda c: f"moc-category-{c}"
    moc_brand = lambda b: f"moc-brand-{brand_slug(b)}"
    moc_color = lambda f: f"moc-color-{f}"
    ROOT_MOC = "moc-fishing-tackle-inventory"

    warnings = []
    n_item = n_model = 0
    eff_qty = {i["item_slug"]: i["quantity"] for i in items}
    by_slug = {i["item_slug"]: i for i in items}
    alias_count = defaultdict(int)
    for i in items:
        m_ = models[i["model_slug"]]
        for a in {f"{model_title(m_)} - {dc(i)}", f"{m_['brand']} {m_['model']} {dc(i)}"}:
            alias_count[a.lower()] += 1
    for m_ in models.values():
        for a in {model_title(m_), f"{m_['brand']} {m_['model']}"}:
            alias_count[a.lower()] += 1
    uniq = lambda al: [a for a in al if alias_count[a.lower()] == 1]

    # ------------------------------------------------------------------ item notes
    for i in items:
        m = models[i["model_slug"]]
        cat = m["category"]
        path = VAULT / "lures" / cat / f"{i['item_slug']}.md"
        own, usernotes = read_existing(path)
        if own.get("_bad"):
            warnings.append(f"skipped (unparseable frontmatter, fix it by hand): {path.name}")
            continue
        sp = m["specs"]
        title = f"{model_title(m)} - {dc(i)}"
        imgs = i.get("images", {})
        actual = imgs.get("actual")
        if actual and not (ATT / actual).exists():
            warnings.append(f"missing image {actual}")
            actual = None
        alts = [a for a in imgs.get("actual_alt_views", []) if (ATT / a).exists()]
        conf = i["id_confidence"]
        fm = {
            "type": "fishing-lure",
            "tags": ["fishing/lure", f"fishing/{cat}/{m.get('subcategory', 'other')}",
                     f"fishing/brand/{brand_slug(m['brand'])}", f"fishing/color/{i['color_family']}",
                     f"fishing/id/{conf}"],
            "aliases": uniq(dict.fromkeys([title, f"{m['brand']} {m['model']} {dc(i)}"])) or [i["item_slug"]],
            "status": "seedling",
            "certainty": {"high": "established", "medium": "provisional", "low": "speculative"}[conf],
            "created": own.get("_created", TODAY), "modified": TODAY,
            "link-up": f"[[{i['model_slug']}]]",
            "link-related": [f"[[{moc_cat(cat)}]]", f"[[{moc_brand(m['brand'])}]]", f"[[{moc_color(i['color_family'])}]]"],
            "batch_id": i["batch_id"],
            "item_slug": i["item_slug"],
            "model_slug": i["model_slug"],
            "brand": m["brand"], "model": m["model"], "size_label": m.get("size_label"),
            "category": cat, "subcategory": m.get("subcategory"),
            "color": dc(i), "color_confirmed": i["color_confirmed"], "color_family": i["color_family"],
            "quantity": own.get("quantity", i["quantity"]),
            "inventory_status": own.get("inventory_status", i["inventory_status"]),
            "storage_location": own.get("storage_location", ""),
            "confidence_bait": own.get("confidence_bait", False),
            "condition_notes": own.get("condition_notes", i.get("condition_notes", "")),
            "hook_mods": i.get("hook_mods", []),
            "length_in": sval(sp, "length_in"), "weight_oz": sval(sp, "weight_oz"),
            "depth_min_ft": sval(sp, "depth_min_ft"), "depth_max_ft": sval(sp, "depth_max_ft"),
            "buoyancy": sval(sp, "buoyancy"), "sound_profile": sval(sp, "sound_profile"),
            "id_confidence": conf, "conf_rank": {"low": 0, "medium": 1, "high": 2}[conf], "needs_human_review": i["needs_human_review"],
            "review_reasons": i.get("review_reasons", []),
            "image": actual,
        }
        _di = DER_I.get(i["item_slug"])
        if _di:
            _rf = _di["regional_fit_nefl"]["labels"]
            fm["display_title"] = _di["display_title"]
            fm["regional_fit_tannic"] = _rf["tannic"]
            fm["regional_fit_stained"] = _rf["stained"]
            fm["regional_fit_clear"] = _rf["clear"]
            _dmv = DER_M.get(i["model_slug"])
            if _dmv:
                fm["depth_mode"] = _dmv["depth_mode"]
        fm = {k: v for k, v in fm.items() if v is not None}
        fm.setdefault("quantity", i["quantity"])
        fm.setdefault("condition_notes", "")
        eff_qty[i["item_slug"]] = fm["quantity"]
        b = []
        b.append(f"# {title}\n")
        if actual:
            b.append(f"![[{actual}]]\n")
        if alts:
            _lab, _lure = [], 0
            for _gi, _g in enumerate(i["provenance"]["photo_groups"]):
                for _pi, _p in enumerate(_g):
                    if _gi == 0 and _pi == 0:
                        continue
                    _lab.append("Another view of this lure" if _gi == 0 else (f"Lure {_gi + 1} of this colorway" + (f", view {_pi + 1}" if _pi else "")))
            _rows = []
            for _k, _a in enumerate(alts):
                _name = imgs["actual_alt_views"][_k] if _k < len(imgs["actual_alt_views"]) else _a
                _rows.append(f"> **{_lab[_k] if _k < len(_lab) else 'Another photo'}**\n> ![[{_a}]]\n>")
            b.append("> [!example] More views of my lure" + ("s" if i["quantity"] > 1 else "") + "\n" + "\n".join(_rows) + "\n")
        off = (i.get("images") or {}).get("official")
        if off and (VAULT / "_attachments" / "lures" / off).exists():
            src = (i["images"].get("official_source_url") or "").strip()
            b.append("> [!example]- Official reference photo\n> ![[" + off + "]]\n>\n> Retailer product photo of this colorway, for comparison with my lure"
                     + (f" (source: {src})" if src else "") + ".\n")
        b.append(f"> [!abstract] Overview\n> {span('#FFC700', title)} - quantity **{fm['quantity']}**, "
                 f"identification confidence **{conf}**. Model note: {wl(i['model_slug'], model_title(m))}. "
                 f"Category: {wl(moc_cat(cat), CAT_LABEL[cat])}.\n")
        if i["needs_human_review"]:
            rs = "\n".join(f"> - {r}" for r in i.get("review_reasons", [])) or "> - (no reasons recorded)"
            b.append(f"> [!warning] {span('#FF00DC', 'Needs human review')}\n"
                     f"> Colorway {'name is confirmed' if i['color_confirmed'] else 'name is NOT confirmed'}; "
                     f"identification is {conf}.\n{rs}\n")
        elif i.get("review_reasons"):
            rs = "\n".join(f"> - {r}" for r in i["review_reasons"])
            b.append(f"> [!attention] Verification notes\n{rs}\n")
        b.append("## Identification\n")
        b.append(f"[**Colorway**:: {dc(i)}]\n")
        b.append(f"[**Colorway-Confirmed**:: {'yes' if i['color_confirmed'] else 'no (descriptive placeholder)'}]\n")
        b.append(f"[**Color-Family**:: {wl(moc_color(i['color_family']), FAM_LABEL[i['color_family']])}]\n")
        b.append(f"[**Appearance**:: {clean(i['color_description'])}]\n")
        if i.get("hook_mods"):
            b.append(f"[**Hook-Mods**:: {clean('; '.join(i['hook_mods']))}]\n")
        if fm.get("condition_notes"):
            b.append(f"[**Condition**:: {clean(fm['condition_notes'])}]\n")
        b.append("> [!methodology-and-sources]- Identification evidence\n> "
                 + i["provenance"]["identification_evidence"].replace("\n", "\n> ") + "\n>\n"
                 f"> Source photos: {', '.join(i['provenance']['source_photos'])}\n")
        b.append("## Model specs (inherited)\n")
        rows = []
        for k, lab in [("length_in", "Length (in)"), ("weight_oz", "Weight (oz)"), ("depth_min_ft", "Min depth (ft)"),
                       ("depth_max_ft", "Max depth (ft)"), ("buoyancy", "Buoyancy"), ("sound_profile", "Sound")]:
            if k in fm:
                rows.append(f"| {lab} | {fm[k]} |")
        if rows:
            b.append("| Spec | Value |\n|---|---|\n" + "\n".join(rows) + f"\n\nSources and basis for each spec are on {wl(i['model_slug'], 'the model note')}.\n")
        else:
            b.append(f"No length, weight or depth is confirmed for this model yet. Any other cited specs are on {wl(i['model_slug'], 'the model note')}.\n")
        fam_cond, fam_txt = FAM_GUIDE[i["color_family"]]
        b.append("## Using this color\n")
        b.append(f"> [!helpful-tip] {FAM_LABEL[i['color_family']]} at a glance\n> Best in: {fam_cond}. Full notes: {wl(moc_color(i['color_family']))}. "
                 f"Retrieve, cover and gear tactics for this bait are on {wl(i['model_slug'], model_title(m))}.\n")
        b.extend(render_depth(i, "Color guidance"))
        sim = [x_ for x_ in i.get("similar", []) if x_["slug"] in by_slug]
        if sim:
            b.append("## Similar finishes in my box\n")
            b.append("Closest by visible finish, from a text-similarity match of the color descriptions (not an official pairing):\n")
            b.extend(f"- {wl(x_['slug'], (lambda c_: c_ if len(c_) <= 48 else c_[:45].rstrip() + '...')(dc(by_slug[x_['slug']])) + ' (' + model_title(models[by_slug[x_['slug']]['model_slug']]) + ')')}" for x_ in sim)
            b.append("")
        b.append("## My notes\n")
        b.append(f"{UN_START}\n{usernotes if usernotes is not None else ''}\n{UN_END}\n")
        sibs = [x for x in by_model[i["model_slug"]] if x["item_slug"] != i["item_slug"]][:4]
        b.append("## Related\n")
        b.append(f"- Model: {wl(i['model_slug'], model_title(m))}\n- Brand: {wl(moc_brand(m['brand']), m['brand'])}\n"
                 f"- Category: {wl(moc_cat(cat), CAT_LABEL[cat])}\n- Color family: {wl(moc_color(i['color_family']), FAM_LABEL[i['color_family']])}")
        if sibs:
            b.append("- Other colorways of this model: " + ", ".join(wl(s["item_slug"], dc(s)) for s in sibs))
        b.append("")
        write(path, fm_block(fm) + "\n".join(b) + "\n")
        n_item += 1


    def role_section(slug, m):
        cat_ = m["category"]
        peers = [k for k, v in models.items() if v["category"] == cat_ and k != slug]
        mx = sval(m["specs"], "depth_max_ft")
        mn = sval(m["specs"], "depth_min_ft")
        out = ["## Role in my tackle box\n"]
        rows = [f"| Owned | {len(by_model.get(slug, []))} colorways, {sum(eff_qty[x['item_slug']] for x in by_model.get(slug, []))} lures |"]
        if mx is not None:
            pd = [(k, sval(models[k]["specs"], "depth_max_ft")) for k in peers if sval(models[k]["specs"], "depth_max_ft") is not None]
            deeper = sum(1 for _, d_ in pd if d_ > mx)
            rows.append(f"| Cited depth | {mn if mn is not None else '?'} to {mx} ft |")
            rows.append(f"| Depth rank in category | {deeper + 1} of {len(pd) + 1} models with a cited depth (1 = deepest) |")
            same = [k for k, d_ in pd if abs(d_ - mx) <= 2]
            if same:
                rows.append("| Similar depth | " + ", ".join(wl(k, model_title(models[k])) for k in sorted(same)[:5]) + " |")
        else:
            rows.append(f"| Cited depth | none, so it cannot be ranked against the other {len(peers)} {CAT_LABEL[cat_].lower()} |")
        for key, lab in (("buoyancy", "Buoyancy"), ("sound_profile", "Sound")):
            v_ = sval(m["specs"], key)
            if v_:
                same = [k for k in peers if sval(models[k]["specs"], key) == v_]
                rows.append(f"| {lab} | {v_}; {len(same)} other {CAT_LABEL[cat_].lower()} share it |")
        out.append("| Fact | Value |\n|---|---|\n" + "\n".join(rows) + "\n")
        out.append(f"Built from cited specs only; see {wl('guide-depth-coverage', 'Depth coverage')} and {wl('guide-pick-a-bait', 'Pick a bait')} for the whole box.\n")
        return out

    # ------------------------------------------------------------------ model notes
    for slug, m in sorted(models.items()):
        cat = m["category"]
        path = VAULT / "models" / cat / f"{slug}.md"
        own, usernotes = read_existing(path)
        if own.get("_bad"):
            warnings.append(f"skipped (unparseable frontmatter, fix it by hand): {path.name}")
            continue
        its = by_model.get(slug, [])
        qty = sum(eff_qty[x["item_slug"]] for x in its)
        title = model_title(m)
        body = m["body"]
        tac = m.get("tactics", {})
        sp = m["specs"]
        rel = [r for r in m.get("related_models", []) if r in models]
        fm = {
            "type": "fishing-lure-model",
            "tags": ["fishing/lure-model", f"fishing/{cat}/{m.get('subcategory', 'other')}",
                     f"fishing/brand/{brand_slug(m['brand'])}"],
            "aliases": uniq(dict.fromkeys([title, f"{m['brand']} {m['model']}"])) or [slug],
            "status": "seedling", "certainty": "provisional", "created": own.get("_created", TODAY), "modified": TODAY,
            "link-up": f"[[{moc_cat(cat)}]]",
            "link-related": [f"[[{moc_brand(m['brand'])}]]"] + [f"[[{r}]]" for r in rel],
            "model_slug": slug, "brand": m["brand"], "model": m["model"], "size_label": m.get("size_label"),
            "category": cat, "subcategory": m.get("subcategory"),
            "colorways_in_inventory": len(its), "total_quantity": qty,
        }
        for k in ("length_in", "weight_oz", "depth_min_ft", "depth_max_ft", "buoyancy", "sound_profile", "msrp_usd"):
            if sval(sp, k) is not None:
                fm[k] = sval(sp, k)
        _tac = m.get("tactics") or {}
        for _k, _src in (("seasons", "season"), ("clarities", "water_clarity"), ("cover", "cover")):
            if _tac.get(_src):
                fm[_k] = list(_tac[_src])
        _dm = DER_M.get(slug)
        if _dm:
            fm["depth_mode"] = _dm["depth_mode"]
            for _w, _l in _dm["regional_fit_nefl"]["labels"].items():
                fm["regional_fit_" + _w] = _l
        fm = {k: v for k, v in fm.items() if v is not None}
        b = [f"# {title}\n"]
        b.append(f"> [!abstract] Overview\n> {body['overview']}\n")
        b.append(f"[**Inventory**:: {len(its)} colorways, {qty} lures]\n")
        b.append("## Specs\n")
        if sp:
            rows = []
            for k, v in sp.items():
                src = v.get("source_url")
                srcs = f"[source]({src})" if src else ""
                rows.append(f"| {k} | {v['value']} | {v['basis']} | {srcs} |")
            b.append("| Spec | Value | Basis | Source |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
        else:
            b.append("> [!warning] No specs confirmed\n> No manufacturer or retailer spec could be cited for this model, so none are listed. Do not infer them.\n")
        b.append("## How it works\n")
        b.append(body["action_mechanics"] + "\n")
        b.append("## Conditions and forage\n")
        b.append(body["conditions_and_forage"] + "\n")
        if tac:
            rows = []
            for k, lab in [("water_clarity", "Water clarity"), ("season", "Season"), ("cover", "Cover"),
                           ("forage", "Forage"), ("target_species", "Target species")]:
                if tac.get(k):
                    rows.append(f"| {lab} | {', '.join(tac[k])} |")
            if "water_temp_min_f" in tac or "water_temp_max_f" in tac:
                rows.append(f"| Water temp (F) | {tac.get('water_temp_min_f', '?')} to {tac.get('water_temp_max_f', '?')} |")
            if rows:
                b.append("| Tactic profile | |\n|---|---|\n" + "\n".join(rows) + "\n")
        b.append("## Cover tactics\n")
        b.append(body["cover_tactics"] + "\n")
        b.append("## Retrieves\n")
        for rv in body.get("retrieve_variations", []):
            b.append(f"### {rv['name']}\n[**Retrieve-{re.sub(r'[^A-Za-z0-9]+', '-', rv['name']).strip('-')}**:: {clean(rv['how'])}]\n\n*When:* {rv['when']}\n")
        b.append("## Gear and knots\n")
        g = []
        for k, lab in [("line_rec", "Line"), ("rod_rec", "Rod"), ("reel_ratio_rec", "Reel ratio"), ("knot_rec", "Knot")]:
            if tac.get(k):
                g.append(f"[**{lab}**:: {tac[k]}]")
        if g:
            b.append("\n".join(g) + "\n")
        b.append(body["gear_and_knots"] + "\n")
        b.append("## Hardware and tuning\n")
        b.append(body["hardware_and_tuning"] + "\n")
        b.extend(role_section(slug, m))
        if _dm:
            _lb = _dm["regional_fit_nefl"]["labels"]
            _rs = "".join(f"- {r}\n" for r in _dm["regional_fit_nefl"]["reasons"]) or "- no strong traits either way\n"
            b.append("## Regional fit: North Florida\n")
            b.append(f"[**Depth-Mode**:: {_dm['depth_mode']} ({_dm['depth_mode_basis']})]\n")
            b.append("| Water type | Fit |\n|---|---|\n" + "\n".join(f"| {w} | {l} |" for w, l in _lb.items()) + "\n")
            b.append("*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see "
                     + wl("guide-north-florida-water-types", "North Florida water types") + ". Adjust after you fish it.*\n\n" + _rs)
        if body.get("comparisons"):
            b.append("## Compared with other models in this inventory\n")
            b.append(body["comparisons"] + "\n")
        _sb = [x for x in SUBS.get(slug, []) if x["slug"] in models][:3]
        if _sb:
            b.append("## If this one is not working: closest substitutes in my box\n")
            b.append("| Substitute | Why (from recorded specs and tactics) | Lures |\n|---|---|---|")
            for x in _sb:
                b.append(f"| {wl(x['slug'], model_title(models[x['slug']]))} | {'; '.join(x['reasons']) or 'text similarity only, no shared recorded trait'} | {sum(eff_qty[y['item_slug']] for y in by_model.get(x['slug'], []))} |")
            b.append("\n*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*\n")
        b.extend(render_depth(m, "Field notes"))
        _cc = CATCOL.get(slug) or {}
        if _cc.get("colors"):
            _own = {re.sub(r"[^a-z0-9]", "", dc(x).lower()) for x in its if x.get("color_confirmed")}
            _cols = []
            for c_ in _cc["colors"]:
                fam_ = name_family(c_["name"])
                _cols.append((c_, fam_, re.sub(r"[^a-z0-9]", "", c_["name"].lower()) in _own))
            b.append("## All catalog colorways\n")
            b.append(f"> [!example]- {len(_cols)} colorways listed by the retailer ({sum(1 for _, _, o_ in _cols if o_)} marked as in my box)\n"
                     "> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). "
                     "An 'in my box' tag means a confirmed colorway of mine has the same name.\n>")
            b.append("> | | | | |\n> |---|---|---|---|")
            for k0_ in range(0, len(_cols), 4):
                row_ = _cols[k0_:k0_ + 4]
                row_ += [(None, None, None)] * (4 - len(row_))
                b.append("> | " + " | ".join((f"![[{c_['file']}\\|110]]<br>{clean(c_['name']).replace('|', '/')}{' (mine)' if o_ else ''}" if c_ else "") for c_, _f, o_ in row_) + " |")
            b.append("")
            b.append("### Best fits by water type (name-based, general practice)\n")
            b.append("| Water | Colorways (strongest first) |\n|---|---|")
            for wi_, wt_ in enumerate(("tannic", "stained", "clear")):
                scored = sorted([(CF19[f_][wi_], c_["name"], o_) for c_, f_, o_ in _cols if f_ in CF19], key=lambda z: (-z[0], not z[2], z[1].lower()))
                top = [f"{clean(n_)}{' (mine)' if o_ else ''}" for sc_, n_, o_ in scored if sc_ >= 3][:6]
                b.append(f"| {wt_} | {', '.join(top) if top else '-'} |")
            b.append("\n*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see "
                     + wl("guide-north-florida-water-types", "North Florida water types") + "). It is not a popularity ranking: no sales or catch data is used. Source: "
                     + f"[retailer page]({_cc['chart_url']}).*\n")
        b.append("## Colorways in inventory\n")
        if its:
            b.append("| Colorway | Qty | Confidence |\n|---|---|---|")
            for x in sorted(its, key=lambda z: dc(z).lower()):
                b.append(f"| {wl(x['item_slug'], dc(x))} | {eff_qty[x['item_slug']]} | {x['id_confidence']} |")
            b.append("")
        else:
            b.append("No colorways recorded.\n")
        prov = m.get("provenance", {})
        if prov.get("spec_sources") or prov.get("official_color_chart_url"):
            lines = [f"- {u}" for u in prov.get("spec_sources", [])]
            if prov.get("official_color_chart_url"):
                lines.append(f"- Color chart: {prov['official_color_chart_url']}")
            b.append("> [!methodology-and-sources]- Sources\n" + "\n".join("> " + l for l in lines) +
                     f"\n> Researched {prov.get('researched_at', '')} ({prov.get('researched_by', '')}).\n")
        _tq = [x for x in TECH_BY_CAT.get(cat, []) if TREC[x].get("status") != "planned"]
        if _tq:
            b.append("## Techniques for this bait\n\n" + "\n".join(f"- {wl('tech-' + x, TREC[x]['name'])}" for x in _tq[:12]) + "\n")
        b.append("## My notes\n")
        b.append(f"{UN_START}\n{usernotes if usernotes is not None else ''}\n{UN_END}\n")
        b.append("---\n\n# Related Topics for PKB Expansion\n")
        topics = []
        for r in rel[:2]:
            topics.append((wl(r, model_title(models[r])), "Sibling model in this inventory; compare action, depth and size."))
        topics.append((wl(moc_brand(m["brand"]), m["brand"] + " brand map"), "Every model and colorway from this maker in the inventory."))
        topics.append((wl(moc_cat(cat), CAT_LABEL[cat]), "How this bait fits next to other " + CAT_LABEL[cat].lower() + "."))
        fams = sorted({x["color_family"] for x in its}, key=lambda f: (-sum(1 for x in its if x["color_family"] == f), f))
        for f in fams:
            if len(topics) >= 4:
                break
            topics.append((wl(moc_color(f), FAM_LABEL[f]), "Dominant color family among these colorways."))
        for n_, (t_, why) in enumerate(topics[:4], 1):
            b.append(f"{n_}. **{t_}**\n   - *Connection*: {why}\n")
        write(path, fm_block(fm) + "\n".join(b) + "\n")
        n_model += 1

    # ------------------------------------------------------------------ MOCs
    def item_line(x):
        flag = " (review)" if x["needs_human_review"] else ""
        return f"- {wl(x['item_slug'], dc(x))} x{eff_qty[x['item_slug']]} - {x['id_confidence']}{flag}"

    def moc_fm(title, tags, up):
        return fm_block({"type": "moc", "tags": ["moc", "fishing"] + tags, "aliases": [title], "status": "seedling",
                         "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{up}]]"})

    def models_section(slugs):
        out = []
        for s in sorted(slugs, key=lambda z: model_title(models[z]).lower()):
            its = sorted(by_model.get(s, []), key=lambda z: dc(z).lower())
            out.append(f"## {wl(s, model_title(models[s]))}\n\n{len(its)} colorways, {sum(eff_qty[x['item_slug']] for x in its)} lures.\n")
            out.extend(item_line(x) for x in its)
            out.append("")
        return "\n".join(out)

    cats = sorted({m["category"] for m in models.values()})
    brands = sorted({m["brand"] for m in models.values()})
    fams = sorted({i["color_family"] for i in items})
    for c in cats:
        ms = [s for s, m in models.items() if m["category"] == c]
        its_n = sum(len(by_model[s]) for s in ms)
        txt = moc_fm(f"MOC - {CAT_LABEL[c]}", [f"fishing/{c}"], ROOT_MOC)
        txt += f"# MOC - {CAT_LABEL[c]}\n\n> [!abstract] Overview\n> {len(ms)} models, {its_n} colorways, {sum(eff_qty[x['item_slug']] for s in ms for x in by_model[s])} lures. Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n"
        txt += models_section(ms)
        write(VAULT / "mocs" / f"{moc_cat(c)}.md", txt)
    for br in brands:
        ms = [s for s, m in models.items() if m["brand"] == br]
        txt = moc_fm(f"MOC - {br}", [f"fishing/brand/{brand_slug(br)}"], ROOT_MOC)
        txt += f"# MOC - {br}\n\n> [!abstract] Overview\n> {len(ms)} models, {sum(len(by_model[s]) for s in ms)} colorways, {sum(eff_qty[x['item_slug']] for s in ms for x in by_model[s])} lures. Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n"
        txt += models_section(ms)
        write(VAULT / "mocs" / f"{moc_brand(br)}.md", txt)
    for f in fams:
        its = [i for i in items if i["color_family"] == f]
        cond, guide = FAM_GUIDE[f]
        txt = moc_fm(f"MOC - {FAM_LABEL[f]}", [f"fishing/color/{f}"], ROOT_MOC)
        txt += f"# MOC - {FAM_LABEL[f]}\n\n> [!abstract] Overview\n> {len(its)} colorways, {sum(eff_qty[x['item_slug']] for x in its)} lures. Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}.\n\n"
        txt += f"> [!helpful-tip] When to throw it\n> {cond}.\n\n## Guidance\n\n[**Color-Guidance**:: {guide}]\n\n*General color-selection guidance, not specific to any one model.*\n\n## Colorways\n\n"
        grp = defaultdict(list)
        for x in its:
            grp[x["model_slug"]].append(x)
        for s in sorted(grp, key=lambda z: model_title(models[z]).lower()):
            txt += f"### {wl(s, model_title(models[s]))}\n\n" + "\n".join(item_line(x) for x in sorted(grp[s], key=lambda z: dc(z).lower())) + "\n\n"
        write(VAULT / "mocs" / f"{moc_color(f)}.md", txt)

    # ------------------------------------------------------------------ field guides (deterministic, no LLM)
    GUIDES = [("guide-conditions-matrix", "Conditions matrix"), ("guide-depth-coverage", "Depth coverage"),
              ("guide-color-coverage", "Color coverage"), ("guide-sound-and-buoyancy", "Sound and buoyancy"),
              ("guide-pick-a-bait", "Pick a bait"),
              ("guide-tray-loadouts", "Tray loadouts by season and clarity"),
              ("guide-box-analytics", "Box gaps and redundancy"),
              ("guide-north-florida-water-types", "North Florida water types"),
              ("guide-waters-by-type", "Waters by type, clarity and gauges"),
              ("guide-technique-by-conditions", "Technique by conditions"),
              ("guide-technique-glossary", "Technique glossary"),
              ("glossary-fishing-terms", "Glossary")]

    def mqty(s):
        return sum(eff_qty[x["item_slug"]] for x in by_model.get(s, []))

    def guide_fm(title, extra_tags):
        return fm_block({"type": "fishing-guide", "tags": ["fishing", "fishing/guide"] + extra_tags, "aliases": [title],
                         "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY,
                         "link-up": f"[[{ROOT_MOC}]]"})

    def see_also(me):
        return "## See also\n\n" + "\n".join(f"- {wl(g, t)}" for g, t in GUIDES if g != me) + f"\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"

    def mlink(s):
        return f"{wl(s, model_title(models[s]))} x{mqty(s)}"

    (VAULT / "guides").mkdir(exist_ok=True)
    SEASONS = ["pre-spawn", "spawn", "post-spawn", "summer", "fall", "winter"]
    CLAR = ["clear", "stained", "muddy", "tannic"]
    # 1 conditions matrix
    g = guide_fm("Conditions matrix", ["fishing/planning"]) + "# Conditions matrix: what in my box fits the day\n\n"
    g += ("> [!abstract] How to read this\n> Built from each model's recorded tactics profile (season and water clarity). "
          "Pick the season, then the clarity; the list shows models I own and how many lures of each. "
          "A model appears wherever its profile lists both. Models with no recorded tactics are not shown.\n\n")
    for se in SEASONS:
        g += f"## {se.title()}\n\n"
        any_ = False
        for cl in CLAR:
            ms = [s for s, m in models.items() if se in (m.get("tactics") or {}).get("season", [])
                  and cl in (m.get("tactics") or {}).get("water_clarity", [])]
            if ms:
                any_ = True
                g += f"**{cl.title()} water** ({sum(mqty(s) for s in ms)} lures): " + ", ".join(
                    mlink(s) for s in sorted(ms, key=lambda z: model_title(models[z]).lower())) + "\n\n"
        if not any_:
            g += "No model in this inventory lists this season.\n\n"
    thin = [(se, cl) for se in SEASONS for cl in CLAR[:3]
            if sum(mqty(s) for s, m in models.items() if se in (m.get("tactics") or {}).get("season", [])
                   and cl in (m.get("tactics") or {}).get("water_clarity", [])) < 10]
    g += "## Thin spots\n\n"
    g += ("Season and clarity combinations where fewer than 10 lures fit: " + ", ".join(f"{a} / {b}" for a, b in thin) + ".\n\n") if thin else "None below 10 lures.\n\n"
    g += "> [!info] Caveat\n> Tactics profiles come from the per-model research notes; they describe typical use, not a guarantee for any single day.\n\n"
    write(VAULT / "guides" / "guide-conditions-matrix.md", g + see_also("guide-conditions-matrix"))

    # 2 depth coverage
    with_d = [(s, sval(m["specs"], "depth_min_ft"), sval(m["specs"], "depth_max_ft")) for s, m in models.items()
              if sval(m["specs"], "depth_max_ft") is not None]
    no_d = [s for s, m in models.items() if sval(m["specs"], "depth_max_ft") is None]
    bands = [("Surface to 3 ft", 0, 3), ("4 to 8 ft", 4, 8), ("9 to 14 ft", 9, 14), ("15 ft and deeper", 15, 999)]
    g = guide_fm("Depth coverage", ["fishing/planning"]) + "# Depth coverage: where my box can reach\n\n"
    g += (f"> [!abstract] Overview\n> {len(with_d)} of {len(models)} models have a cited maximum depth; the other {len(no_d)} are listed at the bottom "
          "so the gap is visible. Bands count a model by its maximum depth.\n\n")
    g += "| Band | Models | Lures |\n|---|---|---|\n"
    for lab, lo_, hi_ in bands:
        ms = [s for s, _, mx in with_d if lo_ <= mx <= hi_]
        g += f"| {lab} | {len(ms)} | {sum(mqty(s) for s in ms)} |\n"
    g += "\n## Models with a cited depth\n\n| Model | Min ft | Max ft | Lures |\n|---|---|---|---|\n"
    for s, mn, mx in sorted(with_d, key=lambda r: (r[2], model_title(models[r[0]]).lower())):
        g += f"| {wl(s, model_title(models[s]))} | {mn if mn is not None else '?'} | {mx} | {mqty(s)} |\n"
    g += "\n## No cited depth\n\n" + ", ".join(wl(s, model_title(models[s])) for s in sorted(no_d, key=lambda z: model_title(models[z]).lower())) + "\n\n"
    g += "> [!helpful-tip] Filling the gap\n> Depth figures are only listed when a retailer or maker page states them. Add one to the model note's JSON source if you find it on the package.\n\n"
    write(VAULT / "guides" / "guide-depth-coverage.md", g + see_also("guide-depth-coverage"))

    # 3 color coverage
    cats_ = sorted({m["category"] for m in models.values()})
    cnt = defaultdict(int)
    for x in items:
        cnt[(x["color_family"], models[x["model_slug"]]["category"])] += eff_qty[x["item_slug"]]
    g = guide_fm("Color coverage", ["fishing/planning"]) + "# Color coverage: families by bait type\n\n"
    g += "> [!abstract] Overview\n> Lure counts (by quantity) per color family and category. Zeros are gaps in the box, not errors.\n\n"
    g += "| Family | " + " | ".join(CAT_LABEL[c] for c in cats_) + " | Total |\n|---|" + "---|" * (len(cats_) + 1) + "\n"
    for f_ in sorted(fams, key=lambda z: -sum(cnt[(z, c)] for c in cats_)):
        row = [cnt[(f_, c)] for c in cats_]
        g += f"| {wl(moc_color(f_), FAM_LABEL[f_])} | " + " | ".join(str(v) for v in row) + f" | {sum(row)} |\n"
    empty = [f"{FAM_LABEL[f_]} / {CAT_LABEL[c]}" for f_ in fams for c in cats_ if cnt[(f_, c)] == 0]
    g += "\n## Empty cells\n\n" + (", ".join(empty) + ".\n\n" if empty else "None.\n\n")
    g += f"> [!info] Note\n> Families come from the colorway descriptions; {sum(1 for x in items if not x.get('color_confirmed'))} colorway names are still unconfirmed, so a family reflects the visible finish, not an official name.\n\n"
    write(VAULT / "guides" / "guide-color-coverage.md", g + see_also("guide-color-coverage"))

    # 4 sound and buoyancy
    sb = [(s, sval(m["specs"], "buoyancy"), sval(m["specs"], "sound_profile")) for s, m in models.items()]
    g = guide_fm("Sound and buoyancy", ["fishing/planning"]) + "# Sound and buoyancy\n\n"
    g += (f"> [!abstract] Overview\n> Buoyancy is cited for {sum(1 for r in sb if r[1])} models and sound profile for {sum(1 for r in sb if r[2])} of {len(models)}. "
          "Only cited values are shown; the rest are unknown, not assumed.\n\n")
    for lab, idx in (("Buoyancy", 1), ("Sound profile", 2)):
        g += f"## {lab}\n\n"
        groups = defaultdict(list)
        for r in sb:
            groups[r[idx] or "not cited"].append(r[0])
        for k in sorted(groups, key=lambda z: (z == "not cited", str(z))):
            g += f"**{k}** ({len(groups[k])} models, {sum(mqty(s) for s in groups[k])} lures): " + ", ".join(
                wl(s, model_title(models[s])) for s in sorted(groups[k], key=lambda z: model_title(models[z]).lower())) + "\n\n"
    write(VAULT / "guides" / "guide-sound-and-buoyancy.md", g + see_also("guide-sound-and-buoyancy"))

    # 6 pick a bait (decision lists per category)
    g = guide_fm("Pick a bait", ["fishing/planning"]) + "# Pick a bait: start here\n\n"
    g += ("> [!abstract] How to use\n> Choose the bait type, then the depth you need to reach, then the water clarity. "
          "Depth comes only from cited specs; models without one are listed separately. Clarity comes from each model's recorded tactics.\n\n")
    for c_ in cats_:
        g += f"## {CAT_LABEL[c_]}\n\n"
        ms_ = [s for s, m in models.items() if m["category"] == c_]
        for lab, lo_, hi_ in bands:
            bm = [s for s in ms_ if (lambda d_: d_ is not None and lo_ <= d_ <= hi_)(sval(models[s]["specs"], "depth_max_ft"))]
            if not bm:
                continue
            g += f"**{lab}**\n\n"
            for cl in CLAR[:3]:
                cm = [s for s in bm if cl in (models[s].get("tactics") or {}).get("water_clarity", [])]
                if cm:
                    g += f"- {cl.title()} water: " + ", ".join(mlink(s) for s in sorted(cm, key=lambda z: model_title(models[z]).lower())) + "\n"
            g += "\n"
        nd = [s for s in ms_ if sval(models[s]["specs"], "depth_max_ft") is None]
        if nd:
            g += "**Depth not cited**\n\n- " + ", ".join(mlink(s) for s in sorted(nd, key=lambda z: model_title(models[z]).lower())) + "\n\n"
    write(VAULT / "guides" / "guide-pick-a-bait.md", g + see_also("guide-pick-a-bait"))


    # 7 north florida water types (rubric explainer + what in my box fits; general practice, rule-derived)
    if DER_M:
        g = guide_fm("North Florida water types", ["fishing/planning", "fishing/region/north-florida"]) + "# North Florida water types and how my box rates\n\n"
        g += ("> [!abstract] What this is\n> A rule-based rating of each model and color family for three water types common in North Florida. "
              "It is general practice, not a measurement: ratings come from each bait's cited traits (sound, depth, category) and its color family. "
              "Adjust after fishing and edit the rule table in `19_derive_fields.py`.\n\n")
        g += ("## The three water types\n\n"
              "- **Tannic**: tea- or coffee-colored water stained by tannins from leaves and cypress; common in blackwater rivers and cypress lakes. "
              "Light penetrates little, so sound, profile and contrast matter more than subtle finish.\n"
              "- **Stained**: green-to-brown water with some visibility, typical of many lakes and river reaches.\n"
              "- **Clear**: good visibility; natural finishes and subtle action tend to matter more.\n\n")
        g += "## Color family rating (strong / good / situational / weak)\n\n| Color family | Tannic | Stained | Clear |\n|---|---|---|---|\n"
        seen_f = {}
        for i_ in items:
            seen_f.setdefault(i_["color_family"], DER_I[i_["item_slug"]]["color_rating"])
        LB = {3: "strong", 2: "good", 1: "situational", 0: "weak"}
        for f_ in sorted(seen_f):
            r_ = seen_f[f_]
            g += f"| {wl(moc_color(f_), FAM_LABEL[f_])} | {LB[r_['tannic']]} | {LB[r_['stained']]} | {LB[r_['clear']]} |\n"
        g += "\n"
        for w_ in ("tannic", "stained", "clear"):
            top = sorted([s_ for s_ in models if DER_M[s_]["regional_fit_nefl"]["scores"][w_] >= 3],
                         key=lambda z: model_title(models[z]).lower())
            g += f"## Models rated strong for {w_} water\n\n"
            g += (", ".join(mlink(s_) for s_ in top) if top else "None reach the top rating under the current rules.") + "\n\n"
        g += ("## Depth modes\n\n"
              "- **surface**: topwater, fished on top.\n- **fixed-dive**: bill sets a running depth; the depth cited is the manufacturer or retailer figure.\n"
              "- **variable-countdown**: lipless baits; depth is controlled by how long you let it sink.\n"
              "- **suspending-fixed**: suspending jerkbaits that hold a set depth.\n- **unknown**: no cited depth yet.\n")
        write(VAULT / "guides" / "guide-north-florida-water-types.md", g + see_also("guide-north-florida-water-types"))

    # 6 tray loadouts + 7 box analytics (deterministic, from recorded tactics/specs; no LLM)
    _CLMAP = {"tannic": {"tannic", "stained", "muddy"}, "stained": {"stained", "muddy"}, "clear": {"clear"}}

    def _best_item(slug, cl):
        its_ = [x for x in by_model.get(slug, []) if eff_qty[x["item_slug"]] > 0]
        if not its_:
            return None
        return sorted(its_, key=lambda x: (-(DER_I.get(x["item_slug"], {}).get("color_rating", {}).get(cl, 0)), -eff_qty[x["item_slug"]], x["item_slug"]))[0]

    g = guide_fm("Tray loadouts by season and clarity", ["fishing/planning"]) + "# Tray loadouts: what to put in the tray\n\n"
    g += ("> [!abstract] How these trays are built\n> For each season and water clarity: take the models whose recorded tactics list that season and a matching clarity "
          "(tannic water also takes stained and muddy profiles; stained also takes muddy), rank them by the regional-fit score for that clarity, "
          "then take at most two per bait type, up to eight models. For each pick the table names the colorway in my box with the best color rating for that clarity. "
          "Ratings and fit scores are rule-based general practice (see [[guide-north-florida-water-types]]); they are a starting point, not a prediction.\n\n")
    g += "> [!warning] Thin seasons\n> Few models list winter or spawn in their tactics, so those trays are short. That is a gap in the box or in the research, not a sign nothing works.\n\n"
    for se in SEASONS:
        g += f"## {se.title()}\n\n"
        for cl in ("tannic", "stained", "clear"):
            cands = [x for x, m in models.items() if se in (m.get("tactics") or {}).get("season", [])
                     and _CLMAP[cl] & set((m.get("tactics") or {}).get("water_clarity", [])) and _best_item(x, cl)]
            cands.sort(key=lambda x: (-DER_M.get(x, {}).get("regional_fit_nefl", {}).get("scores", {}).get(cl, 0), -mqty(x), x))
            tray, per = [], {}
            for x in cands:
                c_ = models[x]["category"]
                if per.get(c_, 0) >= 2:
                    continue
                per[c_] = per.get(c_, 0) + 1
                tray.append(x)
                if len(tray) == 8:
                    break
            g += f"### {cl.title()} water\n\n"
            if not tray:
                g += "No model in the box lists this season and clarity yet.\n\n"
                continue
            g += "| Model | Type | Depth (ft) | Colorway to tie on |\n|---|---|---|---|\n"
            for x in tray:
                m_ = models[x]
                dmn, dmx = sval(m_["specs"], "depth_min_ft"), sval(m_["specs"], "depth_max_ft")
                dep = "unknown" if dmx is None else f"{dmn if dmn is not None else '?'} to {dmx}"
                bi = _best_item(x, cl)
                g += f"| {wl(x, model_title(m_))} | {m_['category']} | {dep} | {wl(bi['item_slug'], dc(bi))} |\n"
            g += "\n"
    write(VAULT / "guides" / "guide-tray-loadouts.md", g + see_also("guide-tray-loadouts"))

    g = guide_fm("Box gaps and redundancy", ["fishing/maintenance"]) + "# Box gaps and redundancy\n\n"
    g += ("> [!abstract] What this shows\n> Counts computed from the recorded specs and tactics of every model in the box. Unknown values are counted as unknown, never guessed. "
          "Use it to decide what to research, what to buy, and what you already own twice.\n\n")
    bands = [("0 to 3 ft", 0, 3), ("3 to 8 ft", 3, 8), ("8 to 15 ft", 8, 15), ("15 ft and deeper", 15, 99)]
    known_d = {x: (sval(m["specs"], "depth_min_ft"), sval(m["specs"], "depth_max_ft")) for x, m in models.items()}
    g += "## Depth coverage\n\nA model counts in every band its recorded depth range overlaps.\n\n| Depth band | Models | Lures |\n|---|---|---|\n"
    for lab, lo, hi in bands:
        ms = [x for x, (a, b) in known_d.items() if b is not None and b >= lo and (a if a is not None else 0) <= hi]
        g += f"| {lab} | {len(ms)} | {sum(mqty(x) for x in ms)} |\n"
    unk = sorted(x for x, (a, b) in known_d.items() if b is None)
    surf = [x for x in unk if DER_M.get(x, {}).get("depth_mode") == "surface"]
    g += f"\n{len(unk)} models have no recorded depth ({len(surf)} of them are topwater, fished on the surface). Research queue: " + ", ".join(wl(x, model_title(models[x])) for x in unk if x not in surf) + "\n\n"
    g += "## Season and clarity coverage\n\nModels whose tactics list each season or clarity.\n\n| Season | Models |\n|---|---|\n"
    for se in SEASONS:
        n_ = sum(1 for m in models.values() if se in (m.get("tactics") or {}).get("season", []))
        g += f"| {se} | {n_}{' (thin)' if n_ < 10 else ''} |\n"
    g += "\n| Clarity | Models |\n|---|---|\n"
    for cl in CLAR:
        n_ = sum(1 for m in models.values() if cl in (m.get("tactics") or {}).get("water_clarity", []))
        g += f"| {cl} | {n_}{' (thin)' if n_ < 10 else ''} |\n"
    g += "\n## Type by buoyancy\n\n| Type | floating | suspending | sinking | unknown |\n|---|---|---|---|---|\n"
    for c_ in sorted({m["category"] for m in models.values()}):
        row = [sval(m["specs"], "buoyancy") or "unknown" for m in models.values() if m["category"] == c_]
        g += f"| {c_} | " + " | ".join(str(sum(1 for r in row if r == b_)) for b_ in ("floating", "suspending", "sinking", "unknown")) + " |\n"
    g += "\n## Color family stock\n\n| Color family | Colorways | Lures | Models |\n|---|---|---|---|\n"
    fam = {}
    for it in items:
        f_ = fam.setdefault(it.get("color_family") or "unknown", {"c": 0, "q": 0, "m": set()})
        f_["c"] += 1; f_["q"] += eff_qty[it["item_slug"]]; f_["m"].add(it["model_slug"])
    for k, v in sorted(fam.items(), key=lambda kv: -kv[1]["q"]):
        g += f"| {k} | {v['c']} | {v['q']} | {len(v['m'])} |\n"
    g += "\n## Possible redundancy (3 or more colorways of one model in one color family)\n\n"
    red = []
    for x in sorted(models):
        cnt = {}
        for it in by_model.get(x, []):
            cnt.setdefault(it.get("color_family") or "unknown", []).append(it)
        for f_, l_ in cnt.items():
            if len(l_) >= 3:
                red.append((x, f_, l_))
    if red:
        g += "These are candidates to review, not duplicates: different finishes in one family can fish differently.\n\n"
        for x, f_, l_ in red:
            g += f"- {wl(x, model_title(models[x]))}, {f_}: " + ", ".join(wl(it["item_slug"], dc(it)) for it in l_) + "\n"
    else:
        g += "None found.\n"
    g += "\nSee also the consolidation queue in the pipeline folder (`data/derived/consolidation_queue.md`) for same-name and near-duplicate colorways.\n\n"
    g += "## Spec gaps to research or confirm\n\n"
    for key, lab in (("buoyancy", "buoyancy"), ("sound_profile", "sound")):
        ms = sorted(x for x, m in models.items() if sval(m["specs"], key) in (None, "unknown"))
        g += f"- No recorded {lab} ({len(ms)}): " + (", ".join(wl(x, model_title(models[x])) for x in ms) or "none") + "\n"
    if CATALOG:
        _cc = defaultdict(list)
        for _r in CATALOG.values():
            _cc[_r["category"]].append(_r)
        g += "\n## Catalog baits (owned, not photographed; counted separately)\n\n> [!info] Not part of the counts above\n> These are reference records for manufacturer lines in the box that have not been photographed. They are not in the totals, redundancy or gap lists, and they are never a shopping suggestion. See [[moc-catalog-baits|Catalog baits]].\n\n"
        for _c, _rs in sorted(_cc.items()):
            g += f"- {_c}: {len(_rs)} entries from " + ", ".join(sorted({x['brand'] for x in _rs})) + "\n"
    write(VAULT / "guides" / "guide-box-analytics.md", g + "\n" + see_also("guide-box-analytics"))

    # 5 glossary (hand-written, generic definitions; no lure-specific claims)
    TERMS = [
        ("Bill", "The lip on the front of a crankbait or jerkbait. Its size and angle set how deep and how wide the bait runs."),
        ("Squarebill", "A shallow crankbait with a short, wide, square-edged bill that deflects off wood and rock."),
        ("Deep diver", "A crankbait with a long bill built to reach deeper water than a squarebill."),
        ("Lipless crankbait", "A sinking, flat-sided bait with no bill; it is cast and ripped or slow-rolled and vibrates through the water."),
        ("Jerkbait", "A slim minnow-shaped bait worked with sharp pulls and pauses; it may float, suspend or sink."),
        ("Suspending", "A bait that hovers at its running depth when you stop reeling instead of floating up or sinking."),
        ("Topwater", "Any bait fished on the surface, such as poppers, chuggers and walking baits."),
        ("Walking bait", "A surface bait worked with a rhythmic twitch so it swings left and right, often called walking the dog."),
        ("Chugger", "A surface bait with a cupped face that pushes water and makes a popping or chugging sound."),
        ("Deflection", "The moment a crankbait hits cover and bounces off; many strikes come right after it."),
        ("Cadence", "The rhythm of reel turns, twitches and pauses in a retrieve."),
        ("Treble hook", "A hook with three points, standard on hard baits."),
        ("Split ring", "The small steel ring joining a hook or line tie to the body of the bait."),
        ("Line tie", "The eyelet where the line attaches; bending it slightly corrects a bait that runs to one side."),
        ("Loop knot", "A non-slip knot that leaves a loop at the lure, letting the bait move more freely than a tight knot."),
        ("Fluorocarbon", "A sinking, low-stretch line often used for crankbaits."),
        ("Forage", "The prey fish and crawfish that bass feed on, such as shad and bluegill."),
        ("Match the hatch", "Choosing a color and size that resembles the forage present in the water."),
        ("Pre-spawn", "The period before spawning when bass move toward shallower spawning areas."),
        ("Post-spawn", "The period after spawning when bass recover and often hold near cover and deeper edges."),
        ("Water clarity", "How far you can see into the water; commonly grouped as clear, stained and muddy."),
        ("Weight transfer", "A moving internal weight that shifts to the rear on the cast for distance and forward on the retrieve."),
        ("Rattle", "Loose beads or a ball inside the body that make noise during the retrieve."),
    ]
    g = guide_fm("Glossary of fishing terms", ["fishing/reference"]) + "# Glossary of fishing terms\n\n"
    g += ("> [!abstract] Scope\n> Generic definitions for terms used in the model and item notes. They describe the technique or gear in general, "
          "not any one lure.\n\n")
    g += "".join(f"[**{t}**:: {d}]\n\n" for t, d in sorted(TERMS))
    g += "## Where these show up\n\n" + "\n".join(f"- {wl(moc_cat(c), CAT_LABEL[c])}" for c in cats_) + "\n\n"
    write(VAULT / "guides" / "glossary-fishing-terms.md", g + see_also("glossary-fishing-terms"))

    # root MOC
    nq = sum(eff_qty[i["item_slug"]] for i in items)
    hi = sum(1 for i in items if i["id_confidence"] == "high")

    # ------------------------------------------------------------------ region layer (North Florida): locations + season playbooks
    RC = WORK / "region_cache"
    def _jl(name):
        f = RC / name
        return json.loads(f.read_text(encoding="utf8")) if f.exists() else None
    SJ, SEAS = _jl("st-johns-system.json"), _jl("nefl-seasonal-cycle.json")
    REGION_MOC = "moc-region-north-florida"
    PHASES = [("winter", "Winter"), ("pre-spawn", "Pre-spawn"), ("spawn", "Spawn"), ("post-spawn", "Post-spawn"), ("summer", "Summer"), ("fall", "Fall")]
    kebab = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    def src_claim(c):
        qt = c.get("quote", "").replace("\n", " ").strip()
        _st = {"agency": "agency", "extension": "extension", "pro-article": "pro/angler article", "guide": "guide site"}.get(c.get("source_type"), "")
        out = f"- {clean(c['text'])} ([source]({c['url']}){', ' + _st if _st else ''})\n"
        if qt:
            out += f"  > [!quote]- Source wording\n  > {qt}\n"
        return out
    def _rn_claim(c):
        o = f"- {clean(c['text'])} ([source]({c['url']}))\n"
        if c.get("quote"):
            o += f"  > [!quote]- Source wording\n  > {c['quote'].replace(chr(10), ' ').strip()}\n"
        return o
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    import region_notes as _rn
    _caches = [json.loads(f.read_text(encoding="utf8")) for f in sorted(RC.glob("*.json")) if f.name != "nefl-seasonal-cycle.json"] if RC.exists() else []
    _ai = {}
    if (WORK / "region_depth").exists():
        for _f in (WORK / "region_depth").glob("loc-*.json"):
            _ai[_f.stem] = json.loads(_f.read_text(encoding="utf8"))
    _ctx = dict(ai_depth=_ai, wl=wl, fm_block=fm_block, clean=clean, TODAY=TODAY, models=models, by_model=by_model, eff_qty=eff_qty, DER_M=DER_M,
                model_title=model_title, mlink=lambda s_: mlink(s_), ROOT_MOC=ROOT_MOC, REGION_MOC=REGION_MOC)
    _waters, _locnotes, _hydro = _rn.build(_ctx, _caches)
    loc_slugs = [(k_, {"name": v_["name"]}) for k_, v_ in sorted(_waters.items())]
    _locnotes_names = dict(loc_slugs and {k_: v_["name"] for k_, v_ in _waters.items()})
    HYDRO_G = "guide-north-florida-hydrology"
    LOC_COUNTY = {k_: ((v_.get("counties") or ["Other"])[0]) for k_, v_ in _waters.items()}
    LOC_COUNTY["moc-gold-head-branch-state-park"] = "Clay"

    def loc_path(k_):
        return VAULT / "locations" / (re.sub(r"[^a-z0-9]+", "-", LOC_COUNTY.get(k_, "other").lower()).strip("-") + "-county") / f"{k_}.md"

    def grp_waters(pairs):
        """Waters grouped under county headings so notes and MOCs stay browsable."""
        by = {}
        for a_, b_ in pairs:
            by.setdefault(LOC_COUNTY.get(a_, "Other"), []).append((a_, b_))
        out = ""
        for c_ in sorted(by):
            out += f"**{c_} County** ({len(by[c_])})\n" + "\n".join(f"- {wl(a_, b_['name'])}" for a_, b_ in by[c_]) + "\n\n"
        return out.rstrip("\n")
    if (RC / "deep-gold-head-branch.json").exists():
        loc_slugs.append(("moc-gold-head-branch-state-park", {"name": "Mike Roess Gold Head Branch State Park (park hub)"}))
    UNFOUND = sorted({u_ for c_ in _caches for u_ in c_.get("unfound", [])
                      if not any(re.sub(r"[^a-z]", "", u_.lower())[:8] in re.sub(r"[^a-z]", "", n_.lower()) for n_ in [v_["name"] for v_ in _waters.values()])})
    LOC_MOC_LINK = ""
    if True:
        (VAULT / "locations").mkdir(exist_ok=True); (VAULT / "seasons").mkdir(exist_ok=True)
        _keep = {loc_path(k_) for k_ in _locnotes} | {loc_path("moc-gold-head-branch-state-park")}
        for _old in list((VAULT / "locations").rglob("*.md")):
            if _old not in _keep:
                _old.unlink()
        _GH = ["loc-little-lake-johnson", "loc-big-lake-johnson", "loc-sheeler-lake", "loc-pebble-lake", "loc-devil-s-washbasin", "loc-gold-head-branch"]
        for k_, t_ in _locnotes.items():
            if k_ in _GH:
                t_ = t_.rstrip("\n") + "\n- " + wl("moc-gold-head-branch-state-park", "Mike Roess Gold Head Branch State Park (park hub)") + "\n"
            write(loc_path(k_), t_)
        _ghc = RC / "deep-gold-head-branch.json"
        if _ghc.exists():
            _gj = json.loads(_ghc.read_text(encoding="utf8"))
            _hub = fm_block({"type": "moc", "tags": ["fishing", "moc", "fishing/region/north-florida"], "aliases": ["Gold Head Branch State Park", "Mike Roess Gold Head Branch"],
                             "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{REGION_MOC}]]"})
            _hub += "# Mike Roess Gold Head Branch State Park (Clay County)\n\n"
            _hub += ("> [!abstract] What this park is, for fishing\n> A set of small upland sandhill lakes plus a spring-fed ravine stream. The sources read describe Little Lake Johnson as the park's fishing lake. "
                     "Clarity, depth and water level behave very differently from the big St. Johns lakes: see the cited facts on each water note. Everything here is cited on the water notes; "
                     "official park wording, fees and rules were not readable (floridastateparks.org refused automated fetches), so check the park page and the "
                     "[FWC regulations](https://myfwc.com/fishing/freshwater/regulations/).\n\n")
            _hub += "## Waters in and around the park\n\n"
            for _w in _gj["waters"]:
                _sl = "loc-" + re.sub(r"[^a-z0-9]+", "-", _w["name"].lower().split(" (")[0].split(" / ")[0]).strip("-")
                _sl = {"loc-gold-head-branch-stream": "loc-gold-head-branch", "loc-devils-washbasin": "loc-devil-s-washbasin"}.get(_sl, _sl)
                if _sl in _locnotes:
                    _hub += f"- {wl(_sl, _locnotes_names.get(_sl, _w['name']))}: {len(_w['claims'])} cited facts" + ("; not a sourced fishing water" if _sl in _rn.NON_FISHING else "") + "\n"
            _hub += "\n## Not found or unverified\n\n" + "".join(f"- {u_}\n" for u_ in _gj.get("unfound", [])) + "\n"
            _hub += f"> [!warning] Source caveats\n> {clean(_gj.get('notes', ''))}\n\n"
            _hub += f"## See also\n\n- {wl(REGION_MOC, 'North Florida region')}\n- {wl(HYDRO_G, 'North Florida hydrology and gauges')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
            write(loc_path("moc-gold-head-branch-state-park"), _hub)
        _wt = guide_fm("Waters by type, clarity and gauges", ["fishing/planning", "fishing/region/north-florida"]) + "# Waters by type, clarity and gauges\n\n"
        _wt += ("> [!abstract] What this shows\n> One row per water note: the water type as the sources describe it, the cited clarity or color, and how many gauge, lake-level or drainage facts are cited "
                "(see " + wl("guide-north-florida-hydrology", "North Florida hydrology and gauges") + "). A dash means no source read states it; it is never guessed. "
                "Use " + wl("guide-north-florida-water-types", "North Florida water types") + " for what each clarity means for bait choice.\n\n")
        _cel = lambda x_: clean(x_).replace("|", "/")
        for _c in sorted({LOC_COUNTY.get(k_, "Other") for k_ in _waters}):
            _wt += f"## {_c} County\n\n| Water | Water type (as sourced) | Cited clarity or color | Gauge and level facts |\n|---|---|---|---|\n"
            for k_, w_ in sorted(_waters.items()):
                if LOC_COUNTY.get(k_) != _c:
                    continue
                _clr = [c_ for c_ in w_["claims"] if c_.get("field") in ("clarity_color", "clarity")]
                _gg = [c_ for c_ in w_["claims"] if c_.get("field") in ("gauge", "gauges") or re.search(r"\\busgs\\b|minimum level|lake level", c_["text"], re.I)]
                _wt += (f"| {wl(k_, w_['name'])} | {_cel(w_.get('system') or '-')} | "
                        + (_cel(_clr[0]["text"]) + (f" (+{len(_clr) - 1} more)" if len(_clr) > 1 else "") if _clr else "-")
                        + f" | {len(_gg) if _gg else '-'} |\n")
            _wt += "\n"
        write(VAULT / "guides" / "guide-waters-by-type.md", _wt + see_also("guide-waters-by-type"))
        _hg = guide_fm("North Florida hydrology and gauges", ["fishing/planning", "fishing/region/north-florida"]) + "# North Florida hydrology and gauges\n\n"
        _hg += "> [!abstract] What this is\n> Gauge, tide and water-chemistry facts for the St. Johns system, each with its source. Use the stations to check water level, tide stage and temperature before a trip.\n\n"
        _hg += ("".join(_rn_claim(c_) for c_ in _hydro) if _hydro else "_No gauge or tide station has been cited yet._\n") + "\n"
        _hg += "## Waters\n\n" + grp_waters(loc_slugs) + f"\n\n- {wl(REGION_MOC, 'North Florida region')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
        write(VAULT / "guides" / "guide-north-florida-hydrology.md", _hg)
        # ---- seasonal playbooks
        sc_by = defaultdict(list)
        for c in (SEAS or {}).get("claims", []):
            sc_by[c.get("phase")].append(c)
        for ph, lab in PHASES:
            t = fm_block({"type": "moc", "tags": ["moc", "fishing", "fishing/season", "fishing/region/north-florida"], "aliases": [f"{lab} playbook (North Florida)"],
                          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{REGION_MOC}]]",
                          "link-related": ["[[guide-north-florida-water-types]]", "[[guide-pick-a-bait]]"]})
            t += f"# {lab} playbook: North Florida\n\n> [!abstract] How to read this\n> Sourced regional notes first, then what my own box offers for this phase. Phases follow water temperature and fish behavior, not calendar months.\n\n"
            cl = sc_by.get(ph, []) + (sc_by.get("cold-front", []) if ph == "winter" else [])
            t += "## Sourced regional notes\n\n"
            t += ("".join(src_claim(c) for c in cl) if cl else "_No cited regional note for this phase yet._\n") + "\n"
            ms_ = sorted([k for k, m in models.items() if ph in (m.get("tactics") or {}).get("season", []) and by_model.get(k)],
                         key=lambda z: (models[z]["category"], model_title(models[z]).lower()))
            t += "## From my box (models whose recorded tactics list this phase)\n\n"
            for c_ in sorted({models[k]["category"] for k in ms_}):
                t += f"**{CAT_LABEL[c_]}**\n\n" + "\n".join(
                    f"- {mlink(k)} - depth mode {DER_M.get(k, {}).get('depth_mode', 'unknown')}; fit tannic/stained/clear: "
                    + "/".join(DER_M[k]['regional_fit_nefl']['labels'][w] for w in ('tannic', 'stained', 'clear')) if k in DER_M else f"- {mlink(k)}"
                    for k in ms_ if models[k]["category"] == c_) + "\n\n"
            if not ms_:
                t += "No model records this phase in its tactics.\n\n"
            t += "## Where\n\n" + (grp_waters(loc_slugs) or "- no locations yet") + "\n\n"
            t += f"## See also\n\n- {wl(REGION_MOC, 'North Florida region')}\n" + "\n".join(f"- {wl(f'moc-season-{a}', b)}" for a, b in PHASES if a != ph) + f"\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
            write(VAULT / "seasons" / f"moc-season-{ph}.md", t)
        # ---- region MOC
        t = fm_block({"type": "moc", "tags": ["moc", "fishing", "fishing/region/north-florida"], "aliases": ["North Florida region", "NE Florida fishing"],
                      "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]"})
        t += "# North Florida region\n\n> [!abstract] Scope\n> Public waters and seasonal playbooks for North and Northeast Florida. Central Florida, Georgia and the Carolinas are not built yet. Personal spots live in `_private/spots/` (git-ignored).\n\n"
        t += "## Seasonal playbooks\n\n" + "\n".join(f"- {wl(f'moc-season-{a}', b)}" for a, b in PHASES) + "\n\n"
        t += "## Waters\n\n" + (grp_waters(loc_slugs) or "- none yet") + "\n\n"
        if UNFOUND:
            t += "> [!attention] Researched but not found in a citable source\n" + "\n".join(f"> - {u}" for u in UNFOUND) + "\n\n"
        for _ph, _lab in (("tannic", "Tannic (tea-colored) water"), ("tide-wind", "Tide, wind and current"), ("forage", "Forage"), ("hardbait", "Hard baits mentioned for this region")):
            _cl = sc_by.get(_ph, [])
            if _cl:
                t += f"## {_lab}\n\n" + "".join(src_claim(c) for c in _cl) + "\n"
        if SEAS and SEAS.get("conflicts"):
            t += "> [!attention] Sources disagree\n" + "\n".join(f"> - {clean(x)}" for x in SEAS["conflicts"]) + "\n\n"
        t += "> [!warning] Source quality\n> Notes are labelled by source type. Guide-site and pro-article claims are single reports, not agency findings; treat them as starting points and update after you fish.\n\n"
        t += f"## Guides\n\n- {wl('guide-north-florida-water-types', 'North Florida water types')}\n- {wl('guide-pick-a-bait', 'Pick a bait')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
        write(VAULT / f"{REGION_MOC}.md", t)
        LOC_MOC_LINK = "## Regions and seasons\n\n- " + wl(REGION_MOC, "North Florida region") + "\n" + "\n".join(f"- {wl(f'moc-season-{a}', b + ' playbook')}" for a, b in PHASES) + "\n\n"
        # private scaffolds (git-ignored folder)
        pv = VAULT / "_private" / "spots"; pv.mkdir(parents=True, exist_ok=True)
        (pv / "_spot-template.md").write_text("---\ntype: fishing-spot-private\ntags: [fishing/spot/private]\nwater: \nvisited: \n---\n# Spot name\n\n- Access / parking:\n- Cover / depth:\n- What worked:\n", encoding="utf8", newline="\n")

    # ------------------------------------------------------------------ technique layer (Phase 4)
    import catalog_notes as _cn
    _bm = lambda b_: moc_brand(b_) if b_ in brands else None
    _cout = _cn.build(dict(wl=wl, fm_block=fm_block, TODAY=TODAY, ROOT_MOC=ROOT_MOC, catalog=CATALOG, trec=TREC, brand_moc=_bm, catcol=CATCOLC, att_ok=_att_ok))
    for _old in list((VAULT / "catalog").rglob("*.md")) if (VAULT / "catalog").exists() else []:
        if str(_old.relative_to(VAULT)).replace("\\", "/") not in _cout:
            _old.unlink()
    for _rel, _txt in _cout.items():
        write(VAULT / _rel, _txt)
    import technique_notes as _tn
    import protocol_notes as _pn
    _protos = {}
    for _t in _pn.load(WORK):
        for _s in _t["src"]:
            _protos.setdefault(_s, []).append((_t["slug"], _t["name"]))
    _tlocs = []
    for f_ in sorted((VAULT / "locations").rglob("loc-*.md")):
        _m = re.match(r"---\n(.*?)\n---\n", f_.read_text(encoding="utf8"), re.S)
        _y = yaml.safe_load(_m.group(1)) if _m else {}
        if _y.get("fishable") is False:
            continue
        _tlocs.append({"slug": f_.stem, "title": (_y.get("aliases") or [f_.stem])[0], "cover_tags": _y.get("cover_tags") or []})
    _tout = _tn.build(dict(wl=wl, fm_block=fm_block, TODAY=TODAY, ROOT_MOC=ROOT_MOC, models=models, mlink=mlink, model_title=model_title,
                           tax=TAX, recs=TREC, catalog=CATALOG, catcol=CATCOLC, att_ok=_att_ok, locs=_tlocs, PHASES=PHASES, FAMS=TFAMS, CAT_LABEL=CAT_LABEL, moc_cat=moc_cat, protos=_protos))
    for _old in list((VAULT / "techniques").rglob("*.md")) if (VAULT / "techniques").exists() else []:
        if str(_old.relative_to(VAULT)).replace("\\", "/") not in _tout:
            _old.unlink()
    for _rel, _txt in _tout.items():
        write(VAULT / _rel, _txt)
    # ------------------------------------------------------------------ application protocols (Phase 8)
    _pout = _pn.build(dict(wl=wl, fm_block=fm_block, TODAY="2026-12-31", ROOT_MOC=ROOT_MOC, trec=TREC, data_dir=WORK))
    for _old in list((VAULT / "protocols").rglob("*.md")) if (VAULT / "protocols").exists() else []:
        if str(_old.relative_to(VAULT)).replace("\\", "/") not in _pout:
            _old.unlink()
    for _rel, _txt in _pout.items():
        write(VAULT / _rel, _txt)
    import phase5_features as _p5
    for _rel, _txt in _p5.build(dict(wl=wl, fm_block=fm_block, TODAY=TODAY, ROOT_MOC=ROOT_MOC)).items():
        write(VAULT / _rel, _txt)

    md = sum(1 for i in items if i["id_confidence"] == "medium")
    lo = sum(1 for i in items if i["id_confidence"] == "low")
    root = fm_block({"type": "moc", "tags": ["moc", "fishing", "fishing/inventory"], "aliases": ["Fishing Tackle Inventory", "Tackle Inventory MOC"],
                     "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY})
    root += "# Fishing Tackle Inventory & Tactical Field Guide\n\n"
    root += (f"> [!abstract] Batch 01 - hard baits\n> {len(models)} models, {len(items)} colorways, {nq} physical lures "
             f"(identification: {hi} high, {md} medium, {lo} low). Each lure has an item note with a photo; each model has a tactics note.\n\n")
    root += "[**Batch-01-Scope**:: hard baits only (crankbaits, lipless crankbaits, jerkbaits, topwater); soft baits are deferred to Batch 02]\n\n"
    root += "## Categories\n\n" + "\n".join(f"- {wl(moc_cat(c), CAT_LABEL[c])}" for c in cats) + "\n\n"
    root += "## Brands\n\n" + "\n".join(f"- {wl(moc_brand(b), b)}" for b in brands) + "\n\n"
    root += "## Color families\n\n" + "\n".join(f"- {wl(moc_color(f), FAM_LABEL[f])}" for f in fams) + "\n\n"
    root += "## Field guides\n\n" + "\n".join(f"- {wl(g_, t_)}" for g_, t_ in GUIDES) + "\n\n"
    root += "## Techniques\n\n- [[moc-fishing-permanent-notes|Fishing permanent notes]] (concept notes)\n- [[moc-fishing-techniques|Fishing Techniques]] (" + str(len(TAX["techniques"])) + " technique deep dives in " + str(len(TFAMS)) + " families)\n- [[dashboard-which-technique|Which technique now]], [[dashboard-technique-baits|Technique to baits]], [[dashboard-inventory-pending|Inventory pending]], [[guide-technique-by-conditions|Technique by conditions]], [[guide-technique-glossary|Technique glossary]]\n- [[moc-catalog-baits|Catalog baits]] (owned, not yet inventoried manufacturer lines)\n\n"
    root += LOC_MOC_LINK
    root += "## Dashboards\n\n- [[dashboard-inventory|Inventory]]\n- [[dashboard-needs-review|Needs review]]\n- [[dashboard-inventory-value|Inventory value]] (reads the private purchase sidecar)\n- [[dashboard-tie-on|What should I tie on]] (interactive filters)\n- [[dashboard-gallery|Lure gallery]] (photo thumbnails)\n- [[dashboard-trip-planner|Trip planner]], [[dashboard-color-picker|Color picker]], [[dashboard-water-explorer|Water explorer]], [[dashboard-box-maintenance|Box maintenance]]\n- [[dashboard-bite-now|What's biting now]], [[dashboard-shopping-gaps|Shopping gaps]], [[dashboard-hook-checks|Hook and ring checks]]\n- [[dashboard-trips|Trip logs]] (private logs; template: [[template-trip-log]])\n- [[dashboard-charts|Charts]], [[dashboard-tasks|Tackle tasks]], [[guide-using-ai-and-quickadd|How to use the AI and QuickAdd features]], [[guide-plugin-workflows|Plugin workflows]] (setup)\n\n"
    root += "> [!important] Portability\n> This folder is self-contained. See [[PORTABLE]] for copying it to another device.\n"
    write(VAULT / f"{ROOT_MOC}.md", root)

    # ------------------------------------------------------------------ dashboards
    def dash_fm(title):
        return fm_block({"type": "dashboard", "tags": ["fishing", "dashboard"], "aliases": [title], "status": "seedling",
                         "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]"})
    write(VAULT / "dashboards" / "dashboard-inventory.md", dash_fm("Fishing Inventory Dashboard") + f"""# Inventory

Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}. See also [[dashboard-needs-review|Needs review]], [[dashboard-inventory-value|Inventory value]] [[dashboard-tie-on|What should I tie on]] and [[dashboard-trips|Trip logs]] [[dashboard-gallery|Lure gallery]], [[dashboard-trip-planner|Trip planner]], [[dashboard-color-picker|Color picker]], [[dashboard-water-explorer|Water explorer]] [[dashboard-box-maintenance|Box maintenance]], [[dashboard-bite-now|What's biting now]], [[dashboard-shopping-gaps|Shopping gaps]] and [[dashboard-hook-checks|Hook and ring checks]].

## Totals by category

```dataview
TABLE WITHOUT ID category AS Category, length(rows) AS Colorways, sum(rows.quantity) AS Lures
FROM #fishing/lure
GROUP BY category
```

## Totals by brand

```dataview
TABLE WITHOUT ID brand AS Brand, length(rows) AS Colorways, sum(rows.quantity) AS Lures
FROM #fishing/lure
GROUP BY brand
SORT sum(rows.quantity) DESC
```

## By identification confidence

```dataview
TABLE WITHOUT ID id_confidence AS Confidence, length(rows) AS Colorways
FROM #fishing/lure
GROUP BY id_confidence
```

## Needs hooks, tuning or restock

```dataview
TABLE brand, model, color, inventory_status
FROM #fishing/lure
WHERE inventory_status != "in-box"
SORT brand ASC
```
""")
    write(VAULT / "dashboards" / "dashboard-needs-review.md", dash_fm("Fishing Needs Review") + f"""# Needs human review

Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}. See also [[dashboard-inventory|Inventory]] and [[dashboard-inventory-value|Inventory value]]. Low-confidence items first.

```dataview
TABLE brand, model, color, id_confidence, review_reasons
FROM #fishing/lure
WHERE needs_human_review = true
SORT conf_rank ASC, brand ASC
```
""")
    write(VAULT / "dashboards" / "dashboard-inventory-value.md", dash_fm("Fishing Inventory Value") + f"""# Inventory value

Back to {wl(ROOT_MOC, 'Fishing Tackle Inventory')}. See also [[dashboard-inventory|Inventory]] and [[dashboard-needs-review|Needs review]].

> [!warning] Private data
> Prices live in `_private/purchases.json` (gitignored; the repo is public). Fill in `price_usd` per item slug, then this dashboard totals them.

```dataviewjs
const dir = dv.current().file.folder.replace(/\\/?dashboards$/, "");
const base = dir ? dir + "/" : "";
let sidecar = {{}};
try {{ sidecar = JSON.parse(await app.vault.adapter.read(base + "_private/purchases.json")); }}
catch (e) {{ dv.paragraph("Could not read " + base + "_private/purchases.json"); }}
const pages = dv.pages("#fishing/lure");
let total = 0, priced = 0;
const rows = [];
for (const p of pages) {{
  const rec = sidecar[p.item_slug];
  const unit = rec && typeof rec.price_usd === "number" ? rec.price_usd : null;
  if (unit !== null) {{ total += unit * p.quantity; priced += 1; rows.push([p.file.link, p.quantity, unit, unit * p.quantity]); }}
}}
dv.paragraph("Priced items: " + priced + " of " + pages.length + ". Total value: $" + total.toFixed(2));
dv.table(["Lure", "Qty", "Unit $", "Line $"], rows.sort((a, b) => b[3] - a[3]));
```
""")

    # ------------------------------------------------------------------ tie-on dashboard (Meta-Bind)
    _cats = sorted({m["category"] for m in models.values() if m.get("category")})
    _cat_opts = ", ".join(f"option({c}, {c.replace('-', ' ').title()})" for c in _cats)
    _tie_fm = {"type": "dashboard", "tags": ["fishing", "dashboard"], "aliases": ["What should I tie on"], "status": "seedling",
               "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]",
               "filter_clarity": "stained", "filter_depth": "any", "filter_sound": "any", "filter_category": []}
    _old = VAULT / "dashboards" / "dashboard-tie-on.md"
    if _old.exists():  # keep the user's saved filter choices across regeneration
        _ot = _old.read_text(encoding="utf8")
        for _k in ("filter_clarity", "filter_depth", "filter_sound"):
            _mm = re.search(r"^" + _k + r": '?([^'\n]+)'?$", _ot, re.M)
            if _mm: _tie_fm[_k] = _mm.group(1)
        _ml = re.search(r"^filter_category:\n((?:- .*\n)+)", _ot, re.M)
        if _ml: _tie_fm["filter_category"] = [x[2:].strip().strip("'") for x in _ml.group(1).splitlines()]
    _TIE = """# What should I tie on

Back to @@ROOT@@. Region context: [[moc-region-north-florida|North Florida]], [[guide-north-florida-water-types|water types]].

> [!info] How this works
> Pick water clarity, target depth, sound and bait types below. The table updates by itself (about 2 seconds). Your choices are saved in this note's properties (`filter_*`). Ranking uses the regional-fit labels computed from each model's recorded specs (see the model notes); models whose depth or sound is still `unknown` are listed apart, never guessed.

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Water clarity)):filter_clarity]
```

```meta-bind
INPUT[select(option(any, Any depth), option(0-3, Shallow 0 to 3 ft), option(3-8, Mid 3 to 8 ft), option(8-99, Deep 8 ft and more), title(Target depth)):filter_depth]
```

```meta-bind
INPUT[select(option(any, Any sound), option(quiet, Quiet or silent), option(loud, Rattle or prop noise), title(Sound)):filter_sound]
```

```meta-bind
INPUT[multiSelect(@@CATS@@, title(Bait types - empty means all)):filter_category]
```

```dataviewjs
const cur = dv.current();
const clarity = cur.filter_clarity || "stained";
const depth = cur.filter_depth || "any";
const sound = cur.filter_sound || "any";
let cats = cur.filter_category;
cats = Array.isArray(cats) ? cats : (cats ? [cats] : []);
const rank = { "good": 3, "situational": 2, "poor": 1 };
const models = dv.pages("#fishing/lure-model");
const num = (v) => (typeof v === "number" ? v : null);
const quiet = (m) => ["silent", "none", "quiet"].includes(String(m.sound_profile || "").toLowerCase());
const loud = (m) => ["rattle", "prop-noise", "loud", "click", "knock"].some(k => String(m.sound_profile || "").toLowerCase().includes(k));
const known = [], unknown = [];
for (const m of models) {
  if (cats.length && !cats.includes(m.category)) continue;
  const fit = m["regional_fit_" + clarity] || "situational";
  const dmax = num(m.depth_max_ft), dmin = num(m.depth_min_ft);
  let depthOk = true, depthKnown = true;
  if (depth !== "any") {
    const parts = depth.split("-"), lo = Number(parts[0]), hi = Number(parts[1]);
    if (dmax === null) { depthKnown = false; }
    else { const mn = dmin === null ? 0 : dmin; depthOk = dmax >= lo && mn <= hi; }
  }
  let soundOk = true, soundKnown = true;
  if (sound !== "any") {
    if (!m.sound_profile || m.sound_profile === "unknown") soundKnown = false;
    else soundOk = sound === "quiet" ? quiet(m) : loud(m);
  }
  if (!depthOk || !soundOk) continue;
  const row = [m.file.link, m.category, (dmin === null ? "?" : dmin) + " to " + (dmax === null ? "?" : dmax) + " ft",
               m.buoyancy || "unknown", m.sound_profile || "unknown", fit, m.total_quantity, rank[fit] || 0];
  (depthKnown && soundKnown ? known : unknown).push(row);
}
known.sort((a, b) => b[7] - a[7] || b[6] - a[6]);
unknown.sort((a, b) => b[7] - a[7]);
const head = ["Model", "Type", "Depth", "Buoyancy", "Sound", "Fit (" + clarity + ")", "Lures"];
dv.header(3, "Matches (" + known.length + ")");
dv.table(head, known.map(r => r.slice(0, 7)));
dv.header(3, "Could match - depth or sound not yet known (" + unknown.length + ")");
dv.paragraph("These pass the other filters but a spec you filtered on is still unknown. Check the lure and update the model note.");
dv.table(head, unknown.map(r => r.slice(0, 7)));
```

> [!warning] Not a guarantee
> Fit labels are rules over recorded specs plus general practice (see [[guide-north-florida-water-types]]); they are a starting point for a tie-on decision, not a prediction.
"""
    write(VAULT / "dashboards" / "dashboard-tie-on.md", fm_block(_tie_fm) + _TIE.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")).replace("@@CATS@@", _cat_opts))

    # ------------------------------------------------------------------ trip log (template public, logs private)
    _locs = sorted(f.stem for f in (VAULT / "locations").rglob("loc-*.md"))
    _trip_fm = {"type": "fishing-trip", "tags": ["fishing/trip/private"], "date": "", "water": "", "time_of_day": "",
                "clarity": "", "water_temp_f": None, "wind": "", "front_or_weather": "", "fish_caught": 0, "biggest_lb": None,
                "lures_used": [], "best_lure": "", "techniques_used": [], "best_technique": "", "what_worked": "", "what_did_not": "", "verify_next": ""}
    _TRIP_BODY = """# Trip: water, date

> Duplicate `_private/trips/_trip-template.md` (same fields as the block above) and rename the copy `YYYY-MM-DD-water.md`. Logs there are gitignored (the repo is public), so spots, times and catches stay on your machine. The [[dashboard-trips|trip dashboard]] reads that folder.

- `water`: a location slug, e.g. @@LOCS@@. Other water: any text.
- `clarity`: tannic, stained or clear. `time_of_day`: dawn, morning, midday, afternoon, dusk or night.
- `lures_used`: model slugs from the box, as a YAML list (e.g. `strike-king-kvd-1-5-squarebill`). Use the exact `model_slug` of the model note.
- `techniques_used`: technique slugs (the note name without the `tech-` prefix, e.g. `texas-rig`, `football-jig`) as a YAML list; `best_technique`: one slug. The trip dashboard rolls fish up per technique.
- `best_lure`: one model slug. Put what you learned about depth, sound or buoyancy in `what_worked` so the model note can be updated.

## Conditions

## What I threw and how it went

## What to update in the box notes
"""
    write(VAULT / "guides" / "template-trip-log.md", fm_block({"type": "template", "tags": ["fishing", "template"], "aliases": ["Trip log template"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]",
          "link-related": ["[[dashboard-trips]]", "[[moc-region-north-florida]]"]}) +
          "```yaml\n" + jdump_yaml(_trip_fm) + "```\n\n" + _TRIP_BODY.replace("@@LOCS@@", ", ".join(f"`{x}`" for x in _locs[:3])))
    _tp = VAULT / "_private" / "trips"
    _tp.mkdir(parents=True, exist_ok=True)
    (_tp / "_trip-template.md").write_text("---\n" + jdump_yaml({**_trip_fm, "type": "fishing-trip-template"}) + "---\n" + _TRIP_BODY.replace("@@LOCS@@", "loc-lake-george"), encoding="utf8", newline="\n")
    _TRIPS = """# Trip logs

Back to @@ROOT@@. Template: [[template-trip-log]]. Regional context: [[moc-region-north-florida]]. Techniques: [[moc-fishing-techniques|Fishing Techniques]].

> [!warning] Private data
> Logs live in `_private/trips/` (gitignored). This dashboard only shows them on your machine; it is empty until you add a log.

```dataviewjs
const root = dv.current().file.folder.replace(/\\/?dashboards$/, "");
const dir = (root ? root + "/" : "") + "_private/trips";
const trips = dv.pages('"' + dir + '"').where(p => p.type === "fishing-trip");
if (trips.length === 0) { dv.paragraph("No trip logs yet. Copy the template to " + dir + "/."); }
else {
  const asList = (v) => Array.isArray(v) ? v : (v ? [v] : []);
  const tot = trips.length, fish = trips.map(t => Number(t.fish_caught) || 0).reduce((a, b) => a + b, 0);
  dv.paragraph("Trips: " + tot + ". Fish logged: " + fish + ".");
  dv.header(3, "By water");
  const byW = {};
  for (const t of trips) { const w = String(t.water || "unknown"); (byW[w] = byW[w] || { n: 0, f: 0, big: 0 }); byW[w].n++; byW[w].f += Number(t.fish_caught) || 0; byW[w].big = Math.max(byW[w].big, Number(t.biggest_lb) || 0); }
  dv.table(["Water", "Trips", "Fish", "Biggest lb"], Object.entries(byW).sort((a, b) => b[1].f - a[1].f).map(([w, v]) => [w, v.n, v.f, v.big || "-"]));
  dv.header(3, "By clarity");
  const byC = {};
  for (const t of trips) { const c = String(t.clarity || "unknown"); (byC[c] = byC[c] || { n: 0, f: 0 }); byC[c].n++; byC[c].f += Number(t.fish_caught) || 0; }
  dv.table(["Clarity", "Trips", "Fish", "Fish per trip", ""], Object.entries(byC).map(([c, v]) => [c, v.n, v.f, (v.f / v.n).toFixed(1), "\u2588".repeat(Math.round(v.f / v.n))]));
  dv.header(3, "Fish by month");
  const byM = {};
  for (const t of trips) { const m = String(t.date || "").slice(0, 7) || "unknown"; (byM[m] = byM[m] || { n: 0, f: 0 }); byM[m].n++; byM[m].f += Number(t.fish_caught) || 0; }
  const maxF = Math.max(1, ...Object.values(byM).map(v => v.f));
  dv.table(["Month", "Trips", "Fish", ""], Object.entries(byM).sort((a, b) => a[0].localeCompare(b[0])).map(([m, v]) => [m, v.n, v.f, "\u2588".repeat(Math.round(v.f / maxF * 20))]));
  dv.header(3, "Lures: trips used and trips as best lure");
  const byL = {};
  for (const t of trips) {
    for (const l of asList(t.lures_used)) { const k = String(l); (byL[k] = byL[k] || { used: 0, best: 0 }); byL[k].used++; }
    if (t.best_lure) { const k = String(t.best_lure); (byL[k] = byL[k] || { used: 0, best: 0 }); byL[k].best++; }
  }
  const mp = dv.pages("#fishing/lure-model");
  const link = (slug) => { const m = mp.find(x => x.model_slug === slug); return m ? m.file.link : slug; };
  dv.table(["Model", "Used", "Best"], Object.entries(byL).sort((a, b) => b[1].best - a[1].best || b[1].used - a[1].used).map(([k, v]) => [link(k), v.used, v.best]));
  dv.header(3, "Techniques: trips used and trips as best technique");
  const byT = {};
  for (const t of trips) {
    for (const x of asList(t.techniques_used)) { const k = String(x); (byT[k] = byT[k] || { used: 0, best: 0, fish: 0 }); byT[k].used++; byT[k].fish += Number(t.fish_caught) || 0; }
    if (t.best_technique) { const k = String(t.best_technique); (byT[k] = byT[k] || { used: 0, best: 0, fish: 0 }); byT[k].best++; }
  }
  const tp = dv.pages("#fishing/technique").where(x => x.type === "fishing-technique");
  const tlink = (slug) => { const m = tp.find(x => x.technique_slug === slug); return m ? m.file.link : slug; };
  dv.table(["Technique", "Used", "Best", "Fish on trips used"], Object.entries(byT).sort((a, b) => b[1].best - a[1].best || b[1].used - a[1].used).map(([k, v]) => [tlink(k), v.used, v.best, v.fish]));
  dv.header(3, "Recent trips");
  dv.table(["Date", "Water", "Fish", "Best lure", "Verify next"], trips.sort(t => t.date, "desc").slice(0, 15).map(t => [t.date, t.water, t.fish_caught, t.best_lure, t.verify_next]));
}
```
"""
    write(VAULT / "dashboards" / "dashboard-trips.md", fm_block({"type": "dashboard", "tags": ["fishing", "dashboard"], "aliases": ["Fishing Trip Logs"],
          "status": "seedling", "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]"}) +
          _TRIPS.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")))

    # ------------------------------------------------------------------ thumbnail gallery (Meta-Bind filters + DataviewJS)
    _gcats = sorted({it["category"] for it in (models[x] for x in models)})
    _gfams = sorted({it.get("color_family") for it in items if it.get("color_family")})
    _gc = ", ".join(f"option({c}, {c.replace('-', ' ').title()})" for c in _gcats)
    _gf = ", ".join(f"option({c}, {c.replace('-', ' ').title()})" for c in _gfams)
    _gfm = {"type": "dashboard", "tags": ["fishing", "dashboard"], "aliases": ["Lure gallery"], "status": "seedling",
            "certainty": "provisional", "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]",
            "filter_gallery_category": "any", "filter_gallery_family": "any"}
    _gold = VAULT / "dashboards" / "dashboard-gallery.md"
    if _gold.exists():
        _gt = _gold.read_text(encoding="utf8")
        for _k in ("filter_gallery_category", "filter_gallery_family"):
            _mm = re.search(r"^" + _k + r": '?([^'\n]+)'?$", _gt, re.M)
            if _mm: _gfm[_k] = _mm.group(1)
    _GAL = """# Lure gallery

Back to @@ROOT@@. See also [[dashboard-tie-on|What should I tie on]] and [[dashboard-inventory|Inventory]].

> [!info] How this works
> Pick a bait type and color family; thumbnails show my own photo of each colorway. Click a thumbnail to open the lure note. Photos are local files (not in the public repo), so thumbnails only show on a device that has the attachments folder.

```meta-bind
INPUT[select(option(any, All bait types), @@CATS@@, title(Bait type)):filter_gallery_category]
```

```meta-bind
INPUT[select(option(any, All color families), @@FAMS@@, title(Color family)):filter_gallery_family]
```

```dataviewjs
const cur = dv.current();
const cat = cur.filter_gallery_category || "any";
const fam = cur.filter_gallery_family || "any";
const pages = dv.pages("#fishing/lure")
  .where(p => (cat === "any" || p.category === cat) && (fam === "any" || p.color_family === fam))
  .sort(p => p.file.name);
dv.paragraph(pages.length + " colorways shown.");
const grid = dv.el("div", "", { attr: { style: "display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;" } });
let missing = 0;
for (const p of pages) {
  const tf = p.image ? app.metadataCache.getFirstLinkpathDest(String(p.image), p.file.path) : null;
  if (!tf) { missing++; continue; }
  const a = document.createElement("a");
  a.className = "internal-link";
  a.setAttribute("data-href", p.file.path);
  a.setAttribute("href", p.file.path);
  a.style.cssText = "display:block;text-align:center;font-size:0.75em;text-decoration:none;";
  const img = document.createElement("img");
  img.src = app.vault.getResourcePath(tf);
  img.loading = "lazy";
  img.style.cssText = "width:100%;aspect-ratio:1/1;object-fit:contain;border-radius:4px;";
  a.appendChild(img);
  const cap = document.createElement("div");
  cap.textContent = (p.model || "") + (p.size_label ? " " + p.size_label : "") + " - " + (p.display_title || p.color || "");
  a.appendChild(cap);
  grid.appendChild(a);
}
if (missing) dv.paragraph(missing + " colorways have no photo file on this device.");
```
"""
    write(VAULT / "dashboards" / "dashboard-gallery.md", fm_block(_gfm) + _GAL.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")).replace("@@CATS@@", _gc).replace("@@FAMS@@", _gf))

    # ------------------------------------------------------------------ extra dashboards (Meta-Bind + DataviewJS)
    def keep_filters(path, fm, keys):
        """Preserve the user's saved filter values across regeneration."""
        if not path.exists():
            return fm
        ot = path.read_text(encoding="utf8")
        for k in keys:
            mm = re.search(r"^" + k + r": '?([^'\n]+)'?$", ot, re.M)
            if mm:
                v = mm.group(1)
                fm[k] = (v == "true") if isinstance(fm[k], bool) else v
        return fm

    def opts(vals):
        return ", ".join(f"option({v}, {str(l).replace(',', ' ').replace('(', ' ').replace(')', ' ')})" for v, l in vals)

    def dfm(title, **flt):
        return {"type": "dashboard", "tags": ["fishing", "dashboard"], "aliases": [title], "status": "seedling", "certainty": "provisional",
                "created": TODAY, "modified": TODAY, "link-up": f"[[{ROOT_MOC}]]", **flt}

    _locrows = []
    for f_ in sorted((VAULT / "locations").rglob("loc-*.md")):
        _t = f_.read_text(encoding="utf8")
        _m = re.match(r"---\n(.*?)\n---\n", _t, re.S)
        _y = yaml.safe_load(_m.group(1)) if _m else {}
        if _y.get("fishable") is False:
            continue
        _locrows.append((f_.stem, (_y.get("aliases") or [f_.stem])[0], _y.get("counties") or []))
    _counties = sorted({c for _, _, cs in _locrows for c in cs})
    _SE = ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"]

    # ---- trip planner
    _pf = dfm("Trip planner", filter_plan_water=_locrows[0][0] if _locrows else "", filter_plan_season="winter", filter_plan_clarity="stained")
    _pf = keep_filters(VAULT / "dashboards" / "dashboard-trip-planner.md", _pf, ["filter_plan_water", "filter_plan_season", "filter_plan_clarity"])
    _PLAN = """# Trip planner

Back to @@ROOT@@. Related: [[dashboard-tie-on|What should I tie on]], [[guide-tray-loadouts]], [[moc-region-north-florida]].

> [!info] How this works
> Pick the water, season and the clarity you expect. The table lists models in my box whose recorded tactics list that season and clarity, ranked by how many of the water's cited cover words (see the water note) they match, then by regional fit. Season and clarity come from each model's recorded tactics; cover words come from the cited water note. It is a matching aid, not a fishing guarantee.

```meta-bind
INPUT[select(@@WATERS@@, title(Water)):filter_plan_water]
```

```meta-bind
INPUT[select(@@SEASONS@@, title(Season)):filter_plan_season]
```

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Expected clarity)):filter_plan_clarity]
```

```dataviewjs
const cur = dv.current();
const water = cur.filter_plan_water, season = cur.filter_plan_season || "winter", clarity = cur.filter_plan_clarity || "stained";
const loc = dv.page(water);
if (!loc) { dv.paragraph("Water note not found: " + water); }
else {
  const cover = Array.isArray(loc.cover_tags) ? loc.cover_tags : (loc.cover_tags ? [loc.cover_tags] : []);
  dv.paragraph("Water: " + loc.file.link + " | counties: " + (Array.isArray(loc.counties) ? loc.counties.join(", ") : loc.counties) + " | cited cover words matched to my box: " + (cover.join(", ") || "none cited") + " | season note: [[moc-season-" + season + "]]");
  const cmap = { tannic: ["tannic", "stained", "muddy"], stained: ["stained", "muddy"], clear: ["clear"] };
  const rank = { good: 3, situational: 2, poor: 1 };
  const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
  const rows = [];
  for (const m of dv.pages("#fishing/lure-model")) {
    if (!arr(m.seasons).includes(season)) continue;
    if (!arr(m.clarities).some(c => cmap[clarity].includes(c))) continue;
    const mine = arr(m.cover).filter(c => cover.includes(c));
    const fit = m["regional_fit_" + clarity] || "situational";
    rows.push([m.file.link, m.category, mine.join(", ") || "-", fit, m.total_quantity, mine.length, rank[fit] || 0]);
  }
  rows.sort((a, b) => b[5] - a[5] || b[6] - a[6] || b[4] - a[4]);
  dv.header(3, "Candidates (" + rows.length + ")");
  dv.table(["Model", "Type", "Matches this water's cover", "Fit (" + clarity + ")", "Lures"], rows.slice(0, 15).map(r => r.slice(0, 5)));
  if (rows.length > 15) dv.paragraph("Showing the top 15 of " + rows.length + ".");
}
```
"""
    write(VAULT / "dashboards" / "dashboard-trip-planner.md", fm_block(_pf) + _PLAN.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory"))
          .replace("@@WATERS@@", opts([(a, b) for a, b, _ in _locrows])).replace("@@SEASONS@@", opts([(x, x.title()) for x in _SE])))

    # ---- color picker
    _cf = dfm("Color picker", filter_color_clarity="stained", filter_color_family="any", filter_color_confirmed=False)
    _cf = keep_filters(VAULT / "dashboards" / "dashboard-color-picker.md", _cf, ["filter_color_clarity", "filter_color_family", "filter_color_confirmed"])
    _fams2 = sorted({it.get("color_family") for it in items if it.get("color_family")})
    _COL = """# Color picker

Back to @@ROOT@@. Related: [[guide-color-coverage]], [[dashboard-gallery|Lure gallery]], [[guide-north-florida-water-types]].

> [!info] How this works
> Choose the water clarity and, if you like, one color family. The table lists colorways in my box whose regional-fit label for that clarity is good first, then situational. Labels are rule-based general practice (see the water-types guide), not a catch record.

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Water clarity)):filter_color_clarity]
```

```meta-bind
INPUT[select(option(any, All color families), @@FAMS@@, title(Color family)):filter_color_family]
```

`INPUT[toggle(title(Confirmed colors only)):filter_color_confirmed]`

```dataviewjs
const cur = dv.current();
const clarity = cur.filter_color_clarity || "stained", fam = cur.filter_color_family || "any", onlyConf = cur.filter_color_confirmed === true;
const rank = { good: 3, situational: 2, poor: 1 };
const rows = dv.pages("#fishing/lure")
  .where(p => (fam === "any" || p.color_family === fam) && (!onlyConf || p.color_confirmed === true))
  .map(p => ({ p: p, fit: p["regional_fit_" + clarity] || "situational" }))
  .where(x => x.fit !== "poor")
  .sort(x => -(rank[x.fit] || 0) * 1000 - (x.p.quantity || 0));
dv.paragraph(rows.length + " colorways (good first).");
dv.table(["Lure", "Color", "Family", "Fit", "Qty"], rows.slice(0, 60).map(x => [x.p.file.link, x.p.display_title || x.p.color, x.p.color_family, x.fit, x.p.quantity]));
if (rows.length > 60) dv.paragraph("Showing the first 60; narrow with the color family.");
```
"""
    write(VAULT / "dashboards" / "dashboard-color-picker.md", fm_block(_cf) + _COL.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")).replace("@@FAMS@@", opts([(x, x.replace('-', ' ').title()) for x in _fams2])))

    # ---- box maintenance and research queue
    _mf = dfm("Box maintenance", filter_maint_view="hooks")
    _mf = keep_filters(VAULT / "dashboards" / "dashboard-box-maintenance.md", _mf, ["filter_maint_view"])
    _MNT = """# Box maintenance and research queue

Back to @@ROOT@@. Related: [[dashboard-needs-review|Needs review]], [[guide-box-analytics]], [[dashboard-inventory|Inventory]].

```meta-bind
INPUT[select(option(hooks, Hooks and tuning notes), option(status, Not in the box), option(review, Low-confidence identifications), option(specs, Models missing depth or sound), title(Show)):filter_maint_view]
```

```dataviewjs
const view = dv.current().filter_maint_view || "hooks";
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const lures = dv.pages("#fishing/lure");
if (view === "hooks") {
  const rows = lures.where(p => arr(p.hook_mods).length > 0 || arr(p.review_reasons).some(r => /treble|hook|ring/i.test(String(r))));
  dv.paragraph(rows.length + " lures with hook notes or hook-related verification notes.");
  dv.table(["Lure", "Hook mods", "Verification notes"], rows.sort(p => p.file.name).map(p => [p.file.link, arr(p.hook_mods).join("; ") || "-", arr(p.review_reasons).filter(r => /treble|hook|ring/i.test(String(r))).join("; ") || "-"]));
} else if (view === "status") {
  const rows = lures.where(p => p.inventory_status && p.inventory_status !== "in-box");
  dv.paragraph(rows.length + " lures not marked in-box.");
  dv.table(["Lure", "Status", "Stored"], rows.sort(p => p.file.name).map(p => [p.file.link, p.inventory_status, p.storage_location || "-"]));
} else if (view === "review") {
  const rows = lures.where(p => p.needs_human_review === true);
  dv.paragraph(rows.length + " lures need a human look.");
  dv.table(["Lure", "Confidence", "Why"], rows.sort(p => p.conf_rank).slice(0, 80).map(p => [p.file.link, p.id_confidence, arr(p.review_reasons).join("; ")]));
} else {
  const rows = dv.pages("#fishing/lure-model").where(m => !m.depth_max_ft || !m.sound_profile);
  dv.paragraph(rows.length + " models missing a recorded depth or sound. Topwater depth is the surface, so it is not a gap in practice.");
  dv.table(["Model", "Type", "Depth", "Sound", "Lures"], rows.sort(m => m.file.name).map(m => [m.file.link, m.category, m.depth_max_ft ? m.depth_max_ft + " ft" : "unknown", m.sound_profile || "unknown", m.total_quantity]));
}
```
"""
    write(VAULT / "dashboards" / "dashboard-box-maintenance.md", fm_block(_mf) + _MNT.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")))

    # ---- water explorer
    _wf = dfm("Water explorer", filter_water_county="any", filter_water_cover="any")
    _wf = keep_filters(VAULT / "dashboards" / "dashboard-water-explorer.md", _wf, ["filter_water_county", "filter_water_cover"])
    _ctags = sorted({t for f_ in (VAULT / "locations").rglob("loc-*.md") for t in (yaml.safe_load(re.match(r"---\n(.*?)\n---\n", f_.read_text(encoding="utf8"), re.S).group(1)).get("cover_tags") or [])})
    _EXP = """# Water explorer

Back to @@ROOT@@. Related: [[moc-region-north-florida]], [[dashboard-trip-planner|Trip planner]], [[guide-north-florida-hydrology]].

> [!info] How this works
> Filter the cited public waters by county or by a cited cover word. `Cited facts` is the number of sourced claims in the water note: more means a deeper note, fewer means a gap to research.

```meta-bind
INPUT[select(option(any, Any county), @@COUNTIES@@, title(County)):filter_water_county]
```

```meta-bind
INPUT[select(option(any, Any cited cover), @@COVER@@, title(Cited cover word)):filter_water_cover]
```

```dataviewjs
const cur = dv.current();
const county = cur.filter_water_county || "any", cover = cur.filter_water_cover || "any";
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/location")
  .where(p => p.fishable !== false && (county === "any" || arr(p.counties).includes(county)) && (cover === "any" || arr(p.cover_tags).includes(cover)))
  .sort(p => -(p.claim_count || 0));
dv.paragraph(rows.length + " waters.");
dv.table(["Water", "System", "Counties", "Cited facts", "Cited cover"], rows.map(p => [p.file.link, p.system || "-", arr(p.counties).join(", "), p.claim_count, arr(p.cover_tags).join(", ") || "-"]));
```
"""
    write(VAULT / "dashboards" / "dashboard-water-explorer.md", fm_block(_wf) + _EXP.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory"))
          .replace("@@COUNTIES@@", opts([(c, c) for c in _counties])).replace("@@COVER@@", opts([(c, c.replace('-', ' ')) for c in _ctags])))

    # ---- what's biting now
    _nf = dfm("What's biting now", filter_now_season="auto", filter_now_clarity="stained")
    _nf = keep_filters(VAULT / "dashboards" / "dashboard-bite-now.md", _nf, ["filter_now_season", "filter_now_clarity"])
    _NOW = """# What's biting now

Back to @@ROOT@@. Related: [[dashboard-trip-planner|Trip planner]], [[guide-tray-loadouts]], [[moc-region-north-florida]].

> [!warning] Season is a rough default
> "Auto" maps today's month to a season with a simple general-practice calendar (Dec-Jan winter, Feb pre-spawn, Mar-Apr spawn, May post-spawn, Jun-Sep summer, Oct-Nov fall). The research found no sourced month calendar for North Florida; cited spawn temperatures (about 60 F and up) are on the season notes. Water temperature beats the calendar, so override the season when the water says otherwise.

```meta-bind
INPUT[select(option(auto, Auto - from today's month), @@SEASONS@@, title(Season)):filter_now_season]
```

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Expected clarity)):filter_now_clarity]
```

```dataviewjs
const cur = dv.current();
const auto = { 1: "winter", 2: "pre-spawn", 3: "spawn", 4: "spawn", 5: "post-spawn", 6: "summer", 7: "summer", 8: "summer", 9: "summer", 10: "fall", 11: "fall", 12: "winter" };
let season = cur.filter_now_season || "auto";
if (season === "auto") season = auto[new Date().getMonth() + 1];
const clarity = cur.filter_now_clarity || "stained";
const cmap = { tannic: ["tannic", "stained", "muddy"], stained: ["stained", "muddy"], clear: ["clear"] };
const rank = { good: 3, situational: 2, poor: 1 };
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
dv.paragraph("Season: **" + season + "** (see [[moc-season-" + season + "]]) | clarity: **" + clarity + "**");
const lures = dv.pages("#fishing/lure");
const cands = dv.pages("#fishing/lure-model")
  .where(m => arr(m.seasons).includes(season) && arr(m.clarities).some(c => cmap[clarity].includes(c)))
  .map(m => ({ m: m, fit: m["regional_fit_" + clarity] || "situational" }))
  .sort(x => -(rank[x.fit] || 0) * 1000 - (x.m.total_quantity || 0));
const per = {}, tray = [];
for (const x of cands) { const c = x.m.category; if ((per[c] || 0) >= 2) continue; per[c] = (per[c] || 0) + 1; tray.push(x); if (tray.length >= 8) break; }
const rows = tray.map(x => {
  const best = lures.where(l => l.model_slug === x.m.model_slug).sort(l => -(rank[l["regional_fit_" + clarity]] || 0) * 1000 - (l.quantity || 0))[0];
  return [x.m.file.link, x.m.category, x.m.depth_max_ft ? (x.m.depth_min_ft || 0) + " to " + x.m.depth_max_ft + " ft" : "unknown", x.fit, best ? best.file.link : "-"];
});
dv.table(["Model", "Type", "Depth", "Fit", "Colorway to tie on"], rows);
if (rows.length === 0) dv.paragraph("No model in the box lists this season and clarity yet.");
```
"""
    write(VAULT / "dashboards" / "dashboard-bite-now.md", fm_block(_nf) + _NOW.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")).replace("@@SEASONS@@", opts([(x, x.title()) for x in _SE])))

    # ---- gap-based shopping list
    _gf2 = dfm("Shopping gaps", filter_gap_min=8)
    _gf2 = keep_filters(VAULT / "dashboards" / "dashboard-shopping-gaps.md", _gf2, ["filter_gap_min"])
    _gf2["filter_gap_min"] = int(_gf2["filter_gap_min"])
    _GAP = """# Gap-based shopping list

Back to @@ROOT@@. Related: [[guide-box-analytics]], [[dashboard-box-maintenance|Box maintenance]], [[guide-tray-loadouts]].

> [!info] How this works
> Counts models in the box by recorded depth, season, clarity and type/buoyancy. A row is flagged when fewer models than the threshold cover it. A gap means few models in the box carry that recorded trait; it does not say a bait is good, and it never names a product. Check the unknown-spec list first: some gaps are research gaps, not box gaps.

Flag rows with fewer than `INPUT[number(minValue(1), maxValue(40)):filter_gap_min]` models.

```dataviewjs
const min = Number(dv.current().filter_gap_min) || 8;
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const models = dv.pages("#fishing/lure-model");
const flag = (n) => n < min ? "GAP" : "";
dv.header(3, "Depth bands (models with a recorded depth)");
const bands = [["0 to 3 ft", 0, 3], ["3 to 8 ft", 3, 8], ["8 to 15 ft", 8, 15], ["15 ft and deeper", 15, 99]];
dv.table(["Band", "Models", "Flag"], bands.map(([l, lo, hi]) => { const n = models.where(m => m.depth_max_ft && m.depth_max_ft >= lo && (m.depth_min_ft || 0) <= hi).length; return [l, n, flag(n)]; }));
dv.header(3, "Seasons");
dv.table(["Season", "Models", "Flag"], ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"].map(s => { const n = models.where(m => arr(m.seasons).includes(s)).length; return [s, n, flag(n)]; }));
dv.header(3, "Water clarity");
dv.table(["Clarity", "Models", "Flag"], ["tannic", "stained", "muddy", "clear"].map(c => { const n = models.where(m => arr(m.clarities).includes(c)).length; return [c, n, flag(n)]; }));
dv.header(3, "Type by buoyancy (recorded only)");
const types = [...new Set(models.map(m => m.category))].sort();
const rows = [];
for (const t of types) for (const b of ["floating", "suspending", "sinking"]) { const n = models.where(m => m.category === t && m.buoyancy === b).length; rows.push([t, b, n, flag(n)]); }
dv.table(["Type", "Buoyancy", "Models", "Flag"], rows);
dv.header(3, "Research before buying: models with no recorded depth, sound or buoyancy");
const unk = models.where(m => (!m.depth_max_ft && m.category !== "topwater") || !m.sound_profile || !m.buoyancy);
dv.table(["Model", "Depth", "Sound", "Buoyancy"], unk.sort(m => m.file.name).map(m => [m.file.link, m.depth_max_ft || "unknown", m.sound_profile || "unknown", m.buoyancy || "unknown"]));
```
"""
    write(VAULT / "dashboards" / "dashboard-shopping-gaps.md", fm_block(_gf2) + _GAP.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")))

    # ---- hook and ring checks (private sidecar, public dashboard)
    _hk = VAULT / "_private" / "hook_checks.json"
    _hcur = json.loads(_hk.read_text(encoding="utf8")) if _hk.exists() else {}
    for _i in items:
        _hcur.setdefault(_i["item_slug"], {"last_checked": None, "condition": None, "notes": None})
    _hk.write_text(json.dumps(_hcur, indent=1, ensure_ascii=False), encoding="utf8")
    _HOOK = """# Hook and ring checks

Back to @@ROOT@@. Related: [[dashboard-box-maintenance|Box maintenance]], [[dashboard-inventory|Inventory]].

> [!warning] Private data
> Check dates live in `_private/hook_checks.json` (gitignored). For each lure slug set `last_checked` to `YYYY-MM-DD`, `condition` to one of `ok`, `dull`, `rust`, `bent`, `replace`, and put anything else in `notes`. This dashboard only reads that file.

```dataviewjs
const root = dv.current().file.folder.replace(/\\/?dashboards$/, "");
const base = root ? root + "/" : "";
let side = {};
try { side = JSON.parse(await app.vault.adapter.read(base + "_private/hook_checks.json")); }
catch (e) { dv.paragraph("Could not read " + base + "_private/hook_checks.json"); }
const pages = dv.pages("#fishing/lure");
const rows = [];
let never = 0;
for (const p of pages) {
  const r = side[p.item_slug] || {};
  if (!r.last_checked) never++;
  rows.push([p.file.link, p.quantity, r.last_checked || "never", r.condition || "-", (Array.isArray(p.hook_mods) ? p.hook_mods.join("; ") : "") || "-", r.notes || ""]);
}
dv.paragraph("Never checked: " + never + " of " + pages.length + ". Attention first: bad condition, then never checked, then oldest.");
const bad = new Set(["rust", "bent", "replace", "dull"]);
const score = (r) => (bad.has(r[3]) ? 0 : (r[2] === "never" ? 1 : 2));
rows.sort((a, b) => score(a) - score(b) || String(a[2]).localeCompare(String(b[2])));
dv.table(["Lure", "Qty", "Last checked", "Condition", "Hook mods on record", "Notes"], rows.slice(0, 60));
if (rows.length > 60) dv.paragraph("Showing the 60 needing attention first.");
```
"""
    write(VAULT / "dashboards" / "dashboard-hook-checks.md", fm_block(dfm("Hook and ring checks")) + _HOOK.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")))

    # ---- technique dashboards (Phase 4)
    _tcover = sorted({c for r_ in TREC.values() for c in (r_.get("cover") or [])})
    _SEAS = [x for x, _ in PHASES]
    _wt = dfm("Which technique now", filter_tq_season="any", filter_tq_clarity="any", filter_tq_cover="any", filter_tq_family="any", filter_tq_depth=0)
    _wt = keep_filters(VAULT / "dashboards" / "dashboard-which-technique.md", _wt, ["filter_tq_season", "filter_tq_clarity", "filter_tq_cover", "filter_tq_family", "filter_tq_depth"])
    if isinstance(_wt["filter_tq_depth"], str):
        try:
            _wt["filter_tq_depth"] = int(float(_wt["filter_tq_depth"]))
        except ValueError:
            _wt["filter_tq_depth"] = 0
    _WT = """# Which technique now

Back to @@ROOT@@. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-technique-baits|Technique to baits]], [[guide-technique-by-conditions]], [[dashboard-bite-now|What's biting now]].

> [!info] How this works
> Filters read the cited conditions stored in each technique note. A technique with no cited value for a filter is still listed (marked with a dash), because missing data is not the same as "does not work". Depth 0 means any depth.

```meta-bind
INPUT[select(option(any, Any season), @@SEASONS@@, title(Season)):filter_tq_season]
```

```meta-bind
INPUT[select(option(any, Any clarity), option(clear, Clear), option(stained, Stained), option(tannic, Tannic), option(muddy, Muddy), title(Water clarity)):filter_tq_clarity]
```

```meta-bind
INPUT[select(option(any, Any cover), @@COVER@@, title(Cover)):filter_tq_cover]
```

```meta-bind
INPUT[select(option(any, Any family), @@FAMS@@, title(Family)):filter_tq_family]
```

```meta-bind
INPUT[number(minValue(0), maxValue(60), title(Target depth in feet)):filter_tq_depth]
```

```dataviewjs
const cur = dv.current();
const season = cur.filter_tq_season || "any", clarity = cur.filter_tq_clarity || "any", cover = cur.filter_tq_cover || "any", fam = cur.filter_tq_family || "any";
const depth = Number(cur.filter_tq_depth) || 0;
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique")
  .where(p => (fam === "any" || p.family === fam)
    && (season === "any" || arr(p.seasons).length === 0 || arr(p.seasons).includes(season))
    && (clarity === "any" || arr(p.clarities).length === 0 || arr(p.clarities).includes(clarity))
    && (cover === "any" || arr(p.cover).length === 0 || arr(p.cover).includes(cover))
    && (depth === 0 || p.depth_max_ft == null || (depth <= p.depth_max_ft && (p.depth_min_ft == null || depth >= p.depth_min_ft))))
  .sort(p => [p.flagship ? 0 : 1, -(p.claim_count || 0)]);
dv.paragraph(rows.length + " techniques match.");
dv.table(["Technique", "Family", "Seasons", "Water", "Depth ft", "Cover", "Cited claims", "Baits in vault"],
  rows.map(p => [p.file.link, p.family, arr(p.seasons).join(", ") || "-", arr(p.clarities).join(", ") || "-",
    p.depth_max_ft != null ? ((p.depth_min_ft != null ? p.depth_min_ft : "?") + " to " + p.depth_max_ft) : "-", arr(p.cover).join(", ") || "-", p.claim_count, p.baits_in_vault]));
```
"""
    write(VAULT / "dashboards" / "dashboard-which-technique.md", fm_block(_wt) + _WT.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory"))
          .replace("@@SEASONS@@", opts([(x, x.title()) for x in _SEAS])).replace("@@COVER@@", opts([(c, c.replace("-", " ")) for c in _tcover]))
          .replace("@@FAMS@@", opts(list(TFAMS.items()))))

    _tb = dfm("Technique to baits", filter_tb_technique=TAX["techniques"][0]["slug"] if TAX["techniques"] else "")
    _tb = keep_filters(VAULT / "dashboards" / "dashboard-technique-baits.md", _tb, ["filter_tb_technique"])
    _TB = """# Technique to baits

Back to @@ROOT@@. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-which-technique|Which technique now]], [[dashboard-tie-on|What should I tie on]].

> [!info] How this works
> Pick a technique to see the photographed baits in the vault that fit it by category. If none are listed, the baits for that technique are owned but not yet inventoried: it is a to-do, not a gap.

```meta-bind
INPUT[select(@@TECHS@@, title(Technique)):filter_tb_technique]
```

```dataviewjs
const slug = dv.current().filter_tb_technique;
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const t = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique" && p.technique_slug === slug)[0];
if (!t) { dv.paragraph("Pick a technique."); } else {
  dv.paragraph("Technique: " + t.file.link + " (" + arr(t.model_categories).join(", ") + ")");
  const ms = dv.pages("#fishing/lure-model").where(m => arr(t.model_categories).includes(m.category));
  const cb = dv.pages("#fishing/catalog").where(p => p.type === "fishing-catalog-bait" && arr(p.technique_slugs).includes(slug));
  if (cb.length) { dv.header(3, "Catalog baits (owned, not yet inventoried)"); dv.table(["Catalog bait", "Brand", "Type"], cb.map(p => [p.file.link, p.brand, p.category])); }
  if (ms.length === 0) { dv.paragraph("Owned, not yet inventoried. Nothing photographed in this category yet."); }
  else { dv.table(["Model", "Type", "Depth", "Sound", "Lures in box"], ms.sort(m => m.file.name).map(m => [m.file.link, m.category, m.depth_max_ft ? m.depth_max_ft + " ft" : "unknown", m.sound_profile || "unknown", m.total_quantity])); }
}
```
"""
    write(VAULT / "dashboards" / "dashboard-technique-baits.md", fm_block(_tb) + _TB.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory"))
          .replace("@@TECHS@@", opts([(t["slug"], TREC[t["slug"]]["name"]) for t in TAX["techniques"]])))

    _ip = dfm("Inventory pending")
    _IP = """# Inventory pending

Back to @@ROOT@@. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-technique-baits|Technique to baits]], [[dashboard-which-technique|Which technique now]].

> [!important] This is an inventory to-do list, not a shopping list
> Every technique below is fished with baits already owned; they have not been photographed or added to the vault. Nothing here feeds the shopping-gaps dashboard.

```dataviewjs
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique" && p.baits_in_vault === 0).sort(p => p.family);
dv.paragraph(rows.length + " techniques have no photographed baits yet.");
dv.table(["Technique", "Family", "Bait categories to inventory", "Status"], rows.map(p => [p.file.link, p.family, arr(p.model_categories).join(", "), p.inventory_status]));
const cats = {};
rows.forEach(p => arr(p.model_categories).forEach(c => cats[c] = (cats[c] || 0) + 1));
dv.header(3, "Catalog baits waiting to be photographed");
const cat = dv.pages("#fishing/catalog").where(p => p.type === "fishing-catalog-bait").sort(p => p.category);
dv.table(["Catalog bait", "Brand", "Type", "Cited claims"], cat.map(p => [p.file.link, p.brand, p.category, p.claim_count]));
dv.header(3, "Categories by number of techniques waiting");
dv.table(["Category", "Techniques waiting"], Object.entries(cats).sort((a, b) => b[1] - a[1]));
```
"""
    write(VAULT / "dashboards" / "dashboard-inventory-pending.md", fm_block(_ip) + _IP.replace("@@ROOT@@", wl(ROOT_MOC, "Fishing Tackle Inventory")))

    # ------------------------------------------------------------------ private sidecar
    side = VAULT / "_private" / "purchases.json"
    cur = json.loads(side.read_text(encoding="utf8")) if side.exists() else {}
    for i in items:
        cur.setdefault(i["item_slug"], {"price_usd": None, "date": None, "retailer": None})
    side.parent.mkdir(parents=True, exist_ok=True)
    side.write_text(json.dumps(cur, indent=1, ensure_ascii=False), encoding="utf8")

    print(f"items {n_item} models {n_model} mocs {len(cats) + len(brands) + len(fams) + 1} warnings {len(warnings)}")
    for w in warnings[:20]:
        print("WARN", w)


if __name__ == "__main__":
    main()
