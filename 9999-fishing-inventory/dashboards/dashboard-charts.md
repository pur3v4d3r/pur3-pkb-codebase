---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Charts
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
link-related:
- '[[dashboard-tasks]]'
- '[[guide-plugin-workflows]]'
---
# Charts

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-tasks|Tackle tasks]], [[guide-plugin-workflows|Plugin workflows]], [[guide-box-analytics]], [[dashboard-inventory|Inventory]], [[moc-fishing-techniques|Fishing Techniques]].

> [!info] Needs the Charts plugin
> These charts use the Charts plugin through Dataview JS. Enable both Dataview and Charts in Settings > Community plugins. Without Charts you get a plain count table instead of a graph.

```dataviewjs
const PAL = ["#4c78a8", "#f58518", "#54a24b", "#e45756", "#72b7b2", "#b279a2", "#eeca3b", "#9d755d", "#bab0ac", "#ff9da6"];
const draw = (title, type, labels, data, label) => {
  dv.header(3, title);
  if (!window.renderChart) { dv.table([label, "Count"], labels.map((l, i) => [l, data[i]])); return; }
  const cfg = { type, data: { labels, datasets: [{ label, data, backgroundColor: labels.map((_, i) => PAL[i % PAL.length]), borderWidth: 1 }] },
    options: type === "bar" ? { plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } } : {} };
  window.renderChart(cfg, this.container);
};
const tally = (pages, fn) => { const m = {}; for (const p of pages) { const k = fn(p) || "unknown"; m[k] = (m[k] || 0) + 1; } return Object.entries(m).sort((a, b) => b[1] - a[1]); };
const models = dv.pages("#fishing/lure-model");
const items = dv.pages("#fishing/lure");
const techs = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique");
let r = tally(models, p => p.category); draw("Models by category", "bar", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(items, p => p.color_family); draw("Colorways by color family", "doughnut", r.map(x => x[0]), r.map(x => x[1]), "Colorways");
r = tally(models, p => p.depth_mode); draw("Models by depth knowledge", "bar", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(models, p => p.buoyancy); draw("Models by buoyancy", "doughnut", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(techs, p => p.family); draw("Techniques by family", "bar", r.map(x => x[0]), r.map(x => x[1]), "Techniques");
const sc = {}; for (const m of models) for (const s of (Array.isArray(m.seasons) ? m.seasons : [])) sc[s] = (sc[s] || 0) + 1;
const order = ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"];
const sl = order.filter(s => sc[s]); draw("Models suited to each season", "bar", sl, sl.map(s => sc[s]), "Models");
```

> [!note] About these numbers
> Counts come from note frontmatter (models, colorways, techniques). They describe your inventory and the guide, not fish behaviour.
