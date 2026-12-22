---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Fishing Inventory Dashboard
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Inventory

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. See also [[dashboard-needs-review|Needs review]], [[dashboard-inventory-value|Inventory value]] [[dashboard-tie-on|What should I tie on]] and [[dashboard-trips|Trip logs]] [[dashboard-gallery|Lure gallery]], [[dashboard-trip-planner|Trip planner]], [[dashboard-color-picker|Color picker]], [[dashboard-water-explorer|Water explorer]] [[dashboard-box-maintenance|Box maintenance]], [[dashboard-bite-now|What's biting now]], [[dashboard-shopping-gaps|Shopping gaps]] and [[dashboard-hook-checks|Hook and ring checks]].

## Totals by category

```dataview
TABLE WITHOUT ID category AS Category, length(rows) AS Colorways, sum(rows.quantity) AS Lures
FROM #fishing/lure
GROUP BY category
```

## Totals by brand

```dataview
TABLE WITHOUT ID brand AS Brand, length(rows) AS Colorways, sum(rows.quantity) AS Lures
FROM #fishing/lure
GROUP BY brand
SORT sum(rows.quantity) DESC
```

## By identification confidence

```dataview
TABLE WITHOUT ID id_confidence AS Confidence, length(rows) AS Colorways
FROM #fishing/lure
GROUP BY id_confidence
```

## Needs hooks, tuning or restock

```dataview
TABLE brand, model, color, inventory_status
FROM #fishing/lure
WHERE inventory_status != "in-box"
SORT brand ASC
```
