"""region_notes.py - build deep North Florida location notes from data/region_cache/*.json.

Called by 08_generate_notes.py with a ctx dict of helpers. Pure function of the cache + model data:
- merges every cache file's waters by slug (st-johns-system.json + deep-*.json), dedupes claims by quote;
- sections by claim field; every fact carries a source link and the verbatim wording in a collapsed box;
- 'What my box offers here' = deterministic match of cited cover words to each model's recorded
  tactics.cover vocabulary (different per water, labelled as matching, not as the source's advice);
- links: only to the water's own connections/neighbours and to the specific models/hydrology guide that apply.
"""
import re
from collections import defaultdict

SECTIONS = [
    ("Overview and size", ("size", "history", "connections", "water_type")),
    ("Depth and structure", ("depth", "cover")),
    ("Water color and chemistry", ("clarity_color", "clarity", "chemistry")),
    ("Vegetation", ("vegetation",)),
    ("Fish community and forage", ("fish", "forage")),
    ("Public access", ("access",)),
    ("Hazards and conditions", ("hazard", "hazards")),
    ("Seasonal notes", ("seasonal",)),
    ("Gauges and hydrology", ("gauge",)),
    ("Other", ("other",)),
]
COVER_KEYS = [  # (regex over cited text, [model tactics.cover tokens])
    (r"dock|piling|marina", ["docks"]),
    (r"stump|standing timber|timber|cypress|laydown|fallen|tree", ["stumps", "wood", "laydowns"]),
    (r"hydrilla|eelgrass|vallisneria|hyacinth|grass(?! shrimp)|vegetat|maidencane|bulrush|knotgrass", ["submerged-grass", "shallow-grass", "grass-edges"]),
    (r"lily|spatterdock|pad", ["lily-pads"]),
    (r"jett|riprap|rock|seawall|bridge", ["riprap", "rock"]),
    (r"\bpoint|flat", ["points", "flats"]),
    (r"drop-?off|channel|ledge|deeper", ["ledges"]),
]


def kebab(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def short_name(n):
    return re.sub(r" *[(].*", "", n).strip()


CANON = [  # (substring in lowercase name, (slug, display name)) - first match wins
    ("rodman", ("loc-rodman-reservoir", "Rodman Reservoir and the Ocklawaha River")),
    ("black creek", ("loc-black-creek", "Black Creek")),
    ("doctors lake", ("loc-doctors-lake", "Doctors Lake")),
    ("lower st", ("loc-lower-st-johns-river", "Lower St. Johns River (Jacksonville to Palatka)")),
    ("crescent", ("loc-lake-crescent", "Lake Crescent")),
    ("george", ("loc-lake-george", "Lake George")),
    ("orange lake", ("loc-orange-lake", "Orange Lake")),
    ("lochloosa", ("loc-lochloosa-lake", "Lochloosa Lake")),
    ("santa fe", ("loc-lake-santa-fe", "Lake Santa Fe")),
    ("jacksonville-area", ("loc-jax-community-ponds", "Jacksonville-area community ponds")),
]


NON_FISHING = {  # slug -> why no box matching (judged from the cited claims; revisit if a source says otherwise)
    "loc-sheeler-lake": "The park plan describes recreation access to this sinkhole lake as closed (verify current status on the park page).",
    "loc-pebble-lake": "No source read describes fishing here, and the lake is cited as drying out.",
    "loc-devil-s-washbasin": "No source read describes fishing here; it is a roughly 3-acre spring-fed basin.",
    "loc-gold-head-branch": "This is the seepage stream and ravine that feeds the lake, not a sourced fishing water.",
}


def canon(name):
    low = name.lower()
    for k, v in CANON:
        if k in low:
            return v
    return ("loc-" + kebab(short_name(name)), short_name(name))


PRIVATE = {  # slug -> access note. Private water: never suggested (fishable: false). Remove the entry if the owner gets access.
    "loc-lake-asbury": "Private: the lot owners' association reserves access for residents (see Public access).",
    "loc-kingsley-lake": "Treated as private: no public ramp or beach. The cited sources describe access only through Camp Blanding with a permit (see Public access).",
}


REFUTED_LEADS = ("losco", "palmetto leaves")  # scouting leads the sources did not support as fishing waters; listed under "not found" instead


def merge_waters(caches):
    """caches: list of loaded JSON dicts. Returns {slug: water} with merged, deduped claims."""
    out = {}
    for c in caches:
        for w in c.get("waters", []):
            if not w.get("claims") or "hydrology" in w["name"].lower() or any(r in w["name"].lower() for r in REFUTED_LEADS):
                continue
            slug, disp = canon(w["name"])
            cur = out.setdefault(slug, {"name": disp, "system": None, "counties": [], "claims": [], "agency_links": []})
            cur["system"] = cur["system"] or w.get("system")
            for co in w.get("counties", []) or []:
                if co not in cur["counties"]:
                    cur["counties"].append(co)
            have = {x.get("quote", "")[:80]: x for x in cur["claims"]}
            for cl in w["claims"]:
                if cl.get("quote", "")[:80] not in have and cl.get("url") and cl.get("text"):
                    cur["claims"].append(cl); have[cl.get("quote", "")[:80]] = cl
                elif cl.get("cover_tags") and cl.get("quote", "")[:80] in have:
                    old = have[cl["quote"][:80]]  # same quote already filed (e.g. under access, or for a second cover type)
                    old["cover_tags"] = sorted(set(old.get("cover_tags", [])) | set(cl["cover_tags"]))
            for u in w.get("agency_links", []) or []:
                if u not in cur["agency_links"]:
                    cur["agency_links"].append(u)
    return out


def build(ctx, caches):
    wl, fm_block, clean, TODAY = ctx["wl"], ctx["fm_block"], ctx["clean"], ctx["TODAY"]
    models, by_model, eff_qty, DER_M = ctx["models"], ctx["by_model"], ctx["eff_qty"], ctx["DER_M"]
    model_title, mlink, ROOT_MOC, REGION_MOC = ctx["model_title"], ctx["mlink"], ctx["ROOT_MOC"], ctx["REGION_MOC"]
    waters = merge_waters(caches)
    names = {s: w["name"] for s, w in waters.items()}
    HYDRO = "guide-north-florida-hydrology"
    notes = {}

    def claim(c):
        st = {"agency": "agency", "extension": "extension"}.get(c.get("source_type"), "")
        out = f"- {clean(c['text'])} ([source]({c['url']}){', ' + st if st else ''})\n"
        if c.get("quote"):
            out += f"  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)\n  > {c['quote'].replace(chr(10), ' ').strip()}\n"
        return out

    def link_targets(w, slug):
        """other waters this one connects to (from cited 'connections' text) and same-system neighbours."""
        tgt = []
        blob = " ".join(c["text"] + " " + c.get("quote", "") for c in w["claims"] if c.get("field") in ("connections", "water_type", "history"))
        for s2, n2 in names.items():
            if s2 == slug:
                continue
            key = re.sub(r"\b(lake|river|reservoir|creek|the)\b", "", n2, flags=re.I).strip()
            if key and len(key) > 3 and re.search(re.escape(key), blob, re.I):
                tgt.append(s2)
        sysn = (w.get("system") or "").lower()
        for s2, w2 in waters.items():
            if s2 != slug and s2 not in tgt and sysn and (w2.get("system") or "").lower() == sysn:
                tgt.append(s2)
        return tgt[:5]

    def box_matches(w):
        text = " ".join((c["text"] + " " + c.get("quote", "")) for c in w["claims"] if not c.get("cover_tags") and c.get("field") in ("cover", "vegetation", "depth", "other", "hazard"))
        hit = defaultdict(list)
        for c in w["claims"]:  # researched claims carry checked labels; use those, not the keyword guess below
            for t in c.get("cover_tags", []):
                hit[t].append(t)
        for rx, toks in COVER_KEYS:
            m = re.search(rx, text, re.I)
            if m:
                for t in toks:
                    hit[t].append(m.group(0).lower())
        rows = []
        for slug, m in models.items():
            if not by_model.get(slug):
                continue
            cov = (m.get("tactics") or {}).get("cover", [])
            why = [t for t in cov if t in hit]
            if why:
                rows.append((len(why), slug, why))
        rows.sort(key=lambda r: (-r[0], models[r[1]]["category"], model_title(models[r[1]]).lower()))
        return rows[:12], hit

    for slug, w in sorted(waters.items()):
        by_field = defaultdict(list)
        for c in w["claims"]:
            by_field[c.get("field", "other")].append(c)
        t = fm_block({"type": "fishing-location", "tags": ["fishing", "fishing/location", "fishing/region/north-florida"],
                      "aliases": [w["name"]], "status": "seedling", "certainty": "provisional",
                      "created": TODAY, "modified": TODAY, "link-up": f"[[{REGION_MOC}]]",
                      "system": (re.sub("public access unconfirmed", "private, residents only", w.get("system") or "") if slug in PRIVATE else w.get("system") or ""), "counties": w["counties"], "claim_count": len(w["claims"]),
                      "cover_tags": sorted(box_matches(w)[1]),
                      **({"fishable": False} if slug in NON_FISHING or slug in PRIVATE else {}),
                      **({"access": "private"} if slug in PRIVATE else {})})
        t += f"# {w['name']}\n\n"
        if slug in PRIVATE:
            t += f"> [!warning] Private water\n> {PRIVATE[slug]}\n\n"
        t += (f"> [!abstract] North Florida water\n> {len(w['claims'])} cited facts"
              + (f"; system: {(re.sub('public access unconfirmed', 'private, residents only', w['system']) if slug in PRIVATE else w['system'])}" if w.get("system") else "")
              + (f"; counties: {', '.join(w['counties'])}" if w["counties"] else "")
              + ". Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.\n\n")
        used = set()
        for title, fields in SECTIONS:
            cl = [c for f in fields for c in by_field.get(f, [])]
            used.update(fields)
            if cl:
                t += f"## {title}\n\n" + "".join(claim(c) for c in cl) + "\n"
        for f, cl in by_field.items():
            if f not in used:
                t += f"## {f.replace('_', ' ').title()}\n\n" + "".join(claim(c) for c in cl) + "\n"
        ai = ctx.get("ai_depth", {}).get(slug)
        if ai and ai.get("entries"):
            mt = ai.get("meta", {})
            t += ("> [!caution] AI-generated analysis - NOT source material, may be off\n"
                  f"> Written by a local model ({mt.get('writer', '?')}) from the cited facts on this page and checked by a second model ({mt.get('judge', '?')}). "
                  "It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.\n>\n")
            for e in ai["entries"]:
                body = e["text"].replace("\n", "\n> ")
                t += f"> **{e['heading']}** ({'follows from the cited facts' if e.get('basis') == 'derived' else 'general bass-fishing practice'})\n> {body}\n>\n"
            t = t.rstrip("> \n") + "\n\n"
        have_clarity = any(f in by_field for f in ("clarity_color", "clarity"))
        gaps = [g for g, ok in (("Typical water clarity and color", have_clarity), ("Gauge or tide station", "gauge" in by_field),
                                ("Public access details", "access" in by_field), ("Depth", "depth" in by_field)) if not ok]
        if gaps:
            t += "## Not yet sourced\n\n" + "\n".join(f"- {g}" for g in gaps) + "\n\n"
        rows, hit = box_matches(w)
        t += "## What my box offers here\n\n"
        if slug in PRIVATE:
            t += "> [!info] Not matched\n> Private water, so no bait list is built.\n\n"
        elif slug in NON_FISHING:
            t += ("> [!info] Not matched\n> " + NON_FISHING[slug] + " No bait list is built for it; it is kept as context for the nearby fishing water.\n\n")
        elif rows:
            t += ("> [!info] How this list is made\n> It matches the cover and vegetation words cited above (" + ", ".join(sorted(hit)) +
                  ") to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is "
                  + ("cited above." if have_clarity else "not cited, so check the water color before choosing colors (see " + wl("guide-north-florida-water-types", "North Florida water types") + ").") + "\n\n")
            for n, s, why in rows:
                t += f"- {mlink(s)} - matches: {', '.join(why)}\n"
            t += "\n"
        else:
            t += "No cover words were cited for this water, so nothing is matched yet.\n\n"
        tg = link_targets(w, slug)
        if tg:
            t += "## Connected and nearby waters\n\n" + "\n".join(f"- {wl(s2, names[s2])}" for s2 in tg) + "\n\n"
        t += ("## Before you go\n\n> [!warning] Check conditions yourself\n> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: "
              "[FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/)."
              + "".join(f"\n> - [{u.split('/')[-1] or u.split('/')[-2]}]({u})" for u in w["agency_links"][:4] if "regulations" not in u) + "\n\n")
        t += "> [!important] Personal spots\n> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.\n\n"
        t += f"## See also\n\n- {wl(REGION_MOC, 'North Florida region')}\n- {wl(HYDRO, 'North Florida hydrology and gauges')}\n- {wl(ROOT_MOC, 'Fishing Tackle Inventory')}\n"
        notes[slug] = t

    # hydrology guide (gauges + tidal/salinity facts from the hydrology cache; also any gauge claims on waters)
    g = [c for cc in caches for w in cc.get("waters", []) if "hydrology" in w["name"].lower() for c in w["claims"]]
    g += [dict(c, text=w["name"] + ": " + c["text"]) for w in waters.values() for c in w["claims"]
          if (c.get("field") in ("gauge", "gauges", "chemistry") or re.search(r"\busgs\b|gauge|lake level|minimum level|drainage area|watershed", c["text"], re.I))
          and re.search(r"gauge|station|tide|salin|conductance|usgs|noaa|minimum level|lake level|drainage area|recharge|basin", c["text"] + c.get("quote", ""), re.I)]
    seen, gl = set(), []
    for c in g:
        k = c.get("quote", "")[:80]
        if k not in seen:
            seen.add(k); gl.append(c)
    return waters, notes, gl
