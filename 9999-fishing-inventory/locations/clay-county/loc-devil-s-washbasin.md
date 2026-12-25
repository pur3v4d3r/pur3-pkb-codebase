---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Devil's Washbasin
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Small sinkhole lake inside park
counties:
- Clay
claim_count: 5
cover_tags:
- grass-edges
- open-water
- submerged-grass
fishable: false
---
# Devil's Washbasin

> [!abstract] North Florida water
> 5 cited facts; system: Small sinkhole lake inside park; counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ DEVIL'S WASHBASIN                                            │
├──────────────────────────────────────────────────────────────┤
│ System        Small sinkhole lake inside park                │
│ County        Clay                                           │
│ Cover         grass-edges, open-water, submerged-grass       │
│ Cited facts   5                                              │
└──────────────────────────────────────────────────────────────┘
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

- About 3 acres open water ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sheeler Lake's surface water covers approximately 16.5 acres, whereas Devil's Washbasin has an open water area of about 3 acres.
- Renamed Deer Lake in CCC era ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Devil's Washbasin was renamed Deer Lake during the CCC period.

## Depth and structure

- About 60 ft deep when measured in 1936 ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > At that time, Deer Lake was about 60 feet deep with a water level of 165.2 feet above MSL (USDI, NPS 1936b).
- Open water area of about 3 acres. ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Devil's Washbasin has an open water area of about 3 acres.

## Vegetation

- A fluctuating zone of emergent vegetation typically surrounds Devil's Washbasin and Sheeler Lake, with a narrow littoral zone dropping quickly to deep water. ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > A fluctuating zone of emergent vegetation and submersed grasses typically surrounds both lakes

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Public access details

## What my box offers here

> [!info] Not matched
> No source read describes fishing here; it is a roughly 3-acre spring-fed basin. No bait list is built for it; it is kept as context for the nearby fishing water.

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
