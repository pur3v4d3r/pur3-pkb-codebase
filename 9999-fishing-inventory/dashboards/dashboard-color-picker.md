---
type: dashboard
tags:
  - fishing
  - dashboard
aliases:
  - Color picker
status: seedling
certainty: provisional
created: 2026-12-20
modified: 2026-12-20
link-up: "[[moc-fishing-tackle-inventory]]"
filter_color_clarity: tannic
filter_color_family: bluegill-green
filter_color_confirmed: false
---
# Color picker

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[guide-color-coverage]], [[dashboard-gallery|Lure gallery]], [[guide-north-florida-water-types]].

> [!info] How this works
> Choose the water clarity and, if you like, one color family. The table lists colorways in my box whose regional-fit label for that clarity is good first, then situational. Labels are rule-based general practice (see the water-types guide), not a catch record.

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Water clarity)):filter_color_clarity]
```

```meta-bind
INPUT[select(option(any, All color families), option(black-blue, Black Blue), option(bluegill-green, Bluegill Green), option(bone-white, Bone White), option(chartreuse-bright, Chartreuse Bright), option(chrome-flash, Chrome Flash), option(craw-red, Craw Red), option(custom-specialty, Custom Specialty), option(perch-firetiger, Perch Firetiger), option(shad-natural, Shad Natural), option(translucent-ghost, Translucent Ghost), title(Color family)):filter_color_family]
```

`INPUT[toggle(title(Confirmed colors only)):filter_color_confirmed]`

```dataviewjs
const cur = dv.current();
const clarity = cur.filter_color_clarity || "stained", fam = cur.filter_color_family || "any", onlyConf = cur.filter_color_confirmed === true;
const rank = { good: 3, situational: 2, poor: 1 };
const rows = dv.pages("#fishing/lure")
  .where(p => (fam === "any" || p.color_family === fam) && (!onlyConf || p.color_confirmed === true))
  .map(p => ({ p: p, fit: p["regional_fit_" + clarity] || "situational" }))
  .where(x => x.fit !== "poor")
  .sort(x => -(rank[x.fit] || 0) * 1000 - (x.p.quantity || 0));
dv.paragraph(rows.length + " colorways (good first).");
dv.table(["Lure", "Color", "Family", "Fit", "Qty"], rows.slice(0, 60).map(x => [x.p.file.link, x.p.display_title || x.p.color, x.p.color_family, x.fit, x.p.quantity]));
if (rows.length > 60) dv.paragraph("Showing the first 60; narrow with the color family.");
```
