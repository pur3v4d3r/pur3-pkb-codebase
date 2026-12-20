"""Validate data/models/*.json against SCHEMA.json model_record plus project rules.

Rules beyond the schema:
- every model_slug used by data/items must have a model file (45 expected)
- each present spec must be {value, basis, source_url}; basis in manufacturer/retailer/packaging
  REQUIRES an http source_url that also appears in provenance.spec_sources
- basis "inferred" specs are rejected (no uncited specs)
- all 7 required body fields non-empty strings
- file name == model_slug
Usage: python 03_validate_models.py [--workdir PATH]
"""
import argparse
import glob
import json
import os
import sys

import jsonschema

BASES_NEED_URL = {"manufacturer", "retailer", "packaging"}
BODY_REQ = ["overview", "action_mechanics", "conditions_and_forage", "cover_tactics",
            "retrieve_variations", "gear_and_knots", "hardware_and_tuning"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", default=r"D:\01-projects\fishing-inventory\pipeline")
    ap.add_argument("--schema", default=None)
    a = ap.parse_args()
    schema_path = a.schema or os.path.join(a.workdir, "SCHEMA.json")
    schema = json.load(open(schema_path, encoding="utf-8"))
    full = {"$defs": schema["$defs"], **schema["model_record"]}
    val = jsonschema.Draft202012Validator(full)

    item_models = set()
    for f in glob.glob(os.path.join(a.workdir, "data", "items", "*.json")):
        item_models.add(json.load(open(f, encoding="utf-8"))["model_slug"])

    errors, ok = [], 0
    seen = set()
    for f in sorted(glob.glob(os.path.join(a.workdir, "data", "models", "*.json"))):
        name = os.path.basename(f)[:-5]
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception as e:  # noqa
            errors.append(f"{name}: invalid JSON {e}")
            continue
        seen.add(name)
        errs = [f"{name}: schema: {'/'.join(map(str, e.path))}: {e.message[:120]}" for e in val.iter_errors(d)]
        if d.get("model_slug") != name:
            errs.append(f"{name}: model_slug {d.get('model_slug')} != filename")
        if name not in item_models:
            errs.append(f"{name}: no items use this model_slug")
        srcs = set(d.get("provenance", {}).get("spec_sources", []))
        for k, v in d.get("specs", {}).items():
            b = v.get("basis")
            if b == "inferred":
                errs.append(f"{name}: spec {k} basis inferred (uncited)")
            if b in BASES_NEED_URL:
                u = v.get("source_url", "")
                if not u.startswith("http"):
                    errs.append(f"{name}: spec {k} basis {b} lacks http source_url")
                elif u not in srcs:
                    errs.append(f"{name}: spec {k} source_url not in provenance.spec_sources")
        for k in BODY_REQ:
            x = d.get("body", {}).get(k)
            if not x:
                errs.append(f"{name}: body.{k} empty")
        if not srcs:
            errs.append(f"{name}: provenance.spec_sources empty")
        if errs:
            errors += errs
        else:
            ok += 1

    missing = sorted(item_models - seen)
    print(f"models valid: {ok}; files: {len(seen)}; expected: {len(item_models)}; missing: {len(missing)}")
    for m in missing:
        print("  MISSING", m)
    for e in errors:
        print("  ERR", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
