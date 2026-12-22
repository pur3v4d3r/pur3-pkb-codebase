---
type: template
tags:
- fishing
- template
aliases:
- Trip log template
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
link-related:
- '[[dashboard-trips]]'
- '[[moc-region-north-florida]]'
---
```yaml
type: fishing-trip
tags:
- fishing/trip/private
date: ''
water: ''
time_of_day: ''
clarity: ''
water_temp_f: null
wind: ''
front_or_weather: ''
fish_caught: 0
biggest_lb: null
lures_used: []
best_lure: ''
techniques_used: []
best_technique: ''
what_worked: ''
what_did_not: ''
verify_next: ''
```

# Trip: water, date

> Duplicate `_private/trips/_trip-template.md` (same fields as the block above) and rename the copy `YYYY-MM-DD-water.md`. Logs there are gitignored (the repo is public), so spots, times and catches stay on your machine. The [[dashboard-trips|trip dashboard]] reads that folder.

- `water`: a location slug, e.g. `loc-big-lake-johnson`, `loc-black-creek`, `loc-cedar-river`. Other water: any text.
- `clarity`: tannic, stained or clear. `time_of_day`: dawn, morning, midday, afternoon, dusk or night.
- `lures_used`: model slugs from the box, as a YAML list (e.g. `strike-king-kvd-1-5-squarebill`). Use the exact `model_slug` of the model note.
- `techniques_used`: technique slugs (the note name without the `tech-` prefix, e.g. `texas-rig`, `football-jig`) as a YAML list; `best_technique`: one slug. The trip dashboard rolls fish up per technique.
- `best_lure`: one model slug. Put what you learned about depth, sound or buoyancy in `what_worked` so the model note can be updated.

## Conditions

## What I threw and how it went

## What to update in the box notes
