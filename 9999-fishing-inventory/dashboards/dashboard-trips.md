---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Fishing Trip Logs
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Trip logs

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Template: [[template-trip-log]]. Regional context: [[moc-region-north-florida]]. Techniques: [[moc-fishing-techniques|Fishing Techniques]].

> [!warning] Private data
> Logs live in `_private/trips/` (gitignored). This dashboard only shows them on your machine; it is empty until you add a log.

```dataviewjs
const root = dv.current().file.folder.replace(/\/?dashboards$/, "");
const dir = (root ? root + "/" : "") + "_private/trips";
const trips = dv.pages('"' + dir + '"').where(p => p.type === "fishing-trip");
if (trips.length === 0) { dv.paragraph("No trip logs yet. Copy the template to " + dir + "/."); }
else {
  const asList = (v) => Array.isArray(v) ? v : (v ? [v] : []);
  const tot = trips.length, fish = trips.map(t => Number(t.fish_caught) || 0).reduce((a, b) => a + b, 0);
  dv.paragraph("Trips: " + tot + ". Fish logged: " + fish + ".");
  dv.header(3, "By water");
  const byW = {};
  for (const t of trips) { const w = String(t.water || "unknown"); (byW[w] = byW[w] || { n: 0, f: 0, big: 0 }); byW[w].n++; byW[w].f += Number(t.fish_caught) || 0; byW[w].big = Math.max(byW[w].big, Number(t.biggest_lb) || 0); }
  dv.table(["Water", "Trips", "Fish", "Biggest lb"], Object.entries(byW).sort((a, b) => b[1].f - a[1].f).map(([w, v]) => [w, v.n, v.f, v.big || "-"]));
  dv.header(3, "By clarity");
  const byC = {};
  for (const t of trips) { const c = String(t.clarity || "unknown"); (byC[c] = byC[c] || { n: 0, f: 0 }); byC[c].n++; byC[c].f += Number(t.fish_caught) || 0; }
  dv.table(["Clarity", "Trips", "Fish", "Fish per trip", ""], Object.entries(byC).map(([c, v]) => [c, v.n, v.f, (v.f / v.n).toFixed(1), "█".repeat(Math.round(v.f / v.n))]));
  dv.header(3, "Fish by month");
  const byM = {};
  for (const t of trips) { const m = String(t.date || "").slice(0, 7) || "unknown"; (byM[m] = byM[m] || { n: 0, f: 0 }); byM[m].n++; byM[m].f += Number(t.fish_caught) || 0; }
  const maxF = Math.max(1, ...Object.values(byM).map(v => v.f));
  dv.table(["Month", "Trips", "Fish", ""], Object.entries(byM).sort((a, b) => a[0].localeCompare(b[0])).map(([m, v]) => [m, v.n, v.f, "█".repeat(Math.round(v.f / maxF * 20))]));
  dv.header(3, "Lures: trips used and trips as best lure");
  const byL = {};
  for (const t of trips) {
    for (const l of asList(t.lures_used)) { const k = String(l); (byL[k] = byL[k] || { used: 0, best: 0 }); byL[k].used++; }
    if (t.best_lure) { const k = String(t.best_lure); (byL[k] = byL[k] || { used: 0, best: 0 }); byL[k].best++; }
  }
  const mp = dv.pages("#fishing/lure-model");
  const link = (slug) => { const m = mp.find(x => x.model_slug === slug); return m ? m.file.link : slug; };
  dv.table(["Model", "Used", "Best"], Object.entries(byL).sort((a, b) => b[1].best - a[1].best || b[1].used - a[1].used).map(([k, v]) => [link(k), v.used, v.best]));
  dv.header(3, "Techniques: trips used and trips as best technique");
  const byT = {};
  for (const t of trips) {
    for (const x of asList(t.techniques_used)) { const k = String(x); (byT[k] = byT[k] || { used: 0, best: 0, fish: 0 }); byT[k].used++; byT[k].fish += Number(t.fish_caught) || 0; }
    if (t.best_technique) { const k = String(t.best_technique); (byT[k] = byT[k] || { used: 0, best: 0, fish: 0 }); byT[k].best++; }
  }
  const tp = dv.pages("#fishing/technique").where(x => x.type === "fishing-technique");
  const tlink = (slug) => { const m = tp.find(x => x.technique_slug === slug); return m ? m.file.link : slug; };
  dv.table(["Technique", "Used", "Best", "Fish on trips used"], Object.entries(byT).sort((a, b) => b[1].best - a[1].best || b[1].used - a[1].used).map(([k, v]) => [tlink(k), v.used, v.best, v.fish]));
  dv.header(3, "Recent trips");
  dv.table(["Date", "Water", "Fish", "Best lure", "Verify next"], trips.sort(t => t.date, "desc").slice(0, 15).map(t => [t.date, t.water, t.fish_caught, t.best_lure, t.verify_next]));
}
```
