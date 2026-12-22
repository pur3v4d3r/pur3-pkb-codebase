---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Trip planner
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_plan_water: loc-black-creek
filter_plan_season: winter
filter_plan_clarity: stained
---
# Trip planner

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-tie-on|What should I tie on]], [[guide-tray-loadouts]], [[moc-region-north-florida]].

> [!info] How this works
> Pick the water, season and the clarity you expect. The table lists models in my box whose recorded tactics list that season and clarity, ranked by how many of the water's cited cover words (see the water note) they match, then by regional fit. Season and clarity come from each model's recorded tactics; cover words come from the cited water note. It is a matching aid, not a fishing guarantee.

```meta-bind
INPUT[select(option(loc-lake-santa-fe, Lake Santa Fe), option(loc-lochloosa-lake, Lochloosa Lake), option(loc-newnans-lake, Newnans Lake), option(loc-orange-lake, Orange Lake), option(loc-big-lake-johnson, Big Lake Johnson), option(loc-black-creek, Black Creek), option(loc-doctors-lake, Doctors Lake), option(loc-kingsley-lake, Kingsley Lake), option(loc-lake-asbury, Lake Asbury), option(loc-little-lake-johnson, Little Lake Johnson), option(loc-nearby-keystone-heights-lakes, Nearby Keystone Heights lakes), option(loc-ronnie-van-zant-memorial-park-pond, Ronnie Van Zant Memorial Park pond), option(loc-cedar-river, Cedar River), option(loc-fort-family-regional-park-lake, Fort Family Regional Park lake), option(loc-jax-community-ponds, Jacksonville-area community ponds), option(loc-julington-creek-durbin-creek, Julington Creek / Durbin Creek), option(loc-ortega-river, Ortega River), option(loc-pope-duval-park-ponds, Pope Duval Park ponds), option(loc-st-augustine-road-ponds, St. Augustine Road Ponds), option(loc-trout-river, Trout River), option(loc-lake-broward, Lake Broward), option(loc-lake-crescent, Lake Crescent), option(loc-lake-george, Lake George), option(loc-lake-grandin, Lake Grandin), option(loc-lake-ida, Lake Ida), option(loc-lake-stella, Lake Stella), option(loc-lower-st-johns-river, Lower St. Johns River  Jacksonville to Palatka ), option(loc-rodman-reservoir, Rodman Reservoir and the Ocklawaha River), option(loc-st-johns-river-at-palatka, St. Johns River at Palatka), title(Water)):filter_plan_water]
```

```meta-bind
INPUT[select(option(winter, Winter), option(pre-spawn, Pre-Spawn), option(spawn, Spawn), option(post-spawn, Post-Spawn), option(summer, Summer), option(fall, Fall), title(Season)):filter_plan_season]
```

```meta-bind
INPUT[select(option(tannic, Tannic or blackwater), option(stained, Stained), option(clear, Clear), title(Expected clarity)):filter_plan_clarity]
```

```dataviewjs
const cur = dv.current();
const water = cur.filter_plan_water, season = cur.filter_plan_season || "winter", clarity = cur.filter_plan_clarity || "stained";
const loc = dv.page(water);
if (!loc) { dv.paragraph("Water note not found: " + water); }
else {
  const cover = Array.isArray(loc.cover_tags) ? loc.cover_tags : (loc.cover_tags ? [loc.cover_tags] : []);
  dv.paragraph("Water: " + loc.file.link + " | counties: " + (Array.isArray(loc.counties) ? loc.counties.join(", ") : loc.counties) + " | cited cover words matched to my box: " + (cover.join(", ") || "none cited") + " | season note: [[moc-season-" + season + "]]");
  const cmap = { tannic: ["tannic", "stained", "muddy"], stained: ["stained", "muddy"], clear: ["clear"] };
  const rank = { good: 3, situational: 2, poor: 1 };
  const arr = (v) => Array.isArray(v) ? v : (v ? [v] : []);
  const rows = [];
  for (const m of dv.pages("#fishing/lure-model")) {
    if (!arr(m.seasons).includes(season)) continue;
    if (!arr(m.clarities).some(c => cmap[clarity].includes(c))) continue;
    const mine = arr(m.cover).filter(c => cover.includes(c));
    const fit = m["regional_fit_" + clarity] || "situational";
    rows.push([m.file.link, m.category, mine.join(", ") || "-", fit, m.total_quantity, mine.length, rank[fit] || 0]);
  }
  rows.sort((a, b) => b[5] - a[5] || b[6] - a[6] || b[4] - a[4]);
  dv.header(3, "Candidates (" + rows.length + ")");
  dv.table(["Model", "Type", "Matches this water's cover", "Fit (" + clarity + ")", "Lures"], rows.slice(0, 15).map(r => r.slice(0, 5)));
  if (rows.length > 15) dv.paragraph("Showing the top 15 of " + rows.length + ".");
}
```
