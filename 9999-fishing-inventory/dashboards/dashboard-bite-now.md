---
type: dashboard
tags:
  - fishing
  - dashboard
aliases:
  - What's biting now
status: seedling
certainty: provisional
created: 2026-12-20
modified: 2026-12-20
link-up: "[[moc-fishing-tackle-inventory]]"
filter_now_season: auto
filter_now_clarity: tannic
---
# What's biting now

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-trip-planner|Trip planner]], [[guide-tray-loadouts]], [[moc-region-north-florida]].

> [!warning] Season is a rough default
> "Auto" maps today's month to a season with a simple general-practice calendar (Dec-Jan winter, Feb pre-spawn, Mar-Apr spawn, May post-spawn, Jun-Sep summer, Oct-Nov fall). The research found no sourced month calendar for North Florida; cited spawn temperatures (about 60 F and up) are on the season notes. Water temperature beats the calendar, so override the season when the water says otherwise.

```meta-bind
INPUT[select(option(auto, Auto - from today's month), option(winter, Winter), option(pre-spawn, Pre-Spawn), option(spawn, Spawn), option(post-spawn, Post-Spawn), option(summer, Summer), option(fall, Fall), title(Season)):filter_now_season]
```

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Expected clarity)):filter_now_clarity]
```

```dataviewjs
const cur = dv.current();
const auto = { 1: "winter", 2: "pre-spawn", 3: "spawn", 4: "spawn", 5: "post-spawn", 6: "summer", 7: "summer", 8: "summer", 9: "summer", 10: "fall", 11: "fall", 12: "winter" };
let season = cur.filter_now_season || "auto";
if (season === "auto") season = auto[new Date().getMonth() + 1];
const clarity = cur.filter_now_clarity || "stained";
const cmap = { tannic: ["tannic", "stained", "muddy"], stained: ["stained", "muddy"], clear: ["clear"] };
const rank = { good: 3, situational: 2, poor: 1 };
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
dv.paragraph("Season: **" + season + "** (see [[moc-season-" + season + "]]) | clarity: **" + clarity + "**");
const lures = dv.pages("#fishing/lure");
const cands = dv.pages("#fishing/lure-model")
  .where(m => arr(m.seasons).includes(season) && arr(m.clarities).some(c => cmap[clarity].includes(c)))
  .map(m => ({ m: m, fit: m["regional_fit_" + clarity] || "situational" }))
  .sort(x => -(rank[x.fit] || 0) * 1000 - (x.m.total_quantity || 0));
const per = {}, tray = [];
for (const x of cands) { const c = x.m.category; if ((per[c] || 0) >= 2) continue; per[c] = (per[c] || 0) + 1; tray.push(x); if (tray.length >= 8) break; }
const rows = tray.map(x => {
  const best = lures.where(l => l.model_slug === x.m.model_slug).sort(l => -(rank[l["regional_fit_" + clarity]] || 0) * 1000 - (l.quantity || 0))[0];
  return [x.m.file.link, x.m.category, x.m.depth_max_ft ? (x.m.depth_min_ft || 0) + " to " + x.m.depth_max_ft + " ft" : "unknown", x.fit, best ? best.file.link : "-"];
});
dv.table(["Model", "Type", "Depth", "Fit", "Colorway to tie on"], rows);
if (rows.length === 0) dv.paragraph("No model in the box lists this season and clarity yet.");
```
