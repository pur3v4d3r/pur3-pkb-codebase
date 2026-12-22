---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Hook and ring checks
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Hook and ring checks

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-box-maintenance|Box maintenance]], [[dashboard-inventory|Inventory]].

> [!warning] Private data
> Check dates live in `_private/hook_checks.json` (gitignored). For each lure slug set `last_checked` to `YYYY-MM-DD`, `condition` to one of `ok`, `dull`, `rust`, `bent`, `replace`, and put anything else in `notes`. This dashboard only reads that file.

```dataviewjs
const root = dv.current().file.folder.replace(/\/?dashboards$/, "");
const base = root ? root + "/" : "";
let side = {};
try { side = JSON.parse(await app.vault.adapter.read(base + "_private/hook_checks.json")); }
catch (e) { dv.paragraph("Could not read " + base + "_private/hook_checks.json"); }
const pages = dv.pages("#fishing/lure");
const rows = [];
let never = 0;
for (const p of pages) {
  const r = side[p.item_slug] || {};
  if (!r.last_checked) never++;
  rows.push([p.file.link, p.quantity, r.last_checked || "never", r.condition || "-", (Array.isArray(p.hook_mods) ? p.hook_mods.join("; ") : "") || "-", r.notes || ""]);
}
dv.paragraph("Never checked: " + never + " of " + pages.length + ". Attention first: bad condition, then never checked, then oldest.");
const bad = new Set(["rust", "bent", "replace", "dull"]);
const score = (r) => (bad.has(r[3]) ? 0 : (r[2] === "never" ? 1 : 2));
rows.sort((a, b) => score(a) - score(b) || String(a[2]).localeCompare(String(b[2])));
dv.table(["Lure", "Qty", "Last checked", "Condition", "Hook mods on record", "Notes"], rows.slice(0, 60));
if (rows.length > 60) dv.paragraph("Showing the 60 needing attention first.");
```
