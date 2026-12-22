---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Technique to baits
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_tb_technique: football-jig
---
# Technique to baits

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-which-technique|Which technique now]], [[dashboard-tie-on|What should I tie on]].

> [!info] How this works
> Pick a technique to see the photographed baits in the vault that fit it by category. If none are listed, the baits for that technique are owned but not yet inventoried: it is a to-do, not a gap.

```meta-bind
INPUT[select(option(football-jig, Football Jig), option(hack-attack-heavy-jig, Hack Attack / Heavy Flipping Jig), option(flipping, Flipping), option(pitching, Pitching), option(punching, Punching), option(swim-jig, Swim Jig), option(finesse-jig, Finesse / Casting Jig), option(bladed-jig, Bladed Jig  ChatterBait ), option(jig-trailers, Jig Trailer Pairing), option(texas-rig, Texas Rig), option(weightless-texas-rig, Weightless Texas Rig / Texposed), option(carolina-rig, Carolina Rig), option(wacky-rig, Wacky Rig), option(neko-rig, Neko Rig), option(ned-rig, Ned Rig), option(shaky-head, Shaky Head), option(drop-shot, Drop Shot), option(split-shot-rig, Split Shot / Mid-Strolling), option(senko-dead-sticking, Senko Dead-Sticking), option(stickworm-skipping, Stickworm Skipping Under Docks), option(lizards, Lizards), option(craw-baits, Craw / Crawdad Baits), option(creature-baits, Creature Baits), option(grubs, Grubs / Curly-Tails), option(tubes, Tube Baits), option(beaver-style-baits, Beaver-Style Baits), option(soft-bait-colors, Soft Plastic Color Selection), option(weightless-fluke, Weightless Fluke / Super Fluke), option(paddle-tail-jig-head, Paddle-Tail on a Jig Head), option(paddle-tail-ewg, Paddle-Tail on an EWG / Belly Weight Hook), option(slow-sink-shad, Slow-Sink Shad  Suicide Shad Style ), option(glide-baits, Glide Baits), option(hard-body-swimbaits, Hard-Body Swimbaits), option(hollow-belly-swimbaits, Hollow-Belly Swimbaits), option(squarebill-crankbait, Squarebill Crankbait), option(shallow-crankbait, Shallow Crankbait), option(mid-depth-crankbait, Mid-Depth Crankbait), option(deep-diving-crankbait, Deep-Diving Crankbait), option(lipless-crankbait, Lipless Crankbait / Rattle Trap), option(suspending-jerkbait, Suspending Jerkbait), option(jerkbait-cadence, Twitch-and-Pause Cadence), option(walking-dog, Walking the Dog), option(popper, Popper), option(chugger, Chugger), option(prop-bait, Prop Bait / Wopper Plopper), option(buzzing-topwater, Buzzing Topwater  Pop-R Style ), option(floating-minnow-twitch, Floating Minnow Twitching), option(stickbait-slow-sink, Slow-Sink Stickbait), option(spinnerbait, Spinnerbait  Slow-Roll and Burn ), option(buzzbait, Buzzbait), option(hollow-body-frog, Hollow-Body Frog  Mat Fishing ), option(popping-frog, Popping Frog), option(toad-walking-frog, Toad / Walking Frog), option(wire-bait-trailers, Spinnerbait / Buzzbait Trailers), title(Technique)):filter_tb_technique]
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
