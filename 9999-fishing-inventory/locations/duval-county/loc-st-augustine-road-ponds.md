---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- St. Augustine Road Ponds
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Two FWC Fish Management Area ponds in Jacksonville (Duval Co.); pond origin (stormwater/borrow/purpose-built) not stated on any page read
counties:
- Duval
claim_count: 9
cover_tags:
- grass-edges
- shallow-grass
- submerged-grass
---
# St. Augustine Road Ponds

> [!abstract] North Florida water
> 9 cited facts; system: Two FWC Fish Management Area ponds in Jacksonville (Duval Co.); pond origin (stormwater/borrow/purpose-built) not stated on any page read; counties: Duval. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ ST. AUGUSTINE ROAD PONDS                                     │
├──────────────────────────────────────────────────────────────┤
│ System        Two FWC Fish Management Area ponds in          │
│               Jacksonville (Duval Co.); pond origin          │
│               (stormwater/borrow/purpose-built) not stated   │
│               on any page read                               │
│ County        Duval                                          │
│ Cover         grass-edges, shallow-grass, submerged-grass    │
│ Cited facts   9                                              │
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

- FWC lists North pond about 2.0 acres and South pond about 9.8 acres ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > St. Augustine Road ponds (North-2.0 acres, and South-9.8 acres)

## Depth and structure

- FMAs use fish feeders and attractors; aeration diffusers on several ponds; sterile grass carp/herbicide for vegetation ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Aeration systems have been installed on several fish management areas to reduce the potential for a fish kill.

## Fish community and forage

- Bluegill, channel catfish and largemouth bass in all Jacksonville-area FMA ponds ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Common Catches Bluegill, Channel Catfish and Largemouth Bass can be caught in all the Jacksonville area ponds.
- Sunshine bass are stocked in the South pond (and Hanna Park) ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sunshine bass are stocked in Hanna Park and St Augustine Road Pond south.
- Channel catfish of catchable size regularly stocked in small FMAs with heavy pressure ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > However, channel catfish of catchable size are regularly stocked in many small fish management areas where fishing pressure is intense.
- Open-water shad forage is what sunshine bass stocking exploits (general FMA statement) ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Some lakes that possess underutilized food sources, such as shad in open water, are stocked with fingerling sunshine bass produced at FWC hatcheries.

## Public access

- Gasoline motors barred on boats on these ponds ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Gasoline motors may not be used on boats.

## Other

- FWC defines an FMA as a pond, lake or other water body established for freshwater fish management, run with a local cooperator ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > A Fish Management Area (FMA) is a pond, lake or other body of water established for the management of freshwater fish.
- St. Augustine Road is one of 9 FWC-maintained Jacksonville-area ponds, all in Duval ([source](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > FWC maintains 9 ponds in the Jacksonville area.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> The St. Augustine Road system comprises two distinct basins: a compact North pond at 2.0 acres and a significantly larger South pond at 9.8 acres. Both are designated Fish Management Areas, implying active human intervention in their ecology. The species profile is mixed; while bluegill and channel catfish are common across all Jacksonville FMAs, the South pond specifically receives sunshine bass stockings. This distinction is critical because sunshine bass are targeted at open-water shad forage, suggesting the South pond likely supports a pelagic food web that the smaller North pond may lack. Largemouth bass are present in both, but their behavior will diverge based on these forage differences. In the South pond, bass may hold in open water or near aeration diffusers, which are installed to prevent fish kills and create oxygenated zones. In the North pond, bass are likely more dependent on perimeter cover and submerged vegetation, as the smaller surface area offers less open-water forage. The presence of sterile grass carp and herbicide use indicates that vegetation is managed rather than wild, meaning grass lines are likely sharp and defined rather than diffuse. This creates a binary environment: either clear open water or dense, managed grass. Bass here are likely ambush predators that exploit these sharp transitions. The lack of gasoline motors suggests a quieter environment, allowing bass to hold closer to shorelines and structure without the constant disturbance of boat traffic. This likely results in more aggressive strikes on well-presented baits, particularly near the managed grass edges and aeration points where forage concentrates.
>
> **Structure and cover to focus on** (follows from the cited facts)
> The primary cover types cited are managed grass lines, aeration diffusers, and fish feeders/attractors. The grass is likely the dominant feature, given the use of herbicides and sterile grass carp to control it. For hard baits, the grass edge is the critical zone. A squarebill crankbait like the Strike King KVD 1.5 Deep Diver Squarebill is ideal for working the lip right along the grass line, using its bill to deflect off the grass and create a natural escape pattern that triggers reaction strikes. Lipless crankbaits, such as the 6th Sense Quake Lipless Crankbait or the Lucky Craft LV-500 Max, offer variable depth control, allowing you to punch through the grass canopy or work just below it. The rattle in these lures adds sound, which is crucial in the potentially stained or murky water of a managed pond. Aeration diffusers are another key structure. These create localized oxygen and often attract baitfish. Working a jerkbait like the 6th Sense Jerkbait around the diffuser pipes can mimic a fleeing baitfish in the oxygenated water. Fish feeders and attractors, if present, are likely submerged or near-surface structures that concentrate forage. A topwater like the Megabass Pop-X 2.5 can be worked near these points to exploit the surface activity. The key is to match the bait’s action to the structure: squarebills for deflection off grass, lipless for penetration and sound, and jerkbaits for the vertical movement around diffusers.
>
> **Water color and clarity** (general bass-fishing practice)
> The sources do not explicitly state the water clarity or color of the St. Augustine Road ponds. However, the presence of aeration systems to prevent fish kills suggests the water may be prone to low oxygen, which can correlate with higher organic load and potential turbidity. The use of herbicides and sterile grass carp to manage vegetation implies that the water is not naturally clear but is actively managed to prevent excessive algal blooms or grass overgrowth. This suggests a water column that is likely stained or murky, particularly in the larger South pond where open-water shad forage is present. In such conditions, sound and vibration become more important than visual clarity. Baits with rattle chambers, like the 6th Sense Quake Lipless Crankbait or the Strike King Red Eyed Shad 2-TAP, are advantageous because they create a pressure wave that bass can detect even in low visibility. Darker colors, such as black/blue or June bug, are likely to provide better silhouette in stained water, as suggested by general practice for tannic or murky conditions. On arrival, judge the clarity by observing how far you can see into the water column. If visibility is limited to a few feet, prioritize baits with strong sound and vibration. If the water is clearer, you can use more natural colors and rely more on visual presentation. The aeration diffusers may also create localized clear zones, so adjust your bait choice based on the specific micro-environment you are fishing.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> The St. Augustine Road system consists of two distinct basins: the North pond at 2.0 acres and the South pond at 9.8 acres. Both are FWC Fish Management Areas in Duval County, stocked with largemouth bass, bluegill, and channel catfish. The South pond specifically receives sunshine bass, which FWC notes exploit open-water shad forage. In winter, bass typically isolate slightly deeper around cover, flats, or points. While specific depth ranges for these ponds are not cited, general guidance suggests fish hold in deeper water during cold periods. Pre-spawn activity begins as water temperatures approach the 60F threshold, with spawning typically starting mid-February in the region. Northern shorelines protected from north winds are prime areas for bedding activity. Cold fronts in North Florida drop air temperature significantly more than water temperature, often resulting in slower bites on the mornings following a front. Anglers should slow down their presentation, using baits that move slowly or have subtle action. The sources do not specify exact vegetation types or ramp names for these ponds, nor do they detail specific local regulations beyond the ban on gasoline motors. Access is limited to non-motorized boats or shore fishing. The presence of aeration systems on several FMAs suggests an effort to maintain water quality, which likely supports fish health during winter. For pre-spawn, focus on the edges of the South pond where shad may be present, and the North pond’s smaller size may concentrate fish near the shore. Use lures that mimic shad or small forage, such as the Strike King Red Eyed Shad or 13 Fishing Magic Man 65, which are effective in various conditions. The lack of specific depth data means anglers should experiment with different depths to find the fish.
>
> **Spawn through summer** (follows from the cited facts)
> Spawning in the St. Augustine Road ponds likely begins once water temperatures pass 60F, typically in mid-February to early spring. Northern shorelines are prime spawning areas due to protection from north winds. During the spawn, bass move to shallow water, often 1-4 feet deep, to nest. The South pond’s larger size may provide more stable temperatures, while the North pond’s smaller area may warm faster. Summer bass feed shallow early and late in the day, holding under mats near deeper water off the main channel during hot periods. The presence of sunshine bass in the South pond suggests an open-water forage base, which may influence largemouth bass behavior. General practice indicates that bass are less active during the heat of the day, so early morning and evening are the best times to fish. The sources do not specify exact vegetation types, but the use of sterile grass carp and herbicides for vegetation management suggests that some grass is present. Anglers should focus on the edges of the ponds where bass may be holding near cover. Use lures that mimic small forage, such as the Megabass Pop-X 2.5 or River2Sea Whopper Plopper 110, which are effective in shallow water. The lack of specific depth data means anglers should experiment with different depths to find the fish. The presence of aeration systems may help maintain water quality, which is important during the summer months.
>
> **Fall and forage patterns** (follows from the cited facts)
> In the fall, bass in the St. Augustine Road ponds follow baitfish schools into coves and shallow bays. The South pond’s sunshine bass population, which exploits open-water shad, suggests that shad are a key forage species. Fall fronts can be positive for fishing, but fish may need a couple of days to adjust after an extreme temperature drop. Bass often move to inflows or areas with flow, following shad. The North pond’s smaller size may concentrate fish near the shore, while the South pond’s larger area may provide more open water for shad to school. General practice indicates that bass are more active in the fall as water temperatures cool, making it a good time to fish. The sources do not specify exact vegetation types, but the use of sterile grass carp and herbicides for vegetation management suggests that some grass is present. Anglers should focus on the edges of the ponds where bass may be holding near cover. Use lures that mimic shad or small forage, such as the Strike King KVD 1.5 Deep Diver Squarebill or 6th Sense Jerkbait, which are effective in various conditions. The lack of specific depth data means anglers should experiment with different depths to find the fish. The presence of aeration systems may help maintain water quality, which is important during the fall months.
>
> **Bait picks from my box** (follows from the cited facts)
> The South pond’s 9.8 acres and stocked Sunshine bass suggest open-water forage exploitation, while the North pond’s 2.0 acres likely concentrates bass near cover. For the South pond, the Strike King KVD 1.5 Deep Diver Squarebill is a fixed-dive option for grass edges, working steadily to probe submerged vegetation where bass hold. The 6th Sense Jerkbait (unidentified; Provoke 106 family candidate) fits pre-spawn and fall patterns, twitching along grass edges to trigger reaction strikes. In the North pond, where space is tighter, the 13 Fishing Magic Man 65 offers variable countdown depth control, allowing precise presentation over submerged grass without getting hung. The 6th Sense Quake Lipless Crankbait adds rattle noise, useful in stained water where visibility is limited, and its variable depth lets you adjust to bass holding near grass edges. The Lucky Craft LV-500 Max, with a 15-foot max depth, is ideal for probing deeper submerged grass in the South pond during pre-spawn or winter. The Strike King Red Eyed Shad 2-TAP provides rattle and variable depth, fitting summer and fall patterns where bass feed shallow early and late. The Megabass Pop-X 2.5 is a topwater option for spawn and post-spawn, popping over shallow grass to attract aggressive bass. The River2Sea Whopper Plopper 110, with its propeller tail, works well in pre-spawn and spawn phases, creating a distinct gurgle that draws bass from submerged grass. Each bait matches the cover and depth profiles implied by the ponds’ sizes and stocking regimes, allowing targeted presentations based on seasonal bass behavior.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> Gasoline motors are barred on boats in these ponds, so access is limited to paddle craft or shore fishing. The ponds are FWC Fish Management Areas, meaning they are maintained with local cooperators, and aeration systems may be present to prevent fish kills. Vegetation is managed via sterile grass carp or herbicide, which suggests grass edges may be sparse or controlled. Anglers should note that channel catfish of catchable size are regularly stocked in high-pressure areas, so expect competition. Etiquette includes respecting the no-motor rule and being mindful of other anglers, as these are small, managed bodies of water. The North pond’s 2.0 acres and South pond’s 9.8 acres mean limited space, so spacing out and avoiding congestion is key. Aeration diffusers may create noise or bubbles, which could affect bite patterns, so adjust presentations accordingly. Always check local FWC pages for current stocking schedules and any temporary restrictions, as management practices can change. The ponds’ origin (stormwater, borrow, or purpose-built) is not stated, so assume they are managed for fish health rather than natural habitat.
>
> **What to verify and how to log it** (general bass-fishing practice)
> INPUT lacks specific water clarity, exact depth profiles, and current vegetation density. On the water, measure depth at key points (grass edges, open water) and note clarity (e.g., stained, clear) to refine bait depth choices. Check FWC agency pages for real-time stocking reports and aeration status, as these affect bass behavior. Log each trip with date, water temp, bait used, depth fished, and catch rate. Record whether bass were holding near grass edges or open water, and note any aeration activity. Track seasonal patterns: pre-spawn (Jan-April) for bed fish, summer for shallow feeding, and fall for baitfish following. If water is tannic, log visibility limits and adjust bait colors (darker for silhouette). Note any front-related changes in bite, as cold fronts can slow activity. This data will help identify which baits work best in specific conditions and improve future trip planning.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (grass-edges, shallow-grass, submerged-grass) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is not cited, so check the water color before choosing colors (see [[guide-north-florida-water-types|North Florida water types]]).

- [[strike-king-kvd-1-5-deep-squarebill|Strike King KVD 1.5 Deep Diver Squarebill]] x20 - matches: grass-edges, submerged-grass
- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 - matches: grass-edges, submerged-grass
- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 - matches: submerged-grass, grass-edges
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 - matches: grass-edges, submerged-grass
- [[lucky-craft-lv-500|Lucky Craft LV-500 Max]] x8 - matches: submerged-grass, grass-edges
- [[strike-king-red-eyed-shad|Strike King Red Eyed Shad]] x21 - matches: submerged-grass, grass-edges
- [[strike-king-red-eyed-shad-2tap|Strike King Red Eyed Shad 2-TAP]] x7 - matches: submerged-grass, grass-edges
- [[megabass-pop-x|Megabass Pop-X 2.5]] x3 - matches: shallow-grass, grass-edges
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 - matches: shallow-grass, submerged-grass
- [[river2sea-whopper-plopper-90|River2Sea Whopper Plopper 90]] x9 - matches: shallow-grass, submerged-grass
- [[13-fishing-cliff-banger-70|13 Fishing Cliff Banger 70]] x15 - matches: submerged-grass
- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: shallow-grass

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [nc](https://myfwc.com/fishing/freshwater/sites-forecasts/nc)
> - [fw-jacksonvillemap.pdf](https://myfwc.com/media/32465/fw-jacksonvillemap.pdf)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
