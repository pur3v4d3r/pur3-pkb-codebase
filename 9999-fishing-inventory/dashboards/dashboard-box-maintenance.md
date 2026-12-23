---
type: dashboard
tags:
  - fishing
  - dashboard
aliases:
  - Box maintenance
status: seedling
certainty: provisional
created: 2026-12-20
modified: 2026-12-20
link-up: "[[moc-fishing-tackle-inventory]]"
filter_maint_view: specs
---
# Box maintenance and research queue

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-needs-review|Needs review]], [[guide-box-analytics]], [[dashboard-inventory|Inventory]].

```meta-bind
INPUT[select(option(hooks, Hooks and tuning notes), option(status, Not in the box), option(review, Low-confidence identifications), option(specs, Models missing depth or sound), title(Show)):filter_maint_view]
```

```dataviewjs
const view = dv.current().filter_maint_view || "hooks";
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const lures = dv.pages("#fishing/lure");
if (view === "hooks") {
  const rows = lures.where(p => arr(p.hook_mods).length > 0 || arr(p.review_reasons).some(r => /treble|hook|ring/i.test(String(r))));
  dv.paragraph(rows.length + " lures with hook notes or hook-related verification notes.");
  dv.table(["Lure", "Hook mods", "Verification notes"], rows.sort(p => p.file.name).map(p => [p.file.link, arr(p.hook_mods).join("; ") || "-", arr(p.review_reasons).filter(r => /treble|hook|ring/i.test(String(r))).join("; ") || "-"]));
} else if (view === "status") {
  const rows = lures.where(p => p.inventory_status && p.inventory_status !== "in-box");
  dv.paragraph(rows.length + " lures not marked in-box.");
  dv.table(["Lure", "Status", "Stored"], rows.sort(p => p.file.name).map(p => [p.file.link, p.inventory_status, p.storage_location || "-"]));
} else if (view === "review") {
  const rows = lures.where(p => p.needs_human_review === true);
  dv.paragraph(rows.length + " lures need a human look.");
  dv.table(["Lure", "Confidence", "Why"], rows.sort(p => p.conf_rank).slice(0, 80).map(p => [p.file.link, p.id_confidence, arr(p.review_reasons).join("; ")]));
} else {
  const rows = dv.pages("#fishing/lure-model").where(m => !m.depth_max_ft || !m.sound_profile);
  dv.paragraph(rows.length + " models missing a recorded depth or sound. Topwater depth is the surface, so it is not a gap in practice.");
  dv.table(["Model", "Type", "Depth", "Sound", "Lures"], rows.sort(m => m.file.name).map(m => [m.file.link, m.category, m.depth_max_ft ? m.depth_max_ft + " ft" : "unknown", m.sound_profile || "unknown", m.total_quantity]));
}
```
