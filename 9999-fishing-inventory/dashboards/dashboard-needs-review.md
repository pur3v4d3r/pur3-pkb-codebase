---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Fishing Needs Review
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
---
# Needs human review

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. See also [[dashboard-inventory|Inventory]] and [[dashboard-inventory-value|Inventory value]]. Low-confidence items first.

```dataview
TABLE brand, model, color, id_confidence, review_reasons
FROM #fishing/lure
WHERE needs_human_review = true
SORT conf_rank ASC, brand ASC
```
