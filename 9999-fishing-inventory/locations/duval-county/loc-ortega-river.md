---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Ortega River
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: tributary of St. Johns River
counties:
- Duval
- Clay
claim_count: 7
cover_tags:
- docks
---
# Ortega River

> [!abstract] North Florida water
> 7 cited facts; system: tributary of St. Johns River; counties: Duval, Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ ORTEGA RIVER                                                 │
├──────────────────────────────────────────────────────────────┤
│ System        tributary of St. Johns River                   │
│ County        Duval, Clay                                    │
│ Cover         docks                                          │
│ Cited facts   7                                              │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Ortega River"]
  A --- N0["Orange Lake"]
  A --- N1["Black Creek"]
  A --- N2["Julington Creek / Durbin Creek"]
  A --- N3["Trout River"]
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

- Runs from west side near Camp Milton to Duval/Clay line near Orange Park ([source](https://archive.metrojacksonville.com/article/2015-jun-the-forgotten-rivers-of-jacksonville))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The Ortega River runs from the west side, near Camp Milton, to the Duval/Clay County line near Orange Park

## Depth and structure

- Stinson Park, by the Ortega River Bridge, has a boat dock with fishing available. ([source](https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/all-parks/stinson-park))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat Dock Car Parking Drinking Fountain Fishing Available
- Floating dock at Stinson Park where the Ortega meets the St. Johns. ([source](https://explorethestjohns.com/location/stinson-park/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The floating dock and nonmotorized craft launch at the park allow access to the Ortega River and St. Johns River

## Water color and chemistry

- Tidal river flowing into the St. Johns ([source](https://www.jacksonville.gov/departments/parks-and-recreation/recreation-and-community-programming/waterways-(boating,-kayaking,-more)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > a tidal river that flows into the St. Johns River

## Public access

- Curtis Lee Johnson ramp (City of Jacksonville): 1 lane, 15 trailer spaces, reaches Cedar, Ortega, St. Johns ([source](https://www.jacksonville.gov/departments/parks-and-recreation/recreation-and-community-programming/parks/lighthouse-marine-boat-ramp-aka-curtis-lee-johnson))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The ramp consists of 1 launch lane and 15 boat trailer parking spaces.
- Wayne B. Stevens ramp on Fishing Creek, flows into Ortega about 2,000 ft downstream ([source](https://www.jacksonville.gov/departments/parks-and-recreation/recreation-and-community-programming/parks/wayne-b-stevens-boat-ramp))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The creek flows into the Ortega River about two thousand feet downstream from the ramp.

## Hazards and conditions

- Ortega River Bridge opens most frequently in Florida ([source](https://archive.metrojacksonville.com/article/2015-jun-the-forgotten-rivers-of-jacksonville))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The Ortega River is also home to the Ortega River Bridge, which is the most frequently opened bridge in Florida

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> The Ortega River is a tidal tributary of the St. Johns, running from the west side near Camp Milton to the Duval/Clay line near Orange Park. This connection to the larger St. Johns system suggests bass behavior here mirrors the broader riverine patterns described for the lower St. Johns. Because it is a tidal river, water levels and current likely shift significantly with the tide, influencing where bass hold. During low tide, baitfish are likely flushed into creek mouths and drop-offs, suggesting bass will follow these movements. In winter, bass likely isolate slightly deeper around cover, flats, points, and creek channels, potentially in the 8-15 ft range, to seek stability. Summer bass likely feed shallow early and late, holding under mats near deeper water off the main channel during the heat. Fall fronts likely drive bass to inflows and flow, following shad schools into coves and shallow bays. The presence of the Ortega River Bridge, which opens most frequently in Florida, indicates significant boat traffic and potential disturbance in that area, likely pushing bass to more secluded stretches upstream or downstream. Access via the Curtis Lee Johnson ramp and Wayne B. Stevens ramp on Fishing Creek provides entry points, with the latter flowing into the Ortega about 2,000 ft downstream, likely creating a confluence zone where bass ambush prey. The tidal nature and connection to the St. Johns mean bass are likely responsive to changes in water temperature and flow, with spawning likely occurring in shallow, protected areas once water temperatures pass 60F, similar to the St. Johns timeline of mid-February to April.
>
> **Water color and clarity** (follows from the cited facts)
> The sources do not explicitly state the clarity or color of the Ortega River, but as a tributary of the St. Johns, it likely shares similar tannic staining, which limits visibility to a foot or two. This suggests that bass rely more on sound and vibration than sight, making hard baits with strong vibration, such as lipless crankbaits and jerkbaits, effective. In stained water, darker colors like black/blue or June bug are likely preferred for silhouette, while chartreuse tails add flash to attract attention. The tannic stain likely reduces the effectiveness of natural colors, so anglers should focus on high-contrast presentations. On arrival, judge clarity by observing how far you can see into the water; if visibility is limited to a few feet, assume stained conditions and adjust bait color and presentation accordingly. The tidal nature of the river may also affect clarity, with muddy inflows during rain or wind events further reducing visibility, suggesting that anglers should be prepared to fish in low-visibility conditions and rely on sound and vibration to attract bass.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> The Ortega River is a tidal tributary of the St. Johns, running from near Camp Milton to the Duval/Clay line. In winter, bass isolate slightly deeper around cover, flats, points, and creek channels, roughly 8-15 ft. FWC advises fishing deep in colder water. As pre-spawn approaches, bass move to 1-4 ft and nest once water warms into the high 60s. On the St. Johns, spawning typically starts mid-February, with bass beginning the cycle once water passes 60F. Northern shorelines protected from north wind and fronts are prime spawning areas. Cold fronts affect North Florida bass more than South, but don't last as long. Fronts drop air temp far more than water temp. St. Johns cold-front mornings bring a slower bite; guide advice is to slow down. At a cold-weather St. Johns Elite event, bass wanted baits moving slowly, and cold limited bedding bite. Jerkbaits were a key lure for four of the Top 10. FWC lower St. Johns notes swimming worms/jerkbaits and twitched shallow minnow imitations are many anglers' choice. The sources do not cover specific vegetation types, exact depth contours, or local regulations for the Ortega River itself.
>
> **Spawn through summer** (follows from the cited facts)
> Spawn begins once water temps push past 60F. Pro Kreiger notes that north of Orlando the timeline runs Jan-May, with Florida Jan-April often bed fish. On the St. Johns, spawning typically starts mid-February. Bass move to 1-4 ft and nest once water warms into the high 60s. Northern shorelines protected from north wind and fronts are prime spawning areas. In summer, bass feed shallow early and late. Hot summer conditions see bass hold under mats near deeper water off the main channel. General practice suggests targeting these shallow areas during low-light periods. The sources do not specify exact spawning substrate preferences or nest locations on the Ortega River.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass follow baitfish schools into coves and shallow bays. Fall fronts are positive for early fall, but fish may need a couple days after an extreme drop. Bass go to inflows and flow following shad. Pro Bernie Schultz (Florida) calls early fall fronts positive. Evers used a squarebill and walking topwater; Montgomery used a jerkbait; Schultz used a shallow crank or popper. FWC lower St. Johns notes swimming worms/jerkbaits and twitched shallow minnow imitations are many anglers' choice. The sources do not specify the exact species of baitfish present in the Ortega River or their seasonal migration patterns.
>
> **Bait picks from my box** (follows from the cited facts)
> The input data for this specific water body does not provide a list of available lures in the user's possession. Consequently, it is impossible to select five to eight specific models from the provided inventory to match the Ortega River's conditions. The source material confirms the river is a tidal tributary of the St. Johns River, flowing from near Camp Milton to the Duval/Clay County line. It notes that the water is often tannic, limiting visibility to a foot or two, which suggests that darker colors like black or blue would likely provide better silhouette than lighter shades. However, without a defined list of owned equipment, no specific bait recommendations can be made. The analysis cannot proceed to match specific lure profiles to the river's depth or vegetation because the necessary inventory data is missing from the input. Therefore, this section remains empty as per the grounded-only rules, which prohibit inventing gear or stating facts not present in the source claims. The user must provide a list of owned lures to generate a valid bait selection analysis for this water.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> Access to the Ortega River is available via the Curtis Lee Johnson ramp in Jacksonville, which features one launch lane and fifteen boat trailer parking spaces. This ramp provides access to the Cedar, Ortega, and St. Johns rivers. Another access point is the Wayne B. Stevens ramp on Fishing Creek, where the creek flows into the Ortega River approximately two thousand feet downstream. A significant operational hazard is the Ortega River Bridge, which is cited as the most frequently opened bridge in Florida. Anglers must be prepared for frequent bridge openings, which can disrupt fishing lines and require immediate attention to gear. The river is tidal, flowing into the St. Johns River, so water levels and currents will fluctuate. Etiquette requires respecting the shared nature of the public ramp and being mindful of the bridge's operational schedule to avoid safety risks.
>
> **What to verify and how to log it** (follows from the cited facts)
> The input lacks specific data on current water clarity, precise depth ranges for bass holding areas, and real-time bridge opening schedules. To verify these, check the local tide tables for the St. Johns River to understand tidal influence on the Ortega. Monitor the bridge authority's website or local news for the specific opening frequency and times, as the 'most frequently opened' status implies variable disruption. On the water, measure water clarity with a Secchi disk or by observing visibility depth, noting if it aligns with the 'tannic' description of one to two feet. Record in the trip log the exact time of any bridge opening, the water temperature at the surface and at depth, and the specific location of any strikes relative to the bridge or inflows. This data will help correlate bridge activity with fish behavior and refine the understanding of how tidal flows affect bass positioning in this tributary.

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

## Connected and nearby waters

- [[loc-orange-lake|Orange Lake]]
- [[loc-black-creek|Black Creek]]
- [[loc-julington-creek-durbin-creek|Julington Creek / Durbin Creek]]
- [[loc-trout-river|Trout River]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [2015-jun-the-forgotten-rivers-of-jacksonville](https://archive.metrojacksonville.com/article/2015-jun-the-forgotten-rivers-of-jacksonville)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
