---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Fishing Inventory Value
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Inventory value

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. See also [[dashboard-inventory|Inventory]] and [[dashboard-needs-review|Needs review]].

> [!warning] Private data
> Prices live in `_private/purchases.json` (gitignored; the repo is public). Fill in `price_usd` per item slug, then this dashboard totals them.

```dataviewjs
const dir = dv.current().file.folder.replace(/\/?dashboards$/, "");
const base = dir ? dir + "/" : "";
let sidecar = {};
try { sidecar = JSON.parse(await app.vault.adapter.read(base + "_private/purchases.json")); }
catch (e) { dv.paragraph("Could not read " + base + "_private/purchases.json"); }
const pages = dv.pages("#fishing/lure");
let total = 0, priced = 0;
const rows = [];
for (const p of pages) {
  const rec = sidecar[p.item_slug];
  const unit = rec && typeof rec.price_usd === "number" ? rec.price_usd : null;
  if (unit !== null) { total += unit * p.quantity; priced += 1; rows.push([p.file.link, p.quantity, unit, unit * p.quantity]); }
}
dv.paragraph("Priced items: " + priced + " of " + pages.length + ". Total value: $" + total.toFixed(2));
dv.table(["Lure", "Qty", "Unit $", "Line $"], rows.sort((a, b) => b[3] - a[3]));
```
