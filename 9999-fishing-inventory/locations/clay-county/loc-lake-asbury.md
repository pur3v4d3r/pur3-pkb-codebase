---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lake Asbury
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Community reservoir near Black Creek (tributary of St. Johns River); private, residents only
counties:
- Clay
claim_count: 6
cover_tags:
- docks
- submerged-grass
fishable: false
access: private
---
# Lake Asbury

> [!warning] Private water
> Private: the lot owners' association reserves access for residents (see Public access).

> [!abstract] North Florida water
> 6 cited facts; system: Community reservoir near Black Creek (tributary of St. Johns River); private, residents only; counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LAKE ASBURY                                                  │
├──────────────────────────────────────────────────────────────┤
│ System        Community reservoir near Black Creek           │
│               (tributary of St. Johns River); private,       │
│               residents only                                 │
│ County        Clay                                           │
│ Cover         docks, submerged-grass                         │
│ Cited facts   6                                              │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Lake Asbury"]
  A --- N0["Black Creek"]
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

- Community bordered on north by Black Creek, tributary of St. Johns ([source](https://en.wikipedia.org/wiki/Lake_Asbury,_Florida))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > It is bordered on the north by Black Creek, a tributary of the St. Johns River.

## Depth and structure

- Lake Asbury has docks/bulkheads governed by the lot owners' plan review. Access is private, residents only. ([source](https://lakeasbury.net/plan-review/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > serves as the Plan Review Committee for all docks, bulkheads and other such construction abutting or on the waters of Lake Asbury.

## Vegetation

- Coontail remains a problem (hydrilla on the north lake reported treated); 2025 newsletter. ([source](https://thelakelighter.com/wp-content/uploads/2025/10/Lake-Lighter-Oct-Nov-2025.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Treatment for hydrilla on the north lake is complete, however, coon tail continues to be a problem.

## Public access

- Realtor source says lakes are private, lot-owner access only. Treat as NOT confirmed public ([source](https://lakehouse.com/lake-asbury-florida-lake-homes-for-sale-b201.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > the 3 lakes in Lake Asbury are private lakes, and they can only be accessed by the lake lot owners
- County-run Ronnie Van Zant Park is a 3-acre FWC-listed fishing pond (separate water) with child-accompaniment rule ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Anglers aged 16 or older must be accompanied by a child under 16.
- Private lakes: access is reserved for residents (lot owners' association) ([source](https://lakeasbury.net/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Our lakes are private access, reserved only for residents like you, ensuring a peaceful and enjoyable experience.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

> [!info] Not matched
> Private water, so no bait list is built.

## Connected and nearby waters

- [[loc-black-creek|Black Creek]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [Lake_Asbury,_Florida](https://en.wikipedia.org/wiki/Lake_Asbury,_Florida)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
