---
type: moc
tags:
- moc
- fishing
- fishing/season
- fishing/region/north-florida
aliases:
- Winter playbook (North Florida)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
link-related:
- '[[guide-north-florida-water-types]]'
- '[[guide-pick-a-bait]]'
---
# Winter playbook: North Florida

> [!abstract] How to read this
> Sourced regional notes first, then what my own box offers for this phase. Phases follow water temperature and fish behavior, not calendar months.

<!-- VISUALS-START -->
## Visual summary

### Where this sits in the year

```text
pre-spawn  →  spawn  →  post-spawn
  →  summer  →  fall  →  [WINTER]
```

### Techniques listed for this phase, by family

```chart
type: bar
labels: ["jigs-heavy-cover", "worm-rigs", "hard-baits", "creature-craw-small-baits", "swimbaits-flukes", "wire-baits-frogs"]
series:
  - title: "Techniques"
    data: [7, 7, 6, 3, 1, 1]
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

- Winter: bass isolate slightly deeper around cover, flats, points, creek channels (roughly 8-15 ft per summary). ([source](https://www.aa-fishing.com/fl/st-johns-river-fishing-report.html), guide site)
  > [!quote]- Source wording
  > Winter will isolate them slightly deeper around cover on, flats, points and creek channels.
- FWC lower St. Johns advice: fish deep in colder water for bass. ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes), agency)
  > [!quote]- Source wording
  > Fish deep in colder waters for bass and panfish.
- Fronts affect North Florida bass more than South but don't last as long. ([source](https://www.bassmaster.com/how-to/news/the-ups-and-downs-of-floridas-early-spawns/), pro/angler article)
  > [!quote]- Source wording
  > It affects the fish more in Northern Florida, but the cold front doesn't last nearly as long.
- Fronts drop air temp far more than water temp. ([source](https://www.gameandfishmag.com/editorial/how-to-battle-late-fall-cold-fronts-for-big-chill-bass/386281), pro/angler article)
  > [!quote]- Source wording
  > These fronts often drop air temperatures 20 or 30 degrees, and water temps fall with them—though not as drastically.
- St. Johns cold-front mornings: slower bite; guide advice to slow down. ([source](https://bassonline.com/bass-fishing-cold-front-st-johns-river/), guide site)
  > [!quote]- Source wording
  > On cold-front mornings, Capt. Steve Niemoeller found the bass bite noticeably slower until conditions improved.
- Cold water at the St. Johns Elite event: bass wanted baits moving slowly; cold limited bedding bite. ([source](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river), pro/angler article)
  > [!quote]- Source wording
  > In that cold water, they just wanted that bait moving slowly.

## From my box (models whose recorded tactics list this phase)

**Crankbaits**

- [[6th-sense-cloud-9-c15|6th Sense Cloud 9 C15]] x2 - depth mode fixed-dive; fit tannic/stained/clear: good/good/good
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - depth mode fixed-dive; fit tannic/stained/clear: strong/good/good

**Jerkbaits**

- [[lucky-craft-pointer|Lucky Craft Pointer (SP / Deep Diver)]] x17 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong
- [[megabass-vision-110|Megabass Ito Vision 110]] x3 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong
- [[megabass-vision-110-fx-tour-premium|Megabass Ito Vision 110 FX Tour Premium]] x1 - depth mode suspending-fixed; fit tannic/stained/clear: situational/good/strong

**Lipless Crankbaits**

- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 - depth mode variable-countdown; fit tannic/stained/clear: good/good/good
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good
- [[lucky-craft-lv-500|Lucky Craft LV-500 Max]] x8 - depth mode variable-countdown; fit tannic/stained/clear: strong/good/good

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
- [[moc-season-pre-spawn|Pre-spawn]]
- [[moc-season-spawn|Spawn]]
- [[moc-season-post-spawn|Post-spawn]]
- [[moc-season-summer|Summer]]
- [[moc-season-fall|Fall]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
