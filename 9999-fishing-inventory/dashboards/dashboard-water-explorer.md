---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Water explorer
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_water_county: any
filter_water_cover: any
---
# Water explorer

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[moc-region-north-florida]], [[dashboard-trip-planner|Trip planner]], [[guide-north-florida-hydrology]].

> [!info] How this works
> Filter the cited public waters by county or by a cited cover word. `Cited facts` is the number of sourced claims in the water note: more means a deeper note, fewer means a gap to research.

```meta-bind
INPUT[select(option(any, Any county), option(Alachua, Alachua), option(Clay, Clay), option(Duval, Duval), option(Flagler, Flagler), option(Lake, Lake), option(Marion, Marion), option(Putnam, Putnam), option(St. Johns, St. Johns), option(Volusia, Volusia), title(County)):filter_water_county]
```

```meta-bind
INPUT[select(option(any, Any cited cover), option(docks, docks), option(flats, flats), option(grass-edges, grass edges), option(laydowns, laydowns), option(ledges, ledges), option(lily-pads, lily pads), option(open-water, open water), option(points, points), option(riprap, riprap), option(rock, rock), option(shallow-grass, shallow grass), option(stumps, stumps), option(submerged-grass, submerged grass), option(wood, wood), title(Cited cover word)):filter_water_cover]
```

```dataviewjs
const cur = dv.current();
const county = cur.filter_water_county || "any", cover = cur.filter_water_cover || "any";
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/location")
  .where(p => p.fishable !== false && (county === "any" || arr(p.counties).includes(county)) && (cover === "any" || arr(p.cover_tags).includes(cover)))
  .sort(p => -(p.claim_count || 0));
dv.paragraph(rows.length + " waters.");
dv.table(["Water", "System", "Counties", "Cited facts", "Cited cover"], rows.map(p => [p.file.link, p.system || "-", arr(p.counties).join(", "), p.claim_count, arr(p.cover_tags).join(", ") || "-"]));
```
