---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- What should I tie on
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_clarity: stained
filter_depth: any
filter_sound: any
filter_category: []
---
# What should I tie on

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Region context: [[moc-region-north-florida|North Florida]], [[guide-north-florida-water-types|water types]].

> [!info] How this works
> Pick water clarity, target depth, sound and bait types below. The table updates by itself (about 2 seconds). Your choices are saved in this note's properties (`filter_*`). Ranking uses the regional-fit labels computed from each model's recorded specs (see the model notes); models whose depth or sound is still `unknown` are listed apart, never guessed.

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Water clarity)):filter_clarity]
```

```meta-bind
INPUT[select(option(any, Any depth), option(0-3, Shallow 0 to 3 ft), option(3-8, Mid 3 to 8 ft), option(8-99, Deep 8 ft and more), title(Target depth)):filter_depth]
```

```meta-bind
INPUT[select(option(any, Any sound), option(quiet, Quiet or silent), option(loud, Rattle or prop noise), title(Sound)):filter_sound]
```

```meta-bind
INPUT[multiSelect(option(crankbait, Crankbait), option(jerkbait, Jerkbait), option(lipless-crankbait, Lipless Crankbait), option(topwater, Topwater), title(Bait types - empty means all)):filter_category]
```

```dataviewjs
const cur = dv.current();
const clarity = cur.filter_clarity || "stained";
const depth = cur.filter_depth || "any";
const sound = cur.filter_sound || "any";
let cats = cur.filter_category;
cats = Array.isArray(cats) ? cats : (cats ? [cats] : []);
const rank = { "good": 3, "situational": 2, "poor": 1 };
const models = dv.pages("#fishing/lure-model");
const num = (v) => (typeof v === "number" ? v : null);
const quiet = (m) => ["silent", "none", "quiet"].includes(String(m.sound_profile || "").toLowerCase());
const loud = (m) => ["rattle", "prop-noise", "loud", "click", "knock"].some(k => String(m.sound_profile || "").toLowerCase().includes(k));
const known = [], unknown = [];
for (const m of models) {
  if (cats.length && !cats.includes(m.category)) continue;
  const fit = m["regional_fit_" + clarity] || "situational";
  const dmax = num(m.depth_max_ft), dmin = num(m.depth_min_ft);
  let depthOk = true, depthKnown = true;
  if (depth !== "any") {
    const parts = depth.split("-"), lo = Number(parts[0]), hi = Number(parts[1]);
    if (dmax === null) { depthKnown = false; }
    else { const mn = dmin === null ? 0 : dmin; depthOk = dmax >= lo && mn <= hi; }
  }
  let soundOk = true, soundKnown = true;
  if (sound !== "any") {
    if (!m.sound_profile || m.sound_profile === "unknown") soundKnown = false;
    else soundOk = sound === "quiet" ? quiet(m) : loud(m);
  }
  if (!depthOk || !soundOk) continue;
  const row = [m.file.link, m.category, (dmin === null ? "?" : dmin) + " to " + (dmax === null ? "?" : dmax) + " ft",
               m.buoyancy || "unknown", m.sound_profile || "unknown", fit, m.total_quantity, rank[fit] || 0];
  (depthKnown && soundKnown ? known : unknown).push(row);
}
known.sort((a, b) => b[7] - a[7] || b[6] - a[6]);
unknown.sort((a, b) => b[7] - a[7]);
const head = ["Model", "Type", "Depth", "Buoyancy", "Sound", "Fit (" + clarity + ")", "Lures"];
dv.header(3, "Matches (" + known.length + ")");
dv.table(head, known.map(r => r.slice(0, 7)));
dv.header(3, "Could match - depth or sound not yet known (" + unknown.length + ")");
dv.paragraph("These pass the other filters but a spec you filtered on is still unknown. Check the lure and update the model note.");
dv.table(head, unknown.map(r => r.slice(0, 7)));
```

> [!warning] Not a guarantee
> Fit labels are rules over recorded specs plus general practice (see [[guide-north-florida-water-types]]); they are a starting point for a tie-on decision, not a prediction.
