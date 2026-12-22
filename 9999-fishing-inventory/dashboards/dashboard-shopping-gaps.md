---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Shopping gaps
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_gap_min: 8
---
# Gap-based shopping list

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[guide-box-analytics]], [[dashboard-box-maintenance|Box maintenance]], [[guide-tray-loadouts]].

> [!info] How this works
> Counts models in the box by recorded depth, season, clarity and type/buoyancy. A row is flagged when fewer models than the threshold cover it. A gap means few models in the box carry that recorded trait; it does not say a bait is good, and it never names a product. Check the unknown-spec list first: some gaps are research gaps, not box gaps.

Flag rows with fewer than `INPUT[number(minValue(1), maxValue(40)):filter_gap_min]` models.

```dataviewjs
const min = Number(dv.current().filter_gap_min) || 8;
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const models = dv.pages("#fishing/lure-model");
const flag = (n) => n < min ? "GAP" : "";
dv.header(3, "Depth bands (models with a recorded depth)");
const bands = [["0 to 3 ft", 0, 3], ["3 to 8 ft", 3, 8], ["8 to 15 ft", 8, 15], ["15 ft and deeper", 15, 99]];
dv.table(["Band", "Models", "Flag"], bands.map(([l, lo, hi]) => { const n = models.where(m => m.depth_max_ft && m.depth_max_ft >= lo && (m.depth_min_ft || 0) <= hi).length; return [l, n, flag(n)]; }));
dv.header(3, "Seasons");
dv.table(["Season", "Models", "Flag"], ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"].map(s => { const n = models.where(m => arr(m.seasons).includes(s)).length; return [s, n, flag(n)]; }));
dv.header(3, "Water clarity");
dv.table(["Clarity", "Models", "Flag"], ["tannic", "stained", "muddy", "clear"].map(c => { const n = models.where(m => arr(m.clarities).includes(c)).length; return [c, n, flag(n)]; }));
dv.header(3, "Type by buoyancy (recorded only)");
const types = [...new Set(models.map(m => m.category))].sort();
const rows = [];
for (const t of types) for (const b of ["floating", "suspending", "sinking"]) { const n = models.where(m => m.category === t && m.buoyancy === b).length; rows.push([t, b, n, flag(n)]); }
dv.table(["Type", "Buoyancy", "Models", "Flag"], rows);
dv.header(3, "Research before buying: models with no recorded depth, sound or buoyancy");
const unk = models.where(m => (!m.depth_max_ft && m.category !== "topwater") || !m.sound_profile || !m.buoyancy);
dv.table(["Model", "Depth", "Sound", "Buoyancy"], unk.sort(m => m.file.name).map(m => [m.file.link, m.depth_max_ft || "unknown", m.sound_profile || "unknown", m.buoyancy || "unknown"]));
```
