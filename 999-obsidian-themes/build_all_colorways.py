#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_all_colorways.py - Generate colorways for every custom + community theme.

Drives ``generate_color_variants_v2`` once per source theme and writes the
results to ``999-obsidian-themes/_generated/`` (cleaned first, so old and new
variants never mix). Install them afterwards with::

    python install_all_themes.py --variants-dir _generated --overwrite

Usage:
    python build_all_colorways.py                    # everything
    python build_all_colorways.py --only Minimal     # one source theme
    python build_all_colorways.py --community-all    # every scheme for community themes too
    python build_all_colorways.py --with-snippets    # also colorway the vault snippets
    python build_all_colorways.py --jobs 8

Custom themes get the full scheme set (hue_tolerance 180: every chromatic
colour rotates). Community themes are multi-hue palettes, so only the dominant
accent family (+/- ``tolerance`` degrees) rotates and syntax/semantic colours
stay put; they get a curated scheme subset unless ``--community-all``.
"""
from __future__ import annotations

import argparse
import json
import logging
import shutil
import sys
from pathlib import Path

import generate_color_variants_v2 as g

HERE = Path(__file__).resolve().parent
VAULT = HERE.parent
OUTPUT_REL = "999-obsidian-themes/_generated"

CUSTOM = [
    "V4D3R Cinder", "V4D3R Crimson", "V4D3R Forge",
    "V4D3R Reactor", "V4D3R Sanguine", "pur3v4d3r-imperial",
]
# name -> overrides (source_hue pinned where auto-detection picks a non-accent hue)
COMMUNITY: dict[str, dict] = {
    "AnuPpuccin": {"accent_override": {"var": "--ctp-accent", "format": "rgb-triplet"}},
    "Dracula for Obsidian": {"source_hue": 65.0},   # accent is orange #ffb86c
    "ITS Theme": {},
    "Minimal": {"source_hue": 255.0},               # default accent hsl(212,100%,50%)
    "Obsidianite": {},
    "Prism": {},
    "Sanctum": {},
}
COMMUNITY_TOLERANCE = 50.0
COMMUNITY_SUBSET = [
    "crimson", "amber", "emerald", "teal", "blue", "purple",
    "rose", "neon-cyan", "synthwave", "pastel-lavender",
]


def build_cfg(theme: str, community: bool, with_snippets: bool, overrides: dict) -> dict:
    base = json.loads((HERE / "_cfg_forge.json").read_text(encoding="utf-8"))
    base["vault_root"] = str(VAULT)
    base["theme_source"] = f".obsidian/themes/{theme}"
    base["output_dir"] = OUTPUT_REL
    base["snippets_source"] = (
        ".obsidian/snippets" if with_snippets and not community else ".obsidian/_no-snippets"
    )
    base["source_hue"] = overrides.get("source_hue")
    if overrides.get("accent_override"):
        base["accent_override"] = overrides["accent_override"]
    if community:
        base["hue_tolerance"] = COMMUNITY_TOLERANCE
        base["source_hue_method"] = "mode"
    return base


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", action="append", help="source theme name (repeatable)")
    ap.add_argument("--community-all", action="store_true")
    ap.add_argument("--with-snippets", action="store_true")
    ap.add_argument("--keep", action="store_true", help="do not wipe _generated first")
    ap.add_argument("--jobs", "-j", type=int, default=8)
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(message)s")

    out = VAULT / OUTPUT_REL
    if not args.keep and out.exists() and not args.only:
        shutil.rmtree(out)

    plan = [(t, False, {}) for t in CUSTOM] + [(t, True, o) for t, o in COMMUNITY.items()]
    if args.only:
        plan = [p for p in plan if p[0] in args.only]

    failures = 0
    for theme, community, ov in plan:
        cfg = build_cfg(theme, community, args.with_snippets, ov)
        schemes = g.schemes_from_config(cfg)
        if community and not args.community_all:
            schemes = [s for s in schemes if s.slug in COMMUNITY_SUBSET]
        stats = g.generate_variants(schemes, cfg, jobs=args.jobs)
        bad = [s for s in stats if s.errors]
        failures += len(bad)
        n = sum(s.colors_transformed for s in stats)
        print(f"{theme:24s} variants={len(stats):3d} colors_rotated={n:8d} errors={len(bad)}")
        for s in bad:
            print("   ERR", s.scheme, s.errors)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
