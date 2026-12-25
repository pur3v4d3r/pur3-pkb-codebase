---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lake Santa Fe
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Santa Fe lakes, Alachua County (Little Santa Fe connected via the pass)
counties:
- Alachua
claim_count: 15
cover_tags:
- docks
- grass-edges
- laydowns
- ledges
- shallow-grass
- stumps
- submerged-grass
- wood
---
# Lake Santa Fe

> [!abstract] North Florida water
> 15 cited facts; system: Santa Fe lakes, Alachua County (Little Santa Fe connected via the pass); counties: Alachua. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LAKE SANTA FE                                                │
├──────────────────────────────────────────────────────────────┤
│ System        Santa Fe lakes, Alachua County (Little Santa   │
│               Fe connected via the pass)                     │
│ County        Alachua                                        │
│ Cover         docks, grass-edges, laydowns, ledges,          │
│               shallow-grass, stumps, submerged-grass, wood   │
│ Cited facts   15                                             │
└──────────────────────────────────────────────────────────────┘
```

### Techniques that match this water's cover

```dataviewjs
const cover = Array.from(dv.current().cover_tags || []);
const rows = dv.pages("#fishing/technique").array().map(p => [p, Array.from(p.cover || []).filter(c => cover.includes(c))])
  .filter(r => r[1].length).sort((a, b) => b[1].length - a[1].length).slice(0, 12);
if (!rows.length) dv.paragraph("No cited cover to match.");
else dv.table(["Technique", "Matching cover"], rows.map(r => [r[0].file.link, r[1].join(", ")]));
```
<!-- VISUALS-END -->

## Overview and size

- 5,850 acres with northern and southern sections ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > This 5850-acre lake
- Little Santa Fe connected via the pass ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Little Santa Fe Lake
- Two sections joined by pass ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > This 5850-acre lake has a "little" northern area and a "big" southern arm connected by "the pass"

## Depth and structure

- Docks, cypress, offshore structure and drop-offs ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > offshore drop-offs
- Homes with docks surround the lake ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Numerous homes surround the lake, most with docks and ski boats.
- Cypress and maidencane habitat ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > In spite of development, the fish habitat is outstanding with many areas of cypress and healthy maidencane grass beds.

## Vegetation

- Cypress and healthy maidencane beds ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > healthy maidencane grass beds

## Fish community and forage

- Bass 5-7 lb range, occasional 8+ ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 5–7-pound range
- Species: bass, crappie, bluegill, redear, sunshine bass; 21,000 hybrid striped bass stocked ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 21,000 fingerling hybrid striped bass
- TrophyCatch: 36 Lunker Club, 9 Trophy Club ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 36 Lunker Club
- Schooling shad ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Schooling shad
- Shad schooling ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > where shad school and fishing is usually good for schooling largemouth and stocked sunshine bass

## Hazards and conditions

- Boat traffic from ski boats; drought low water noted ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > finally starting to come back up after this long drought

## Seasonal notes

- Winter bass move between shallow and deeper habitat; crappie concentrate offshore ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > concentrate in deeper offshore areas
- Best early/late, night, weekdays; cool water reduces activity ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Cooler water temperatures can reduce overall fish activity.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> Lake Santa Fe is a 5,850-acre system split into northern and southern sections connected by a pass, creating distinct habitat zones. The presence of healthy maidencane beds and cypress suggests a mix of shallow, vegetated areas and deeper, open water. Bass here are reported in the 5-7 lb range, with occasional 8+ fish, indicating a mature population capable of holding size. The forage base includes schooling shad, which likely drives bass movement, particularly where shad school. Winter behavior shows bass moving between shallow and deeper habitat, while crappie concentrate offshore, suggesting a seasonal shift in structure preference. The lake’s development, with numerous homes and docks, provides consistent cover but also introduces boat traffic hazards. Fishing is noted as best early, late, or at night, with cooler water reducing activity. The connection to Little Santa Fe via the pass likely allows for fish movement between the two bodies, potentially concentrating bass in specific areas depending on water levels and temperature. The stocking of 21,000 hybrid striped bass adds a secondary target, but the primary focus remains on largemouth and sunshine bass, which are likely key species given the habitat and forage profile.
>
> **Structure and cover to focus on** (follows from the cited facts)
> Focus on docks, cypress, and maidencane beds, as these are cited as primary cover. Docks provide consistent structure for bass, especially in developed areas. Cypress and maidencane offer ambush points, particularly in shallow water. Offshore drop-offs and structure are also noted, suggesting deeper water holds fish during certain seasons. For hard baits, a squarebill like the Strike King KVD 1.5 HC Squarebill (Silent) works well around docks and wood, allowing for precise placement near cover. A lipless or shallow-running crankbait like the 13 Fishing Jabber Jaw 60 can be effective along grass edges and laydowns, especially in pre-spawn and post-spawn periods. The Heddon Zara Spook 4.5 is a topwater option for surface activity, particularly in summer or post-spawn when bass are feeding near cover. Adjust retrieve speed based on water temperature, as cooler water reduces activity. Use sound and vibration to attract bass in stained or low-light conditions, as suggested by the presence of shad and seasonal behavior.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Lake Santa Fe’s 5,850 acres split into northern and southern sections connected by the pass create distinct thermal zones. In winter, bass isolate slightly deeper around cover, flats, points, and creek channels, often in the 8-15 ft range. The sources note that cooler water temperatures reduce overall fish activity, so pace must be slow. During pre-spawn, bass move between shallow and deeper habitat as water warms. Since fronts drop air temperature far more than water temperature, cold fronts likely cause a temporary slowdown rather than a total shutdown. Anglers should target the northern shorelines, which are protected from north winds, as prime areas for early activity. For bait selection, the 6th Sense Crush 100X Squarebill is a solid choice for its faint rattle and fixed-dive capability, allowing it to work near wood and laydowns. The Strike King KVD 1.5 HC Squarebill (Silent) offers a quieter option for clearer moments or when fish are less aggressive. The sources do not cover specific depth preferences for hybrid striped bass during this period, nor do they detail how drought low water affects winter holding patterns beyond noting the lake is recovering.
>
> **Spawn through summer** (follows from the cited facts)
> Spawning on Lake Santa Fe likely begins once water temperatures push past 60F, with bass moving to 1-4 ft to nest. The presence of healthy maidencane grass beds and cypress provides excellent bedding habitat. During the spawn, bass are often found near docks and offshore structure. As summer progresses, bass feed shallow early and late in the day. In hot conditions, they hold under mats near deeper water off the main channel. The LiveTarget Bluegill Crankbait is effective for working grass edges and laydowns during these periods. The Heddon Zara Spook 4.5 can be used for topwater action when fish are active near the surface. General practice suggests that during the spawn, bass may be less responsive to aggressive retrieves, so a slower presentation is often necessary. The sources do not specify exact spawning dates for Lake Santa Fe, but the general timeline for North Florida suggests activity from January to May.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass on Lake Santa Fe follow baitfish schools into coves and shallow bays. The lake’s schooling shad are a primary forage source, driving bass movement. Early fall fronts are generally positive for fishing, though fish may need a couple of days to adjust after an extreme temperature drop. Bass often move to inflows and flow areas following shad. The Strike King KVD 1.5 Deep Diver Squarebill is well-suited for targeting these deeper forage concentrations, with its 10 ft max depth allowing it to reach shad schools. The 13 Fishing Scamp 60 can be used for shallower presentations near wood and docks where shad are holding. The sources indicate that fishing is usually good where shad school, particularly for schooling largemouth and stocked sunshine bass. The interaction between bass and shad is a key driver of fall patterns on this water.
>
> **Bait picks from my box** (follows from the cited facts)
> Lake Santa Fe’s 5,850 acres feature cypress, maidencane, and docks, creating varied cover for bass. The 13 Fishing Jabber Jaw 60 is a fixed-dive crankbait reaching 4 feet, ideal for working along docks and shallow grass where bass hold near structure. Its clicking sound helps locate fish in the northern and southern sections. For slightly shallower water, the 13 Fishing Scamp 1.5 dives to 3 feet, making it suitable for pre-spawn and spawn periods around laydowns and stumps. The 6th Sense Crush 100X Squarebill reaches 5 feet with a faint rattle, fitting well for winter when bass isolate slightly deeper around cover. The Strike King KVD 1.5 Deep Diver Squarebill dives to 10 feet, targeting submerged grass and deeper edges during fall when bass follow baitfish schools. The Rapala BX Brat 06, diving to 6 feet, works well around wood and docks in stained water, where silhouette is key. The Strike King KVD 1.5 HC Squarebill (Silent) reaches 6 feet without rattle, useful for post-spawn and fall when bass are less active. The Heddon Zara Spook 4.5 is a topwater option for summer and post-spawn, effective around docks and laydowns during early or late hours. Each bait matches specific cover types and depths, allowing precise presentation in this diverse lake.
>
> **What to verify and how to log it** (follows from the cited facts)
> Verify current water levels and clarity, as drought conditions affect depth and visibility. Check FWC pages for updated stocking reports and regulations on hybrid striped bass. On the water, note the exact depth of drop-offs and the extent of maidencane beds, as these change with water levels. Record the time of day and water temperature when catching fish, as cooler temperatures reduce activity. Log the specific bait used, including color and depth, to correlate with success. Note the location of shad schools, as bass feed on them. Track the effectiveness of each bait in different cover types, such as docks versus cypress. Document any boat traffic encounters and how they affected fishing. Record the condition of the pass between the northern and southern sections, as it may influence fish movement. Update the trip log with these details to refine future strategies and improve understanding of Lake Santa Fe’s dynamics.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Public access details
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks, grass-edges, laydowns, ledges, shallow-grass, stumps, submerged-grass, wood) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is not cited, so check the water color before choosing colors (see [[guide-north-florida-water-types|North Florida water types]]).

- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - matches: wood, grass-edges, stumps, docks, laydowns
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - matches: wood, laydowns, stumps, docks
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - matches: wood, laydowns, stumps, docks
- [[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]] x4 - matches: laydowns, docks, wood, grass-edges
- [[strike-king-kvd-1-0-squarebill|Strike King KVD 1.0 HC Squarebill (Silent)]] x11 - matches: stumps, docks, shallow-grass, wood
- [[strike-king-kvd-1-5-deep-squarebill|Strike King KVD 1.5 Deep Diver Squarebill]] x20 - matches: grass-edges, submerged-grass, wood, stumps
- [[strike-king-kvd-1-5-hard-knock-squarebill|Strike King KVD 1.5 Hard Knock Squarebill]] x7 - matches: stumps, laydowns, shallow-grass, docks
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - matches: stumps, laydowns, shallow-grass, docks
- [[heddon-zara-spook|Heddon Zara Spook 4.5]] x23 - matches: submerged-grass, docks, laydowns, stumps

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [lake-santa-fe](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/lake-santa-fe)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
