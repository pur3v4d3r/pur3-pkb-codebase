---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Pebble Lake
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Sinkhole lake inside park; highly fluctuating
counties:
- Clay
claim_count: 3
cover_tags:
- open-water
fishable: false
---
# Pebble Lake

> [!abstract] North Florida water
> 3 cited facts; system: Sinkhole lake inside park; highly fluctuating; counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ PEBBLE LAKE                                                  │
├──────────────────────────────────────────────────────────────┤
│ System        Sinkhole lake inside park; highly fluctuating  │
│ County        Clay                                           │
│ Cover         open-water                                     │
│ Cited facts   3                                              │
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

- 9 acres open water at 115 ft MSL ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Pebble Lake, which has a total open water area of 9 acres when the lake level equals 115 feet above mean sea level (MSL) (SJRWMD 1994a).

## Depth and structure

- 23 ft deep in 1936 at 96.7 ft MSL; stage varied across a 38-ft range 1948-2002 ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > When measured in 1936 with a water level of 96.7 feet above MSL, Pebble Lake was 23 feet deep.

## Hazards and conditions

- Has dried completely several times; only eutrophic park lake ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Pebble Lake has dried completely several times over the past 30 years and is the only lake in the park classified as eutrophic

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Public access details

## What my box offers here

> [!info] Not matched
> No source read describes fishing here, and the lake is cited as drying out. No bait list is built for it; it is kept as context for the nearby fishing water.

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
