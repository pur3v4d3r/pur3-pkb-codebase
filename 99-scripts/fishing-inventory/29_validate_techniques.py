#!/usr/bin/env python3
"""29_validate_techniques.py - validate data/techniques/*.json against SCHEMA.json technique_record + Phase 4 rules.
Rules: file name == technique_slug; slugs unique and match _taxonomy.json; related_techniques resolve;
every claim with basis 'cited' (the default) needs a non-empty quote and an https URL; 'general-practice' claims need no URL;
claims must not restate regulations/fees (keyword gate); status researched/deepened needs summary + >=3 claims + sources;
images need licence; no GPS-like coordinates. Exit 1 on errors. ASCII-only prints."""
import json
import re
import sys
from pathlib import Path

import jsonschema

PIPE = Path(r"D:\01-projects\fishing-inventory\pipeline")
CLAIM_LISTS = ["rigging", "gear", "retrieve", "mistakes", "north_florida", "conditions_claims"]
REG = re.compile(r"\b(bag limit|creel limit|size limit|license fee|licence fee|fishing license|closed season|slot limit|\$\d)", re.I)
GPS = re.compile(r"\b\d{1,3}\.\d{4,}\s*,\s*-?\d{1,3}\.\d{4,}\b")


def main():
    schema = json.loads((PIPE / "SCHEMA.json").read_text(encoding="utf8"))
    val = jsonschema.Draft202012Validator({"$defs": schema["$defs"], **schema["technique_record"]})
    d = PIPE / "data" / "techniques"
    tax = json.loads((d / "_taxonomy.json").read_text(encoding="utf8"))
    want = {t["slug"]: t for t in tax["techniques"]}
    recs, errs = {}, []
    for f in sorted(d.glob("*.json")):
        if f.name.startswith("_"):
            continue
        r = json.loads(f.read_text(encoding="utf8"))
        recs[f.stem] = r
        for e in val.iter_errors(r):
            errs.append(f"{f.name}: schema {list(e.path)} {e.message[:100]}")
        if r.get("technique_slug") != f.stem:
            errs.append(f"{f.name}: slug != filename")
        t = want.get(f.stem)
        if not t:
            errs.append(f"{f.name}: not in taxonomy")
        elif t["family"] != r.get("family"):
            errs.append(f"{f.name}: family differs from taxonomy")
        n_claims = 0
        for k in CLAIM_LISTS:
            for c in r.get(k, []):
                n_claims += 1
                basis = c.get("basis", "cited")
                if basis == "cited" and not (c.get("quote") and str(c.get("url", "")).startswith("https://")):
                    errs.append(f"{f.name}: cited claim without quote+https url in {k}: {c.get('text', '')[:50]}")
                if REG.search(c.get("text", "")):
                    errs.append(f"{f.name}: regulation/fee wording in {k}: {c['text'][:50]}")
                if GPS.search(json.dumps(c)):
                    errs.append(f"{f.name}: GPS-like text in {k}")
        if r.get("status") in ("researched", "deepened"):
            if not r.get("summary") or n_claims < 3 or not r.get("sources"):
                errs.append(f"{f.name}: status {r['status']} needs summary, >=3 claims, sources")
        for im in r.get("images", []):
            if not im.get("licence"):
                errs.append(f"{f.name}: image without licence")
    for s in want:
        if s not in recs:
            errs.append(f"missing record {s}")
    for s, r in recs.items():
        for x in r.get("related_techniques", []):
            if x not in want:
                errs.append(f"{s}: related technique {x} unknown")
    st = {}
    for r in recs.values():
        st[r["status"]] = st.get(r["status"], 0) + 1
    print("techniques", len(recs), "status", st, "errors", len(errs))
    for e in errs[:40]:
        print(" ", e)
    sys.exit(1 if errs else 0)


main()
