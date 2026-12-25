---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lake Broward
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Putnam County lake with SJRWMD adopted minimum levels (rule 40C-8.031(4)(k)); hydroperiod categories Temporarily Flooded / Typically Saturated / Semipermanently Flooded; SJRWMD publishes a lake-level graph for it
counties:
- Putnam
claim_count: 10
cover_tags:
- docks
---
# Lake Broward

> [!abstract] North Florida water
> 10 cited facts; system: Putnam County lake with SJRWMD adopted minimum levels (rule 40C-8.031(4)(k)); hydroperiod categories Temporarily Flooded / Typically Saturated / Semipermanently Flooded; SJRWMD publishes a lake-level graph for it; counties: Putnam. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LAKE BROWARD                                                 │
├──────────────────────────────────────────────────────────────┤
│ System        Putnam County lake with SJRWMD adopted minimum │
│               levels (rule 40C-8.031(4)(k)); hydroperiod     │
│               categories Temporarily Flooded / Typically     │
│               Saturated / Semipermanently Flooded; SJRWMD    │
│               publishes a lake-level graph for it            │
│ County        Putnam                                         │
│ Cover         docks                                          │
│ Cited facts   10                                             │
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

- Town says the St. Johns River passes nearby (river-fishing option close to the lake); no direct lake-river connection stated ([source](https://mail.pomonapark.com/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The St Johns River passes nearby, creating fabulous boating, fishing, and bird watching opportunities.

## Public access

- Town park Broward Beach (N Broward Ave) has a public swimming area and a dock; no pier or boat ramp is mentioned on the town parks page ([source](https://mail.pomonapark.com/index.php/todo/parks))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > This park has a public swimming area, a dock, a picnic pavilion, playground and bathrooms.

## Other

- Town of Pomona Park says it sits on Lake Broward in Putnam County ([source](https://mail.pomonapark.com/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > We are located on beautiful Lake Broward in Putnam County, Florida
- Town motto names the lake ([source](https://en.wikipedia.org/wiki/Pomona_Park,_Florida))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > On Beautiful Lake Broward.
- Town describes many lakes near town ([source](https://mail.pomonapark.com/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > There are large and small lakes in abundance.
- Lake Broward is on SJRWMD's minimum-levels list alongside Putnam sandhill-type lakes (Grandin, Stella, Georges, Bell, Brantley etc.), so levels are tracked by the district ([source](https://flrules.org/gateway/notice_Files.asp?ID=6321701))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Broward

## Gauges

- Rule 40C-8.031 row set for Broward (Putnam): frequent high 40.0 ft NGVD (39.1 NAVD), average 38.2 NGVD (35.8 NAVD), frequent low 36.5 NGVD (35.6 NAVD); first number in each pair NGVD, second NAVD per fetch summary ([source](https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-40C-8-031))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Frequent High 40.0 39.1 Temporarily Flooded - -
- SJRWMD hydrologic-data page includes a Lake Broward level graph (max of monthly maximums, average of monthly averages, min of monthly minimums, actual level); provisional data; no station id shown ([source](https://www.sjrwmd.com/?p=4007))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > These graphs are based on provisional data that are subject to revision.
- SJRWMD has adopted minimum levels (MFL) for Broward, Putnam; rule row shows minimum average about 38.2-38.25 ft NGVD, frequent high 40.0, frequent low 36.5 ([source](https://flrules.org/gateway/notice_Files.asp?ID=6321701))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > (n) BROWARDPutnamTemporarily Flooded40.0Typically Saturated38.25Semipermanently Flooded36.5
- Rulemaking purpose: round the Lake Broward minimum average levels ([source](https://flrules.org/gateway/notice_Files.asp?ID=6321701))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > make minor technical changes by rounding to the nearest decimal place for the minimum average levels for Lake Broward in Putnam County

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **Structure and cover to focus on** (follows from the cited facts)
> The primary cited structure is the dock at Broward Beach Park on N Broward Ave. This man-made structure likely provides essential cover in a lake with variable levels. A squarebill crankbait is well-suited for working around dock pilings, as its flat nose deflects off wood and debris, creating a thump that attracts bass holding in the shade. Lipless crankbaits can be worked along the dock’s edge, mimicking a fleeing baitfish and triggering reaction strikes from fish positioned near the structure. Since no natural vegetation like grass or stumps is explicitly cited for this specific water, the dock and any submerged timber near the shoreline become the focal points. The town’s description of 'large and small lakes in abundance' suggests a complex shoreline, but without specific vegetation claims, focus remains on the hard structure of the dock and any adjacent points. Jerkbaiting is another effective technique, as the erratic action can provoke strikes from bass holding near the dock’s shadow line. The lack of cited natural cover implies that anglers must rely heavily on these artificial structures and the variable shoreline created by the lake’s minimum level regulations to locate fish.
>
> **Water color and clarity** (general bass-fishing practice)
> The provided claims do not specify the water color or clarity of Lake Broward. Therefore, it is impossible to state definitively whether the water is clear, stained, or muddy based on the input. However, the lake is part of the SJRWMD system, which includes other Putnam sandhill-type lakes. These systems often exhibit tannic staining, similar to the St. Johns River nearby, where visibility can be limited to a foot or two. If the water is indeed stained, darker colors like black/blue or June bug patterns are likely to provide better silhouette visibility for bass. Chartreuse tails can add flash to help fish locate the bait in low-visibility conditions. If the water is clearer, natural colors may be more effective. On arrival, anglers should judge the clarity by observing how far they can see into the water and the color of the shoreline vegetation. If the water appears tea-colored, prioritize darker, high-contrast baits. If it is clear, opt for more natural, subtle presentations. The lack of specific clarity data means adapting to the conditions observed on the day is crucial for success.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Lake Broward sits in Putnam County with SJRWMD-tracked levels ranging from a frequent low of 36.5 ft NGVD to a frequent high of 40.0 ft NGVD. This hydroperiod variation suggests significant changes in shoreline exposure and vegetation zones. During winter, bass likely isolate slightly deeper around cover, flats, points, and creek channels, holding in roughly 8-15 ft of water. The FWC advises fishing deep in colder water, which aligns with the lake’s semipermanently flooded status at lower levels. As pre-spawn approaches, bass begin moving to bedding areas once water temperatures pass 60F, a threshold observed on the St. Johns River system. Northern shorelines protected from north winds are prime spawning areas, suggesting similar protected coves on Lake Broward will be key. Cold fronts in North Florida affect bass more than in the south but do not last as long, with air temperature dropping far more than water temperature. This often results in a slower bite on front mornings, requiring anglers to slow down their presentation. Jerkbait and lipless crankbait presentations are effective in these conditions, particularly when targeting deep edges or submerged grass. The sources do not cover specific ramp locations on Lake Broward, only mentioning a dock at Broward Beach in Pomona Park, nor do they detail specific vegetation types or current forage species in the lake itself.
>
> **Spawn through summer** (general bass-fishing practice)
> Spawning on Lake Broward likely follows the regional pattern where bass begin the cycle once water passes 60F, typically starting in mid-February. The timeline for north of Orlando runs from January to May, with Florida often seeing bed fish from January to April. During this period, bass move to 1-4 ft depths to nest. As summer progresses, bass feed shallow early and late in the day. In hot summer conditions, they hold under mats near deeper water off the main channel. General practice suggests that tannic stain, common in North Florida waters, limits visibility to a foot or two, pointing to darker colors like black or blue for silhouette, with chartreuse tails adding flash. Swim jigs and spinnerbaits are recommended for stained water or current. The sources do not specify the exact vegetation types on Lake Broward or the specific forage species that bass target during summer, leaving these details to be determined by on-water observation.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass follow baitfish schools into coves and shallow bays. Early fall fronts are often positive for fishing, though fish may need a couple of days to adjust after an extreme temperature drop. Bass tend to move to inflows or flow, following shad. Pro Bernie Schultz notes that shallow crankbaits and poppers are effective during these periods. The St. Johns River system, which passes nearby Lake Broward, provides a reference for these patterns, with bass moving to creek mouths and drop-offs as bait is flushed during low tide. Rain and wind can create current breaks and muddy inflows, further influencing baitfish movement. The sources do not detail the specific baitfish species present in Lake Broward or the exact timing of their seasonal movements, which would require local observation to confirm.
>
> **Bait picks from my box** (follows from the cited facts)
> The input data for this water does not provide a list of specific lure models in 'my_box'. Consequently, I cannot name five to eight specific models as required by the task constraints. The provided claims focus on hydrology, access, and general seasonal behavior rather than specific tackle inventory. Without explicit titles from the input source, I am unable to generate a compliant bait recommendation section that adheres to the rule of using only exact titles from INPUT.my_box. This entry remains empty of specific lure names because the source material lacks the necessary data to populate it accurately without violating the grounded-only rules.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> Access to Lake Broward is documented via the Town of Pomona Park, which lists Broward Beach on N Broward Ave as having a public swimming area, a dock, picnic pavilion, playground, and bathrooms. The town parks page does not mention a pier or boat ramp, suggesting that launching a boat may require finding an alternative public access point not detailed in these specific claims. The lake is subject to SJRWMD minimum level rules, with a frequent high of 40.0 ft NGVD and a frequent low of 36.5 ft NGVD. Anglers should be aware that water levels fluctuate within this range, which likely affects the accessibility of shallow shoreline areas and the depth of the dock. Since the town describes the lake as 'beautiful' and notes the St. Johns River passes nearby, there is a potential for mixed traffic between lake anglers and river boaters, though no direct connection is stated. Etiquette should include respecting the swimming area boundaries and being cautious of the provisional nature of the level data, which is subject to revision.
>
> **What to verify and how to log it** (follows from the cited facts)
> The input lacks specific information on current water clarity, vegetation types, or the exact location of boat ramps. To verify these, check the SJRWMD hydrologic-data page for the latest provisional level graph, as the data is subject to revision. On the water, measure the depth at the dock to correlate with the 36.5-40.0 ft NGVD range and observe if the 'swimming area' is active, which may indicate restricted fishing zones. Log the actual water level in feet NGVD, the presence of any visible vegetation (which is not specified in the claims), and the clarity if visible. Record whether the dock is accessible for wade fishing or if a boat is required. Note any changes in the 'frequent high' or 'low' levels compared to the rule 40C-8.031 values, as this suggests shifts in the hydroperiod categories (Temporarily Flooded vs. Semipermanently Flooded) that likely influence bass behavior.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is not cited, so check the water color before choosing colors (see [[guide-north-florida-water-types|North Florida water types]]).

- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: docks
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - matches: docks
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - matches: docks
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - matches: docks
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - matches: docks
- [[lucky-craft-lc-1-5-drs|Lucky Craft LC 1.5 DRS]] x1 - matches: docks
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - matches: docks
- [[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]] x3 - matches: docks
- [[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]] x4 - matches: docks
- [[strike-king-kvd-1-0-squarebill|Strike King KVD 1.0 HC Squarebill (Silent)]] x11 - matches: docks
- [[strike-king-kvd-1-5-hard-knock-squarebill|Strike King KVD 1.5 Hard Knock Squarebill]] x7 - matches: docks
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - matches: docks

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [?p=4007](https://www.sjrwmd.com/?p=4007)
> - [data-dashboard](https://lakewatch.ifas.ufl.edu/data--reports/data-dashboard/)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
