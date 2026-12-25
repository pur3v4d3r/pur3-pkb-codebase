---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lake Ida
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Small Putnam County lake near Interlachen (Baywood quad, ~72 ft MSL); hydrology, chemistry, depth, fish not found in any page read
counties:
- Putnam
claim_count: 3
cover_tags: []
---
# Lake Ida

> [!abstract] North Florida water
> 3 cited facts; system: Small Putnam County lake near Interlachen (Baywood quad, ~72 ft MSL); hydrology, chemistry, depth, fish not found in any page read; counties: Putnam. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LAKE IDA                                                     │
├──────────────────────────────────────────────────────────────┤
│ System        Small Putnam County lake near Interlachen      │
│               (Baywood quad, ~72 ft MSL); hydrology,         │
│               chemistry, depth, fish not found in any page   │
│               read                                           │
│ County        Putnam                                         │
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

## Public access

- Access listing: ramp on Lake Ida (Putnam County) ([source](https://www.howsyourriver.com/access_sites/lake-ida-public-boat-ramp-1))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramp on Lake Ida (Putnam County)

## Other

- Gazetteer-style location: Putnam County ([source](https://topoquest.com/place/florida/lake/lake-ida/284462))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Putnam County, Florida
- Map elevation about 72 ft MSL on the Baywood 1:24K quad ([source](https://topoquest.com/place/florida/lake/lake-ida/284462))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 72 ft MSL

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

No cover words were cited for this water, so nothing is matched yet.

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [boat-ramps](https://www.putnam-fl.gov/departments/general-services/parks-recreation/boat-ramps/)
> - [BoatRampFinder](https://gis.myfwc.com/BoatRampFinder/)
> - [lakewatch.ifas.ufl.edu](https://lakewatch.ifas.ufl.edu/)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
