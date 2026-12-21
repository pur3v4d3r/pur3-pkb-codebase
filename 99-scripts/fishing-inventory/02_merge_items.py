#!/usr/bin/env python3
"""
02_merge_items.py - Fishing Inventory pipeline, Stage 2 (validate + merge vision output).

Inputs (written by vision sub-agents):
  data/items_staging/<leaf_slug>/<item_slug>.json   one draft item_record per file
  data/vision/<leaf_slug>.json                      photo_id -> item_slug assignments
  data/photo_manifest.json                          ground truth photo list (Stage 1)

Outputs (rebuilt from scratch on every run, so the script is idempotent):
  data/items/<item_slug>.json   merged item records (identical slugs across leaves unified)
  data/merge_report.json        validation errors, warnings, coverage, merges, counts

Checks
------
* Pydantic validation of every staging record against SCHEMA.json#/item_record
  (enums, required fields, slug + photo-id patterns) plus pipeline rules:
    quantity == len(photo_groups)
    multiset(source_photos) == multiset(flatten(photo_groups)), no photo twice in an item
    needs_human_review == (id_confidence != "high")
    "high" requires color_confirmed and an http(s) URL in identification_evidence
    color_confirmed false -> color starts with "Unconfirmed"
    no spec fields (length/weight/depth/hook size...) and measured_length_in is null
    file name == <item_slug>.json, item_slug starts with model_slug (unless unidentified-)
* Merge: same item_slug in several leaves -> union photo_groups, quantity recomputed,
  lowest id_confidence kept, review_reasons unioned, every source leaf recorded.
* Coverage: every in-scope manifest photo of the selected folder types appears
  exactly once across data/vision/*.json AND exactly once across item photo_groups,
  and both sources agree (photo -> same item_slug).

Usage
-----
  python 02_merge_items.py                          # scope = crank-bait (Session 2)
  python 02_merge_items.py --scope crank-bait,ratte-trap,top-water,jerkbait
  python 02_merge_items.py --scope all

Exit code 0 = no errors (warnings allowed), 1 = errors. Prints are ASCII-only.
"""
import argparse
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

# --------------------------------------------------------------------------- paths
WORKDIR = Path(r"D:\01-projects\fishing-inventory\pipeline")
DATA = WORKDIR / "data"
STAGING = DATA / "items_staging"
VISION = DATA / "vision"
ITEMS = DATA / "items"
MANIFEST = DATA / "photo_manifest.json"
REPORT = DATA / "merge_report.json"

# --------------------------------------------------------------------------- schema
SLUG_RE = r"^[a-z0-9]+(-[a-z0-9]+)*$"
PHOTO_RE = r"^_SKP\d{4}$"
URL_RE = re.compile(r"https?://\S+")

ColorFamily = Literal["shad-natural", "chartreuse-bright", "craw-red", "bluegill-green", "black-blue",
                      "bone-white", "chrome-flash", "perch-firetiger", "translucent-ghost", "custom-specialty"]
InventoryStatus = Literal["in-box", "needs-hooks", "needs-tuning", "restock", "lost", "retired", "wishlist"]
Confidence = Literal["high", "medium", "low"]
WaterClarity = Literal["clear", "stained", "tannic", "muddy"]
Light = Literal["low-light", "overcast", "partly-cloudy", "bright-sun", "night"]
CONF_RANK = {"low": 0, "medium": 1, "high": 2}

# Keys that would mean a spec leaked into an item record (Session 4 owns specs).
SPEC_KEYS = {"specs", "length_in", "length", "weight_oz", "weight", "depth", "depth_min_ft", "depth_max_ft",
             "dive_depth", "running_depth", "hook_size", "hook_type", "hook_count", "split_ring_size",
             "buoyancy", "sound_profile", "msrp_usd", "action"}


class FolderPrior(BaseModel):
    model_config = ConfigDict(extra="allow")
    group: Optional[str] = None
    type: Optional[str] = None
    maker: Optional[str] = None
    name: Optional[str] = None
    size: Optional[str] = None


class Provenance(BaseModel):
    model_config = ConfigDict(extra="allow")
    folder_prior: FolderPrior
    folder_discrepancy: Optional[str] = None
    source_photos: list[str] = Field(min_length=1)
    photo_groups: list[list[str]] = Field(min_length=1)
    identification_evidence: str = Field(min_length=10)
    identified_by: Optional[str] = None
    identified_at: Optional[str] = None

    @field_validator("source_photos")
    @classmethod
    def _photo_ids(cls, v: list[str]) -> list[str]:
        bad = [p for p in v if not re.match(PHOTO_RE, p)]
        if bad:
            raise ValueError(f"bad photo ids {bad}")
        return v

    @field_validator("photo_groups")
    @classmethod
    def _groups(cls, v: list[list[str]]) -> list[list[str]]:
        for g in v:
            if not g:
                raise ValueError("empty photo group")
            bad = [p for p in g if not re.match(PHOTO_RE, p)]
            if bad:
                raise ValueError(f"bad photo ids in group {bad}")
        return v


class ColorGuidance(BaseModel):
    model_config = ConfigDict(extra="allow")
    water_clarity: list[WaterClarity] = []
    light_conditions: list[Light] = []
    forage_match: list[str] = []
    notes: Optional[str] = None


class Images(BaseModel):
    model_config = ConfigDict(extra="allow")
    actual: Optional[str] = None
    actual_alt_views: list[str] = []
    official: Optional[str] = None
    official_source_url: Optional[str] = None
    official_verified: bool = False


class ItemRecord(BaseModel):
    model_config = ConfigDict(extra="allow")
    record_type: Literal["item"]
    item_slug: str = Field(pattern=SLUG_RE)
    model_slug: str = Field(pattern=SLUG_RE)
    batch_id: str = Field(pattern=r"^batch_[0-9]{2}$")
    color: str = Field(min_length=1)
    color_confirmed: bool = False
    color_family: ColorFamily
    color_description: str = Field(min_length=5)
    quantity: int = Field(ge=0)
    inventory_status: InventoryStatus
    hook_mods: list[str] = []
    condition_notes: Optional[str] = None
    measured_length_in: Optional[float] = None
    color_guidance: Optional[ColorGuidance] = None
    storage_location: Optional[str] = None
    purchase: Optional[dict] = None
    upc: Optional[str] = None
    confidence_bait: bool = False
    id_confidence: Confidence
    needs_human_review: bool
    review_reasons: list[str] = []
    images: Optional[Images] = None
    provenance: Provenance

    @model_validator(mode="after")
    def _rules(self) -> "ItemRecord":
        p = self.provenance
        flat = [x for g in p.photo_groups for x in g]
        if self.quantity != len(p.photo_groups):
            raise ValueError(f"quantity {self.quantity} != len(photo_groups) {len(p.photo_groups)}")
        if Counter(flat) != Counter(p.source_photos):
            raise ValueError("source_photos != flatten(photo_groups)")
        dup = [k for k, n in Counter(flat).items() if n > 1]
        if dup:
            raise ValueError(f"photo appears twice in one item: {dup}")
        if self.needs_human_review != (self.id_confidence != "high"):
            raise ValueError("needs_human_review must equal (id_confidence != 'high')")
        if self.id_confidence == "high":
            if not self.color_confirmed:
                raise ValueError("high confidence requires color_confirmed=true")
            if not URL_RE.search(p.identification_evidence):
                raise ValueError("high confidence requires a cited http(s) color source in identification_evidence")
        if not self.color_confirmed and not self.color.lower().startswith("unconfirmed"):
            raise ValueError("color_confirmed=false but color does not start with 'Unconfirmed'")
        if self.measured_length_in is not None:
            raise ValueError("measured_length_in must be null (D6c: auto-measure unreliable)")
        if not (self.item_slug.startswith(self.model_slug + "-") or self.item_slug.startswith("unidentified-")):
            raise ValueError(f"item_slug does not start with model_slug '{self.model_slug}-'")
        return self


# --------------------------------------------------------------------------- helpers
def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def spec_leaks(obj: Any, prefix: str = "") -> list[str]:
    """Recursively find spec-like keys outside identification_evidence text."""
    found = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SPEC_KEYS:
                found.append(prefix + k)
            found += spec_leaks(v, prefix + k + ".")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            found += spec_leaks(v, f"{prefix}{i}.")
    return found


def leaf_type(leaf_slug: str) -> str:
    parts = leaf_slug.split("__")
    return parts[1] if len(parts) > 1 else ""


def merge_group(slug: str, recs: list[tuple[str, dict]]) -> tuple[dict, list[str]]:
    """Merge records (leaf, record) sharing one item_slug. Returns merged record + notes."""
    notes: list[str] = []
    recs = sorted(recs, key=lambda t: t[0])
    base = json.loads(json.dumps(recs[0][1]))  # deep copy
    groups: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()
    reasons: list[str] = []
    hook_mods: list[str] = []
    conf = base["id_confidence"]
    leaves, priors, discrepancies, evidence = [], [], [], []
    for leaf, r in recs:
        prov = r["provenance"]
        leaves.append(leaf)
        priors.append(prov.get("folder_prior"))
        if prov.get("folder_discrepancy"):
            discrepancies.append(f"[{leaf}] {prov['folder_discrepancy']}")
        evidence.append(f"[{leaf}] {prov['identification_evidence']}")
        for g in prov["photo_groups"]:
            t = tuple(g)
            if t not in seen:
                seen.add(t)
                groups.append(list(g))
        for x in r.get("review_reasons", []):
            if x not in reasons:
                reasons.append(x)
        for x in r.get("hook_mods", []):
            if x not in hook_mods:
                hook_mods.append(x)
        if CONF_RANK[r["id_confidence"]] < CONF_RANK[conf]:
            conf = r["id_confidence"]
        for fld in ("color", "color_family", "color_description", "model_slug", "color_confirmed"):
            if r.get(fld) != base.get(fld):
                notes.append(f"{slug}: field '{fld}' differs in {leaf} (kept value from {recs[0][0]})")
    base["provenance"]["photo_groups"] = groups
    base["provenance"]["source_photos"] = [x for g in groups for x in g]
    base["quantity"] = len(groups)
    base["id_confidence"] = conf
    base["needs_human_review"] = conf != "high"
    if len(recs) > 1:
        base["review_reasons"] = reasons
        base["hook_mods"] = hook_mods
        base["provenance"]["identification_evidence"] = "\n".join(evidence)
        base["provenance"]["folder_discrepancy"] = "\n".join(discrepancies) or None
        conds = [r.get("condition_notes") for _, r in recs if r.get("condition_notes")]
        base["condition_notes"] = " | ".join(dict.fromkeys(conds)) or base.get("condition_notes")
    base["provenance"]["source_leaves"] = leaves
    base["provenance"]["folder_priors"] = priors
    return base, notes


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description="Validate + merge vision item records.")
    ap.add_argument("--scope", default="crank-bait",
                    help="comma list of raw folder types for coverage (crank-bait,ratte-trap,top-water,jerkbait) or 'all'")
    args = ap.parse_args()

    manifest = [r for r in load_json(MANIFEST) if not r.get("excluded")]
    scope = None if args.scope == "all" else set(args.scope.split(","))
    in_scope = [r for r in manifest if scope is None or r["folder_prior"]["type_raw"] in scope]
    expected: dict[str, set[str]] = defaultdict(set)
    for r in in_scope:
        expected[r["leaf_slug"]].add(r["photo_id"])
    photo_leaf = {r["photo_id"]: r["leaf_slug"] for r in manifest}

    errors: list[dict] = []
    warnings: list[dict] = []

    # ---- 1. validate staging
    valid: dict[str, list[tuple[str, dict]]] = defaultdict(list)
    staging_files = sorted(STAGING.glob("*/*.json")) if STAGING.exists() else []
    conf_by_leaf: dict[str, Counter] = defaultdict(Counter)
    n_valid = 0
    for f in staging_files:
        leaf = f.parent.name
        try:
            raw = load_json(f)
        except Exception as e:  # noqa: BLE001
            errors.append({"file": str(f), "error": f"json parse: {e}"})
            continue
        leaks = spec_leaks({k: v for k, v in raw.items() if k != "provenance"})
        if leaks:
            errors.append({"file": str(f), "error": f"spec fields leaked into item: {leaks}"})
        try:
            rec = ItemRecord.model_validate(raw)
        except ValidationError as e:
            msgs = "; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors())
            errors.append({"file": str(f), "error": msgs})
            continue
        if f.stem != rec.item_slug:
            errors.append({"file": str(f), "error": f"file name != item_slug '{rec.item_slug}'"})
            continue
        extra = sorted(set(raw) - set(ItemRecord.model_fields))
        if extra:
            warnings.append({"file": str(f), "warning": f"unknown top-level keys {extra}"})
        for p in rec.provenance.source_photos:
            if photo_leaf.get(p) != leaf:
                errors.append({"file": str(f), "error": f"{p} is not a manifest photo of leaf {leaf}"})
        valid[rec.item_slug].append((leaf, raw))
        conf_by_leaf[leaf][rec.id_confidence] += 1
        n_valid += 1

    # ---- 2. merge into data/items (rebuild)
    # Phase-2 carry-over: enrichments live only in data/items, so snapshot them before the rebuild.
    carry = {}
    if ITEMS.exists():
        for _f in ITEMS.glob("*.json"):
            try:
                _d = json.loads(_f.read_text(encoding="utf-8"))
            except Exception:
                continue
            if _d.get("depth") or _d.get("similar") or (_d.get("images") or {}).get("official") or (_d.get("provenance") or {}).get("color_match"):
                carry[_d["item_slug"]] = _d
    if ITEMS.exists():
        shutil.rmtree(ITEMS)
    ITEMS.mkdir(parents=True)
    merges, merge_notes = [], []
    merged_conf = Counter()
    photo_to_item_from_items: dict[str, list[str]] = defaultdict(list)
    total_qty = 0
    for slug, recs in sorted(valid.items()):
        merged, notes = merge_group(slug, recs)
        merge_notes += notes
        if len(recs) > 1:
            merges.append({"item_slug": slug, "leaves": [l for l, _ in recs], "quantity": merged["quantity"]})
        try:
            ItemRecord.model_validate(merged)
        except ValidationError as e:
            errors.append({"file": f"merged:{slug}", "error": str(e.errors()[:3])})
        old = carry.get(slug)
        if old:
            if old.get("depth"):
                merged["depth"] = old["depth"]
            if old.get("similar"):
                merged["similar"] = old["similar"]
            for _k in ("official", "official_source_url", "official_verified"):
                if (old.get("images") or {}).get(_k) not in (None, False):
                    merged.setdefault("images", {})[_k] = old["images"][_k]
            if (old.get("provenance") or {}).get("color_match"):
                for k in ("color", "color_confirmed", "review_reasons", "color_description"):
                    merged[k] = old[k]
                merged.setdefault("provenance", {})["color_match"] = old["provenance"]["color_match"]
        (ITEMS / f"{slug}.json").write_text(json.dumps(merged, indent=2, ensure_ascii=False), encoding="utf-8")
        merged_conf[merged["id_confidence"]] += 1
        total_qty += merged["quantity"]
        for p in merged["provenance"]["source_photos"]:
            photo_to_item_from_items[p].append(slug)

    # ---- 3. coverage
    vision_assign: dict[str, list[tuple[str, str]]] = defaultdict(list)  # photo -> [(leaf, slug)]
    vision_files = sorted(VISION.glob("*.json")) if VISION.exists() else []
    for vf in vision_files:
        try:
            v = load_json(vf)
        except Exception as e:  # noqa: BLE001
            errors.append({"file": str(vf), "error": f"json parse: {e}"})
            continue
        for pid, slug in (v.get("assignments") or {}).items():
            vision_assign[pid].append((vf.stem, slug))
        if v.get("leaf") and v["leaf"] != vf.stem:
            warnings.append({"file": str(vf), "warning": f"'leaf' field {v['leaf']} != file stem"})

    exp_all = set().union(*expected.values()) if expected else set()
    missing_vision = sorted(p for p in exp_all if p not in vision_assign)
    dup_vision = sorted(p for p, a in vision_assign.items() if len(a) > 1)
    missing_items = sorted(p for p in exp_all if p not in photo_to_item_from_items)
    dup_items = sorted(p for p, s in photo_to_item_from_items.items() if len(s) > 1)
    disagree = sorted(p for p in exp_all
                      if len(vision_assign.get(p, [])) == 1 and len(photo_to_item_from_items.get(p, [])) == 1
                      and vision_assign[p][0][1] != photo_to_item_from_items[p][0])
    wrong_leaf = sorted(p for p, a in vision_assign.items() if any(photo_leaf.get(p) != lf for lf, _ in a))
    unknown = sorted(p for p in vision_assign if p not in photo_leaf)
    leaves_no_vision = sorted(l for l in expected if not (VISION / f"{l}.json").exists())
    covered = sum(1 for p in exp_all if len(vision_assign.get(p, [])) == 1
                  and len(photo_to_item_from_items.get(p, [])) == 1 and p not in disagree)
    for kind, lst in (("missing_in_vision", missing_vision), ("duplicate_in_vision", dup_vision),
                      ("missing_in_items", missing_items), ("duplicate_in_items", dup_items),
                      ("vision_item_disagree", disagree), ("vision_wrong_leaf", wrong_leaf),
                      ("unknown_photo_ids", unknown)):
        if lst:
            errors.append({"coverage": kind, "photos": lst})

    per_leaf = {}
    for leaf in sorted(expected):
        exp = expected[leaf]
        items_here = sorted({s for s, recs in valid.items() for l, _ in recs if l == leaf})
        lures = sum(len(r["provenance"]["photo_groups"]) for s, recs in valid.items() for l, r in recs if l == leaf)
        per_leaf[leaf] = {
            "photos": len(exp),
            "assigned": sum(1 for p in exp if p in vision_assign),
            "physical_lures": lures,
            "items": len(items_here),
            "confidence": dict(conf_by_leaf.get(leaf, {})),
            "has_vision_file": leaf not in leaves_no_vision,
        }

    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "scope": args.scope,
        "staging_files": len(staging_files),
        "staging_valid": n_valid,
        "merged_items": len(valid),
        "merged_quantity": total_qty,
        "merged_confidence": dict(merged_conf),
        "coverage": {
            "expected_photos": len(exp_all),
            "covered_exactly_once": covered,
            "pct": round(100.0 * covered / len(exp_all), 2) if exp_all else 0.0,
            "missing_in_vision": missing_vision,
            "duplicate_in_vision": dup_vision,
            "missing_in_items": missing_items,
            "duplicate_in_items": dup_items,
            "vision_item_disagree": disagree,
            "leaves_without_vision_file": leaves_no_vision,
        },
        "cross_leaf_merges": merges,
        "merge_notes": merge_notes,
        "per_leaf": per_leaf,
        "errors": errors,
        "warnings": warnings,
    }
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    # ---- ASCII summary
    print("=" * 78)
    print(f"02_merge_items  scope={args.scope}")
    print(f"staging files: {len(staging_files)}  valid: {n_valid}  merged items: {len(valid)}  "
          f"physical lures: {total_qty}")
    print(f"confidence (merged): high={merged_conf['high']} medium={merged_conf['medium']} low={merged_conf['low']}")
    print(f"coverage: {covered}/{len(exp_all)} ({report['coverage']['pct']}%)  "
          f"missing_vision={len(missing_vision)} dup_vision={len(dup_vision)} "
          f"missing_items={len(missing_items)} dup_items={len(dup_items)} disagree={len(disagree)}")
    print(f"cross-leaf merges: {len(merges)}   leaves without vision file: {len(leaves_no_vision)}")
    print("-" * 78)
    print(f"{'leaf':52} {'pho':>4} {'asg':>4} {'lure':>4} {'item':>4}  h/m/l")
    for leaf, d in per_leaf.items():
        c = d["confidence"]
        name = leaf.replace("hardbait-lures__", "")[:52]
        print(f"{name:52} {d['photos']:>4} {d['assigned']:>4} {d['physical_lures']:>4} {d['items']:>4}  "
              f"{c.get('high', 0)}/{c.get('medium', 0)}/{c.get('low', 0)}")
    print("-" * 78)
    print(f"errors: {len(errors)}  warnings: {len(warnings)}  -> {REPORT}")
    for e in errors[:25]:
        print("  ERR", json.dumps(e, ensure_ascii=True)[:300])
    if len(errors) > 25:
        print(f"  ... {len(errors) - 25} more in merge_report.json")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
