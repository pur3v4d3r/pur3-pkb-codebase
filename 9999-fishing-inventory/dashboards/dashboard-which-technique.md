---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Which technique now
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_tq_season: any
filter_tq_clarity: any
filter_tq_cover: any
filter_tq_family: any
filter_tq_depth: 0
---
# Which technique now

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-technique-baits|Technique to baits]], [[guide-technique-by-conditions]], [[dashboard-bite-now|What's biting now]].

> [!info] How this works
> Filters read the cited conditions stored in each technique note. A technique with no cited value for a filter is still listed (marked with a dash), because missing data is not the same as "does not work". Depth 0 means any depth.

```meta-bind
INPUT[select(option(any, Any season), option(winter, Winter), option(pre-spawn, Pre-Spawn), option(spawn, Spawn), option(post-spawn, Post-Spawn), option(summer, Summer), option(fall, Fall), title(Season)):filter_tq_season]
```

```meta-bind
INPUT[select(option(any, Any clarity), option(clear, Clear), option(stained, Stained), option(tannic, Tannic), option(muddy, Muddy), title(Water clarity)):filter_tq_clarity]
```

```meta-bind
INPUT[select(option(any, Any cover), option(bluff-walls, bluff walls), option(chunk-rock, chunk rock), option(docks, docks), option(flats, flats), option(grass-edges, grass edges), option(laydowns, laydowns), option(ledges, ledges), option(lily-pads, lily pads), option(open-water, open water), option(points, points), option(riprap, riprap), option(rock, rock), option(shallow-grass, shallow grass), option(stumps, stumps), option(submerged-grass, submerged grass), option(wood, wood), title(Cover)):filter_tq_cover]
```

```meta-bind
INPUT[select(option(any, Any family), option(jigs-heavy-cover, Jigs and Heavy Cover), option(worm-rigs, Worm Rigs), option(creature-craw-small-baits, Creature  Craw and Small Baits), option(swimbaits-flukes, Swimbaits and Flukes), option(hard-baits, Hard Baits), option(wire-baits-frogs, Wire Baits and Frogs), title(Family)):filter_tq_family]
```

```meta-bind
INPUT[number(minValue(0), maxValue(60), title(Target depth in feet)):filter_tq_depth]
```

```dataviewjs
const cur = dv.current();
const season = cur.filter_tq_season || "any", clarity = cur.filter_tq_clarity || "any", cover = cur.filter_tq_cover || "any", fam = cur.filter_tq_family || "any";
const depth = Number(cur.filter_tq_depth) || 0;
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique")
  .where(p => (fam === "any" || p.family === fam)
    && (season === "any" || arr(p.seasons).length === 0 || arr(p.seasons).includes(season))
    && (clarity === "any" || arr(p.clarities).length === 0 || arr(p.clarities).includes(clarity))
    && (cover === "any" || arr(p.cover).length === 0 || arr(p.cover).includes(cover))
    && (depth === 0 || p.depth_max_ft == null || (depth <= p.depth_max_ft && (p.depth_min_ft == null || depth >= p.depth_min_ft))))
  .sort(p => [p.flagship ? 0 : 1, -(p.claim_count || 0)]);
dv.paragraph(rows.length + " techniques match.");
dv.table(["Technique", "Family", "Seasons", "Water", "Depth ft", "Cover", "Cited claims", "Baits in vault"],
  rows.map(p => [p.file.link, p.family, arr(p.seasons).join(", ") || "-", arr(p.clarities).join(", ") || "-",
    p.depth_max_ft != null ? ((p.depth_min_ft != null ? p.depth_min_ft : "?") + " to " + p.depth_max_ft) : "-", arr(p.cover).join(", ") || "-", p.claim_count, p.baits_in_vault]));
```
