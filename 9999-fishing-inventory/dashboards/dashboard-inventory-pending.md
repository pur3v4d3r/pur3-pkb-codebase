---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Inventory pending
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Inventory pending

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[moc-fishing-techniques|Fishing Techniques]], [[dashboard-technique-baits|Technique to baits]], [[dashboard-which-technique|Which technique now]].

> [!important] This is an inventory to-do list, not a shopping list
> Every technique below is fished with baits already owned; they have not been photographed or added to the vault. Nothing here feeds the shopping-gaps dashboard.

```dataviewjs
const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
const rows = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique" && p.baits_in_vault === 0).sort(p => p.family);
dv.paragraph(rows.length + " techniques have no photographed baits yet.");
dv.table(["Technique", "Family", "Bait categories to inventory", "Status"], rows.map(p => [p.file.link, p.family, arr(p.model_categories).join(", "), p.inventory_status]));
const cats = {};
rows.forEach(p => arr(p.model_categories).forEach(c => cats[c] = (cats[c] || 0) + 1));
dv.header(3, "Catalog baits waiting to be photographed");
const cat = dv.pages("#fishing/catalog").where(p => p.type === "fishing-catalog-bait").sort(p => p.category);
dv.table(["Catalog bait", "Brand", "Type", "Cited claims"], cat.map(p => [p.file.link, p.brand, p.category, p.claim_count]));
dv.header(3, "Categories by number of techniques waiting");
dv.table(["Category", "Techniques waiting"], Object.entries(cats).sort((a, b) => b[1] - a[1]));
```
