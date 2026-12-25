---
type: moc
tags:
- moc
- fishing
- fishing/season
- fishing/region/north-florida
aliases:
- Summer playbook (North Florida)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
link-related:
- '[[guide-north-florida-water-types]]'
- '[[guide-pick-a-bait]]'
---
# Summer playbook: North Florida

> [!abstract] How to read this
> Sourced regional notes first, then what my own box offers for this phase. Phases follow water temperature and fish behavior, not calendar months.

<!-- VISUALS-START -->
## Visual summary

### Where this sits in the year

```text
pre-spawn  →  spawn  →  post-spawn
  →  [SUMMER]  →  fall  →  winter
```

### Techniques listed for this phase, by family

```chart
type: bar
labels: ["worm-rigs", "hard-baits", "jigs-heavy-cover", "creature-craw-small-baits", "wire-baits-frogs", "swimbaits-flukes"]
series:
  - title: "Techniques"
    data: [11, 9, 6, 5, 5, 4]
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

- Summer: bass feed shallow early and late. ([source](https://www.aa-fishing.com/fl/st-johns-river-fishing-report.html), guide site)
  > [!quote]- Source wording
  > Bass are feeding shallow early and late in the day.
- Hot summer: bass hold under mats near deeper water off main channel. ([source](https://bassonline.com/bass-fishing-cold-front-st-johns-river/), guide site)
  > [!quote]- Source wording
  > under mats that sat close to deeper water off the main channel

## From my box (models whose recorded tactics list this phase)

**Crankbaits**

- [[13-fishing-cliff-banger-70|13 Fishing Cliff Banger 70]] x15 - depth mode unknown; fit tannic/stained/clear: good/good/good
- [[6th-sense-cloud-9-c10|6th Sense Cloud 9 C10]] x9 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[6th-sense-cloud-9-c15|6th Sense Cloud 9 C15]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[lucky-craft-lc-1-5-drs|Lucky Craft LC 1.5 DRS]] x1 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[rapala-og-slim-06|Rapala OG Slim 06 (Ott's Garage Slim)]] x10 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]] x3 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-5xd|Strike King Pro Model 5XD]] x1 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[strike-king-6xd|Strike King Pro Model 6XD]] x18 - depth mode fixed-dive; fit tannic/stained/clear: situational/good/good
- [[tactical-bassin-dd-crank-75|Tactical Bassin DD Crank 75]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good

**Lipless Crankbaits**

- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 - depth mode variable-countdown; fit tannic/stained/clear: good/good/good
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[bill-lewis-rat-l-trap|Bill Lewis Rat-L-Trap]] x2 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[strike-king-red-eyed-shad|Strike King Red Eyed Shad]] x21 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[strike-king-red-eyed-shad-2tap|Strike King Red Eyed Shad 2-TAP]] x7 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good

**Topwater Baits**

- [[heddon-zara-spook|Heddon Zara Spook 4.5]] x23 - depth mode surface; fit tannic/stained/clear: strong/good/good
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
- [[moc-season-fall|Fall]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
