---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Sheeler Lake
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Sinkhole lake inside park; no longer open to fishing access (pre-1984 access closed)
counties:
- Clay
claim_count: 7
cover_tags:
- grass-edges
- ledges
- shallow-grass
- submerged-grass
fishable: false
---
# Sheeler Lake

> [!abstract] North Florida water
> 7 cited facts; system: Sinkhole lake inside park; no longer open to fishing access (pre-1984 access closed); counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ SHEELER LAKE                                                 │
├──────────────────────────────────────────────────────────────┤
│ System        Sinkhole lake inside park; no longer open to   │
│               fishing access (pre-1984 access closed)        │
│ County        Clay                                           │
│ Cover         grass-edges, ledges, shallow-grass,            │
│               submerged-grass                                │
│ Cited facts   7                                              │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Sheeler Lake"]
  A --- N0["Pebble Lake"]
```

### Techniques that match this water's cover

```dataviewjs
const cover = Array.from(dv.current().cover_tags || []);
const rows = dv.pages("#fishing/technique").array().map(p => [p, Array.from(p.cover || []).filter(c => cover.includes(c))])
  .filter(r => r[1].length).sort((a, b) => b[1].length - a[1].length).slice(0, 12);
if (!rows.length) dv.paragraph("No cited cover to match.");
else dv.table(["Technique", "Matching cover"], rows.map(r => [r[0].file.link, r[1].join(", ")]));
```
<!-- VISUALS-END -->

## Overview and size

- About 16.5 acres ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sheeler Lake's surface water covers approximately 16.5 acres, whereas Devil's Washbasin has an open water area of about 3 acres.
- Among the oldest lakes in Florida, approaching 23,900 years ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sheeler is one of few known lakes in the state that approach 23,900 years in age (Watts and Stuiver 1980; Fastovich et.al. 2020).
- Several small seepage inputs on the west shore; overflow drains down a channel toward Pebble Lake and the ravine ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > There are also several small seepage inputs on the western shoreline of Sheeler Lake.

## Depth and structure

- Depths 40-80 ft; 72 ft measured in 1936 ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake depths at both Sheeler and Devil's Washbasin can range between 40-80 feet from surface and their obviously blue-colored waters are unmistakably clear with an average water clarity of nearly 20 feet (DRP District 2 files: LAKEWATCH 1991-2022).

## Water color and chemistry

- Blue, very clear water, average clarity near 20 ft; oligotrophic ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sheeler remains the only park lake with oligotrophic conditions (i.e., good water quality) despite its increased trends.

## Vegetation

- Fluctuating zone of emergent vegetation and submersed grasses; narrow littoral zone dropping quickly to deep water ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > A fluctuating zone of emergent vegetation and submersed grasses typically surrounds both lakes and the shoreline littoral zone is narrow transitioning rapidly to deeper water.

## Public access

- Fishing, swimming and scuba were allowed before 1984; access area restored from 1998 (verify current closure on park page) ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Prior to 1984, recreation access to Sheeler was more extensive, allowing scuba diving, swimming and fishing activities.

## Not yet sourced

- Gauge or tide station

## What my box offers here

> [!info] Not matched
> The park plan describes recreation access to this sinkhole lake as closed (verify current status on the park page). No bait list is built for it; it is kept as context for the nearby fishing water.

## Connected and nearby waters

- [[loc-pebble-lake|Pebble Lake]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [mike-roess-gold-head-branch-state-park](https://www.floridastateparks.org/parks-and-trails/mike-roess-gold-head-branch-state-park)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
- [[moc-gold-head-branch-state-park|Mike Roess Gold Head Branch State Park (park hub)]]
