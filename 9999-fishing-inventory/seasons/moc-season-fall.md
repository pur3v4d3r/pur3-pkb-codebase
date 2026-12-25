---
type: moc
tags:
- moc
- fishing
- fishing/season
- fishing/region/north-florida
aliases:
- Fall playbook (North Florida)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
link-related:
- '[[guide-north-florida-water-types]]'
- '[[guide-pick-a-bait]]'
---
# Fall playbook: North Florida

> [!abstract] How to read this
> Sourced regional notes first, then what my own box offers for this phase. Phases follow water temperature and fish behavior, not calendar months.

<!-- VISUALS-START -->
## Visual summary

### Where this sits in the year

```text
pre-spawn  →  spawn  →  post-spawn
  →  summer  →  [FALL]  →  winter
```

### Techniques listed for this phase, by family

```chart
type: bar
labels: ["worm-rigs", "jigs-heavy-cover", "hard-baits", "creature-craw-small-baits", "swimbaits-flukes", "wire-baits-frogs"]
series:
  - title: "Techniques"
    data: [8, 7, 6, 4, 4, 3]
beginAtZero: true
width: 80%
```

```dataviewjs
const phase = dv.current().file.name.replace("moc-season-", "");
const t = dv.pages("#fishing/technique").where(p => Array.from(p.seasons || []).includes(phase));
dv.table(["Technique", "Water", "Depth ft"], t.sort(p => p.family).map(p =>
  [p.file.link, Array.from(p.clarities || []).join(", "), `${p.depth_min_ft ?? "?"}-${p.depth_max_ft ?? "?"}`]));
```
<!-- VISUALS-END -->

## Sourced regional notes

- Fall: bass follow baitfish schools into coves and shallow bays. ([source](https://www.aa-fishing.com/fl/st-johns-river-fishing-report.html), guide site)
  > [!quote]- Source wording
  > As Fall arrives, bass here will follow schools of baitfish into coves and shallow bays.
- Fall fronts: pro Bernie Schultz (Florida) calls early fall fronts positive; fish may need a couple days after an extreme drop; bass go to inflows/flow following shad. ([source](https://www.gameandfishmag.com/editorial/how-to-battle-late-fall-cold-fronts-for-big-chill-bass/386281), pro/angler article)
  > [!quote]- Source wording
  > Those first few cold fronts of fall are positive events.

## From my box (models whose recorded tactics list this phase)

**Crankbaits**

- [[13-fishing-cliff-banger-70|13 Fishing Cliff Banger 70]] x15 - depth mode unknown; fit tannic/stained/clear: good/good/good
- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - depth mode unknown; fit tannic/stained/clear: good/good/good
- [[6th-sense-cloud-9-c10|6th Sense Cloud 9 C10]] x9 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[6th-sense-cloud-9-c15|6th Sense Cloud 9 C15]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - depth mode fixed-dive; fit tannic/stained/clear: strong/good/good
- [[6th-sense-curve-55|6th Sense Curve 55]] x4 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[lucky-craft-lc-1-5-squarebill|Lucky Craft LC 1.5 Silent Squarebill]] x10 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[rapala-og-slim-06|Rapala OG Slim 06 (Ott's Garage Slim)]] x10 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]] x3 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[strike-king-kvd-1-0-squarebill|Strike King KVD 1.0 HC Squarebill (Silent)]] x11 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-kvd-1-5-deep-squarebill|Strike King KVD 1.5 Deep Diver Squarebill]] x20 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-3xd|Strike King Pro Model 3XD]] x28 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-5xd|Strike King Pro Model 5XD]] x1 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-6xd|Strike King Pro Model 6XD]] x18 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[tactical-bassin-dd-crank-75|Tactical Bassin DD Crank 75]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good

**Jerkbaits**

- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/strong
- [[lucky-craft-pointer|Lucky Craft Pointer (SP / Deep Diver)]] x17 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong
- [[megabass-vision-110|Megabass Ito Vision 110]] x3 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong
- [[megabass-vision-110-fx-tour-premium|Megabass Ito Vision 110 FX Tour Premium]] x1 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong

**Lipless Crankbaits**

- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 - depth mode variable-countdown; fit tannic/stained/clear: good/good/good
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[bill-lewis-rat-l-trap|Bill Lewis Rat-L-Trap]] x2 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[lucky-craft-lv-500|Lucky Craft LV-500 Max]] x8 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[strike-king-red-eyed-shad|Strike King Red Eyed Shad]] x21 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[strike-king-red-eyed-shad-2tap|Strike King Red Eyed Shad 2-TAP]] x7 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good

**Topwater Baits**

- [[megabass-dog-x-diamante|Megabass Dog-X Diamante 4-3/4]] x1 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[megabass-pop-x|Megabass Pop-X 2.5]] x3 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[rebel-pop-r|Rebel Pop-R (P60) 2.5]] x9 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[river2sea-whopper-plopper-75|River2Sea Whopper Plopper 75]] x3 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[river2sea-whopper-plopper-90|River2Sea Whopper Plopper 90]] x9 - depth mode surface; fit tannic/stained/clear: strong/good/good

## Where

**Alachua County** (4)
- [[loc-lake-santa-fe|Lake Santa Fe]]
- [[loc-lochloosa-lake|Lochloosa Lake]]
- [[loc-newnans-lake|Newnans Lake]]
- [[loc-orange-lake|Orange Lake]]

**Clay County** (13)
- [[loc-big-lake-johnson|Big Lake Johnson]]
- [[loc-black-creek|Black Creek]]
- [[loc-devil-s-washbasin|Devil's Washbasin]]
- [[loc-doctors-lake|Doctors Lake]]
- [[loc-gold-head-branch|Gold Head Branch]]
- [[loc-kingsley-lake|Kingsley Lake]]
- [[loc-lake-asbury|Lake Asbury]]
- [[loc-little-lake-johnson|Little Lake Johnson]]
- [[loc-nearby-keystone-heights-lakes|Nearby Keystone Heights lakes]]
- [[loc-pebble-lake|Pebble Lake]]
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]]
- [[loc-sheeler-lake|Sheeler Lake]]
- [[moc-gold-head-branch-state-park|Mike Roess Gold Head Branch State Park (park hub)]]

**Duval County** (8)
- [[loc-cedar-river|Cedar River]]
- [[loc-fort-family-regional-park-lake|Fort Family Regional Park lake]]
- [[loc-jax-community-ponds|Jacksonville-area community ponds]]
- [[loc-julington-creek-durbin-creek|Julington Creek / Durbin Creek]]
- [[loc-ortega-river|Ortega River]]
- [[loc-pope-duval-park-ponds|Pope Duval Park ponds]]
- [[loc-st-augustine-road-ponds|St. Augustine Road Ponds]]
- [[loc-trout-river|Trout River]]

**Putnam County** (9)
- [[loc-lake-broward|Lake Broward]]
- [[loc-lake-crescent|Lake Crescent]]
- [[loc-lake-george|Lake George]]
- [[loc-lake-grandin|Lake Grandin]]
- [[loc-lake-ida|Lake Ida]]
- [[loc-lake-stella|Lake Stella]]
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]]
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]]
- [[loc-st-johns-river-at-palatka|St. Johns River at Palatka]]

## See also

- [[moc-region-north-florida|North Florida region]]
- [[moc-season-winter|Winter]]
- [[moc-season-pre-spawn|Pre-spawn]]
- [[moc-season-spawn|Spawn]]
- [[moc-season-post-spawn|Post-spawn]]
- [[moc-season-summer|Summer]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
