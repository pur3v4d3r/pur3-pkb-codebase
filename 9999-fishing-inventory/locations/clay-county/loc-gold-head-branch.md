---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Gold Head Branch
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Seepage stream feeding Lake Johnson; not a fishing water
counties:
- Clay
claim_count: 3
cover_tags: []
fishable: false
---
# Gold Head Branch

> [!abstract] North Florida water
> 3 cited facts; system: Seepage stream feeding Lake Johnson; not a fishing water; counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ GOLD HEAD BRANCH                                             │
├──────────────────────────────────────────────────────────────┤
│ System        Seepage stream feeding Lake Johnson; not a     │
│               fishing water                                  │
│ County        Clay                                           │
│ Cover         none cited                                     │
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

- All park surface waters are Outstanding Florida Waters, Class III; park provides no surface outflow to Etoniah Creek ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > All surface waters of the park are designated Outstanding Florida Waters and are classified as Class III waterbodies (62-302.400 Florida Administrative Code).

## Hazards and conditions

- Unauthorized ravine slope climbing is a chronic problem ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Unauthorized climbing of slopes has been a chronic problem near the head of the Gold Head Branch ravine.

## Other

- Steephead ravine with spring vents feeding a 5-10 ft wide seepage creek ([source](https://floridadep.gov/sites/default/files/Gold%20Head%20Branch%20-%20Park%20Chapter_1.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > At its base and stream origin, Gold Head's steephead has several spring vents that usher groundwater into a seepage creek system between 5 and 10 feet wide .

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Public access details
- Depth

## What my box offers here

> [!info] Not matched
> This is the seepage stream and ravine that feeds the lake, not a sourced fishing water. No bait list is built for it; it is kept as context for the nearby fishing water.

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
