#!/usr/bin/env python3
"""28_build_taxonomy.py - Phase 4 P4-1: write data/techniques/_taxonomy.json (families + 54 planned techniques)
and a stub record data/techniques/<slug>.json for each technique that has none (never overwrites).
Stubs carry status 'planned' and NO claims; research (P4-3) fills them. ASCII-only prints."""
import json
from pathlib import Path

W = Path(r"D:\01-projects\fishing-inventory\pipeline\data\techniques")
FLAG = "flagship"

FAMILIES = {
    "jigs-heavy-cover": ("Jigs and Heavy Cover", "jig", ["jig", "chatterbait", "soft-plastic"]),
    "worm-rigs": ("Worm Rigs", "soft-plastic", ["soft-plastic"]),
    "creature-craw-small-baits": ("Creature, Craw and Small Baits", "soft-plastic", ["soft-plastic", "jig"]),
    "swimbaits-flukes": ("Swimbaits and Flukes", "swimbait", ["swimbait", "soft-plastic"]),
    "hard-baits": ("Hard Baits", "crankbait", ["crankbait", "lipless-crankbait", "jerkbait", "topwater"]),
    "wire-baits-frogs": ("Wire Baits and Frogs", "spinnerbait", ["spinnerbait", "buzzbait", "frog"]),
}

# slug, name, family, model_categories (vault categories the technique is fished with), bait_classes, flagship
T = [
 # --- jigs-heavy-cover (9)
 ("football-jig", "Football Jig", "jigs-heavy-cover", ["jig"], ["football-jig", "craw-trailer"], True),
 ("hack-attack-heavy-jig", "Hack Attack / Heavy Flipping Jig", "jigs-heavy-cover", ["jig"], ["flipping-jig"], False),
 ("flipping", "Flipping", "jigs-heavy-cover", ["jig", "soft-plastic"], ["flipping-jig", "creature-bait"], False),
 ("pitching", "Pitching", "jigs-heavy-cover", ["jig", "soft-plastic"], ["flipping-jig", "creature-bait"], False),
 ("punching", "Punching", "jigs-heavy-cover", ["soft-plastic"], ["creature-bait", "punch-weight"], False),
 ("swim-jig", "Swim Jig", "jigs-heavy-cover", ["jig"], ["swim-jig", "paddle-tail-trailer"], True),
 ("finesse-jig", "Finesse / Casting Jig", "jigs-heavy-cover", ["jig"], ["finesse-jig"], False),
 ("bladed-jig", "Bladed Jig (ChatterBait)", "jigs-heavy-cover", ["chatterbait"], ["bladed-jig", "swimbait-trailer"], False),
 ("jig-trailers", "Jig Trailer Pairing", "jigs-heavy-cover", ["jig", "chatterbait", "soft-plastic"], ["craw-trailer", "paddle-tail-trailer"], False),
 # --- worm-rigs (11)
 ("texas-rig", "Texas Rig", "worm-rigs", ["soft-plastic"], ["plastic-worm", "bullet-weight"], True),
 ("weightless-texas-rig", "Weightless Texas Rig / Texposed", "worm-rigs", ["soft-plastic"], ["stick-worm", "plastic-worm"], False),
 ("carolina-rig", "Carolina Rig", "worm-rigs", ["soft-plastic"], ["lizard", "plastic-worm", "creature-bait"], True),
 ("wacky-rig", "Wacky Rig", "worm-rigs", ["soft-plastic"], ["stick-worm"], False),
 ("neko-rig", "Neko Rig", "worm-rigs", ["soft-plastic"], ["stick-worm"], False),
 ("ned-rig", "Ned Rig", "worm-rigs", ["soft-plastic"], ["ned-bait", "mushroom-jig-head"], True),
 ("shaky-head", "Shaky Head", "worm-rigs", ["soft-plastic"], ["plastic-worm", "shaky-jig-head"], True),
 ("drop-shot", "Drop Shot", "worm-rigs", ["soft-plastic"], ["finesse-worm", "drop-shot-weight"], True),
 ("split-shot-rig", "Split Shot / Mid-Strolling", "worm-rigs", ["soft-plastic"], ["finesse-worm"], False),
 ("senko-dead-sticking", "Senko Dead-Sticking", "worm-rigs", ["soft-plastic"], ["stick-worm"], False),
 ("stickworm-skipping", "Stickworm Skipping Under Docks", "worm-rigs", ["soft-plastic"], ["stick-worm"], False),
 # --- creature-craw-small-baits (7)
 ("lizards", "Lizards", "creature-craw-small-baits", ["soft-plastic"], ["lizard"], False),
 ("craw-baits", "Craw / Crawdad Baits", "creature-craw-small-baits", ["soft-plastic"], ["craw-bait"], False),
 ("creature-baits", "Creature Baits", "creature-craw-small-baits", ["soft-plastic"], ["creature-bait"], False),
 ("grubs", "Grubs / Curly-Tails", "creature-craw-small-baits", ["soft-plastic"], ["grub"], False),
 ("tubes", "Tube Baits", "creature-craw-small-baits", ["soft-plastic"], ["tube"], False),
 ("beaver-style-baits", "Beaver-Style Baits", "creature-craw-small-baits", ["soft-plastic"], ["creature-bait"], False),
 ("soft-bait-colors", "Soft Plastic Color Selection", "creature-craw-small-baits", ["soft-plastic"], ["plastic-worm", "creature-bait", "craw-bait"], False),
 # --- swimbaits-flukes (7)
 ("weightless-fluke", "Weightless Fluke / Super Fluke", "swimbaits-flukes", ["swimbait", "soft-plastic"], ["soft-jerkbait"], False),
 ("paddle-tail-jig-head", "Paddle-Tail on a Jig Head", "swimbaits-flukes", ["swimbait"], ["paddle-tail-swimbait", "swimbait-jig-head"], False),
 ("paddle-tail-ewg", "Paddle-Tail on an EWG / Belly Weight Hook", "swimbaits-flukes", ["swimbait"], ["paddle-tail-swimbait", "ewg-hook"], False),
 ("slow-sink-shad", "Slow-Sink Shad (Suicide Shad Style)", "swimbaits-flukes", ["swimbait", "soft-plastic"], ["slow-sink-shad"], False),
 ("glide-baits", "Glide Baits", "swimbaits-flukes", ["swimbait"], ["glide-bait"], False),
 ("hard-body-swimbaits", "Hard-Body Swimbaits", "swimbaits-flukes", ["swimbait"], ["hard-swimbait"], False),
 ("hollow-belly-swimbaits", "Hollow-Belly Swimbaits", "swimbaits-flukes", ["swimbait"], ["hollow-belly-swimbait"], False),
 # --- hard-baits (14)
 ("squarebill-crankbait", "Squarebill Crankbait", "hard-baits", ["crankbait"], ["squarebill"], True),
 ("shallow-crankbait", "Shallow Crankbait", "hard-baits", ["crankbait"], ["shallow-crankbait"], False),
 ("mid-depth-crankbait", "Mid-Depth Crankbait", "hard-baits", ["crankbait"], ["medium-diver"], False),
 ("deep-diving-crankbait", "Deep-Diving Crankbait", "hard-baits", ["crankbait"], ["deep-diver"], False),
 ("lipless-crankbait", "Lipless Crankbait / Rattle Trap", "hard-baits", ["lipless-crankbait"], ["lipless"], True),
 ("suspending-jerkbait", "Suspending Jerkbait", "hard-baits", ["jerkbait"], ["suspending-jerkbait"], True),
 ("jerkbait-cadence", "Twitch-and-Pause Cadence", "hard-baits", ["jerkbait"], ["suspending-jerkbait", "floating-jerkbait"], False),
 ("walking-dog", "Walking the Dog", "hard-baits", ["topwater"], ["walking-bait"], False),
 ("popper", "Popper", "hard-baits", ["topwater"], ["popper"], False),
 ("chugger", "Chugger", "hard-baits", ["topwater"], ["chugger"], False),
 ("prop-bait", "Prop Bait / Wopper Plopper", "hard-baits", ["topwater"], ["prop-bait", "plopper"], False),
 ("buzzing-topwater", "Buzzing Topwater (Pop-R Style)", "hard-baits", ["topwater"], ["popper", "chugger"], False),
 ("floating-minnow-twitch", "Floating Minnow Twitching", "hard-baits", ["jerkbait"], ["floating-jerkbait"], False),
 ("stickbait-slow-sink", "Slow-Sink Stickbait", "hard-baits", ["topwater", "jerkbait"], ["walking-bait"], False),
 # --- wire-baits-frogs (6)
 ("spinnerbait", "Spinnerbait (Slow-Roll and Burn)", "wire-baits-frogs", ["spinnerbait"], ["spinnerbait"], False),
 ("buzzbait", "Buzzbait", "wire-baits-frogs", ["buzzbait"], ["buzzbait"], False),
 ("hollow-body-frog", "Hollow-Body Frog (Mat Fishing)", "wire-baits-frogs", ["frog"], ["hollow-body-frog"], False),
 ("popping-frog", "Popping Frog", "wire-baits-frogs", ["frog"], ["popping-frog"], False),
 ("toad-walking-frog", "Toad / Walking Frog", "wire-baits-frogs", ["frog"], ["walking-frog"], False),
 ("wire-bait-trailers", "Spinnerbait / Buzzbait Trailers", "wire-baits-frogs", ["spinnerbait", "buzzbait"], ["swimbait-trailer"], False),
]

STATE = {"status": "planned", "owned": "yes-class", "inventory_status": "owned-not-photographed"}


def main():
    W.mkdir(parents=True, exist_ok=True)
    tax = {"families": {k: {"name": v[0], "primary_category": v[1], "categories": v[2]} for k, v in FAMILIES.items()},
           "techniques": [{"slug": s, "name": n, "family": f, "model_categories": mc, "bait_classes": bc, "flagship": fl}
                          for s, n, f, mc, bc, fl in T]}
    assert len({t[0] for t in T}) == len(T)
    (W / "_taxonomy.json").write_text(json.dumps(tax, indent=2), encoding="utf8")
    new = 0
    for s, n, f, mc, bc, fl in T:
        p = W / f"{s}.json"
        if p.exists():
            continue
        rec = {"technique_slug": s, "name": n, "family": f, "flagship": fl, "status": "planned",
               "bait_classes": bc, "model_categories": mc, "owned": "yes-class", "inventory_status": "owned-not-photographed",
               "summary": "", "rigging": [], "gear": [], "retrieve": [], "conditions": {}, "cover": [], "forage": [],
               "target_species": [], "mistakes": [], "north_florida": [], "related_techniques": [],
               "sources": [], "images": [], "unfound": [], "ai_depth": None}
        p.write_text(json.dumps(rec, indent=2), encoding="utf8")
        new += 1
    fams = {}
    for t in T:
        fams[t[2]] = fams.get(t[2], 0) + 1
    print("techniques", len(T), "new stubs", new, "flagships", sum(t[5] for t in T), fams)


main()
