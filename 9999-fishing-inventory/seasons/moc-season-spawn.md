---
type: moc
tags:
- moc
- fishing
- fishing/season
- fishing/region/north-florida
aliases:
- Spawn playbook (North Florida)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
link-related:
- '[[guide-north-florida-water-types]]'
- '[[guide-pick-a-bait]]'
---
# Spawn playbook: North Florida

> [!abstract] How to read this
> Sourced regional notes first, then what my own box offers for this phase. Phases follow water temperature and fish behavior, not calendar months.

<!-- VISUALS-START -->
## Visual summary

### Where this sits in the year

```text
pre-spawn  →  [SPAWN]  →  post-spawn
  →  summer  →  fall  →  winter
```

### Techniques listed for this phase, by family

```chart
type: bar
labels: ["creature-craw-small-baits", "hard-baits", "worm-rigs", "swimbaits-flukes", "jigs-heavy-cover", "wire-baits-frogs"]
series:
  - title: "Techniques"
    data: [6, 6, 5, 4, 3, 3]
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

- FWC lists largemouth feeding range 65-80F and spawning range 62-75F (feeding temps are preferred ranges, wide variation). ([source](https://myfwc.com/fishing/freshwater/fishing-tips/temperatures/), agency)
  > [!quote]- Source wording
  > Please note that feeding temperatures only refer to preferred ranges and are subject to wide variations.
- On the St. Johns, spawning typically starts mid-February; bass begin the cycle once water passes 60F. ([source](https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics), pro/angler article)
  > [!quote]- Source wording
  > Mid-February typically marks the start of the spawning season for largemouth bass on the St Johns.
- Spawn begins once water temps push past 60F (St. Johns). ([source](https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics), pro/angler article)
  > [!quote]- Source wording
  > Typically, largemouth bass begin their spawning cycle once water temperatures push past that critical 60°F threshold.
- Northern shorelines protected from north wind/fronts are prime spawning areas. ([source](https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics), pro/angler article)
  > [!quote]- Source wording
  > The best areas have protection from north winds and cold fronts,
- Pro Kreiger: north of Orlando the timeline runs Jan-May; Florida Jan-April often bed fish. ([source](https://www.bassmaster.com/how-to/news/the-ups-and-downs-of-floridas-early-spawns/), pro/angler article)
  > [!quote]- Source wording
  > Most of the time, if you fish in Florida from January to the end of April, you're going to be catching fish off the bed.
- St. Johns guide-style report: bass move to 1-4 ft and nest once water warms into high 60s. ([source](https://www.aa-fishing.com/fl/st-johns-river-fishing-report.html), guide site)
  > [!quote]- Source wording
  > Once water warms into the high 60's, they will move into 1 to 4 feet of water, and create nests.

## From my box (models whose recorded tactics list this phase)

**Crankbaits**

- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - depth mode unknown; fit tannic/stained/clear: good/good/good
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - depth mode fixed-dive; fit tannic/stained/clear: strong/good/good
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good

**Topwater Baits**

- [[megabass-pop-x|Megabass Pop-X 2.5]] x3 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[rebel-pop-r|Rebel Pop-R (P60) 2.5]] x9 - depth mode surface; fit tannic/stained/clear: strong/good/good
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 - depth mode surface; fit tannic/stained/clear: strong/good/good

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
- [[moc-season-post-spawn|Post-spawn]]
- [[moc-season-summer|Summer]]
- [[moc-season-fall|Fall]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
