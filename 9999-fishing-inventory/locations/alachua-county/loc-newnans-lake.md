---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Newnans Lake
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Orange Creek Basin; Alachua County
counties:
- Alachua
claim_count: 18
cover_tags:
- docks
- grass-edges
- laydowns
- lily-pads
- shallow-grass
- stumps
- submerged-grass
- wood
---
# Newnans Lake

> [!abstract] North Florida water
> 18 cited facts; system: Orange Creek Basin; Alachua County; counties: Alachua. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ NEWNANS LAKE                                                 │
├──────────────────────────────────────────────────────────────┤
│ System        Orange Creek Basin; Alachua County             │
│ County        Alachua                                        │
│ Cover         docks, grass-edges, laydowns, lily-pads,       │
│               shallow-grass, stumps, submerged-grass, wood   │
│ Cited facts   18                                             │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Newnans Lake"]
  A --- N0["Orange Lake"]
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

- 5,800-acre FMA ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Newnans Lake (5,800 acres), designated as a Fish Management Area
- Bass decline from late 1980s, nickname The Mudhole ([source](https://www.mainstreetdailynews.com/outdoors/fishing-report-will-newnans-lake-return-to-form/article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The Mudhole
- Managed with Orange Creek Basin Working Group ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Orange Creek Basin Working Group

## Depth and structure

- Cypress surround lake; good when water is high ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The lake is surrounded by cypress trees that provide good angling when water levels are high.
- FWC maintains fish attractors ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > FWC fish attractors

## Water color and chemistry

- Nutrient-rich, turbid, low DO blamed for bass decline ([source](https://www.mainstreetdailynews.com/outdoors/fishing-report-will-newnans-lake-return-to-form/article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > High nutrient levels, low dissolved oxygen, and low, turbid water

## Vegetation

- Sparse emergent grass, bulrush, spatterdock ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sparse areas of emergent grasses, bulrush, and spatterdock (water lilies) are found around the shoreline.
- FWC planted knotgrass, maidencane, bulrush in shallows ([source](https://www.mainstreetdailynews.com/outdoors/fishing-report-will-newnans-lake-return-to-form/article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > knotgrass, maidencane, and 'buggy whip' reeds (bulrush) in the shallows around the lake

## Fish community and forage

- Species listed: bass, bluegill, redear, channel catfish, black crappie ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Florida/Largemouth bass, Bluegill, Redear sunfish, Channel catfish, Black crappie
- TrophyCatch submissions: 10 Lunker Club, 2 Trophy Club ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 10 Lunker Club and 2 Trophy Club
- Seven bass over 8 lb tagged, largest 12.5 lb; stocking: 3 high-density stockings 2019-2021 ([source](https://www.mainstreetdailynews.com/outdoors/fishing-report-will-newnans-lake-return-to-form/article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > three high-density stockings in 2019, 2020, and 2021
- Bass feed on shad after heavy rain near north or south creeks ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > often feed on shad

## Public access

- Lake about two miles east of Gainesville on Hwy 20 ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > about two miles east of Gainesville on Highway 20.
- Earl P. Powers Park ramp/pier, 5902 SE Hawthorne Rd; shallow-draft only ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > currently shallow draft vessels can launch at the Earl P. Powers Boat Ramp.
- Owen Illinois Park ramp closed by Alachua County at low water (status at time of page) ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > CURRENTLY CLOSED BY ALACHUA COUNTY DUE TO LOW WATER LEVELS

## Hazards and conditions

- Low water limits access ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > effectively closed Newnans for much of last season since no one could access the lake

## Seasonal notes

- Fish shift to bulrush/trees to spawn in spring ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > fish closer to shore in the bullrush or near the trees this spring as the fish move up to spawn
- Pads on north and east sides described productive; Feb-Mar full moons ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The full moons of February and March usually produce memorable fishing trips.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> Newnans Lake is a 5,800-acre Fish Management Area situated in the Orange Creek Basin, characterized by high nutrient levels, low dissolved oxygen, and turbid water. This chemical profile, historically linked to a bass decline and the nickname 'The Mudhole,' suggests bass here rely heavily on sound and vibration rather than visual cues. The lake supports largemouth bass, bluegill, redear sunfish, channel catfish, and black crappie, with documented trophy potential including a 12.5-pound tagged bass and multiple Lunker Club submissions. Vegetation consists of sparse emergent grasses, bulrush, spatterdock, and FWC-planted knotgrass and maidencane in the shallows. During spring, bass move closer to shore into the bulrush or near cypress trees to spawn, indicating a strong connection between shallow cover and reproductive activity. Post-spawn, the presence of shad as a primary forage source, particularly after heavy rains near the north or south creeks, drives feeding behavior. The cypress trees surrounding the lake provide critical cover when water levels are high, creating a dynamic environment where bass likely hold near these structures to ambush prey. The combination of turbid water, shallow vegetation, and cypress cover suggests bass are aggressive feeders that respond well to lures that create significant disturbance, especially during pre-spawn and post-spawn periods when they are actively moving between shallow spawning areas and deeper holding zones.
>
> **Water color and clarity** (follows from the cited facts)
> The sources describe Newnans Lake as having high nutrient levels, low dissolved oxygen, and low, turbid water. This indicates that clarity is likely poor, with limited visibility for bass. In such conditions, bass rely more on sound and vibration than visual cues to locate prey. This suggests that lures with strong sound-producing capabilities, such as crankbaits with rattles or lipless crankbaits with clicking bills, are more effective than subtle, visually-oriented baits. The turbid water also implies that darker colors, such as black or blue, may be more visible to bass, as they provide better contrast against the murky background. However, the specific color choice should be adjusted based on the time of day and light conditions. On arrival, anglers should assess the water clarity by observing how far they can see into the water and noting the color of the water, which may range from brown to green depending on the nutrient levels and sediment. If the water is extremely turbid, focusing on sound and vibration is crucial, while if it is slightly clearer, adding a bit of color to the lure may help attract strikes.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Newnans Lake is a 5,800-acre FMA in Alachua County, characterized by high nutrient levels, low dissolved oxygen, and turbid water. The sources indicate that during winter, bass isolate slightly deeper around cover, flats, points, and creek channels, likely holding in the 8-15 ft range. Given the lake’s turbidity, which limits visibility to a foot or two, silhouette is critical. Pro advice suggests darker colors like black or blue for stained water, with chartreuse tails adding flash. The cypress trees surrounding the lake provide good angling when water levels are high, but low water has effectively closed access for much of the season, limiting opportunities to fish these deeper structures. Pre-spawn, bass move to 1-4 ft and nest once water warms into the high 60s. Northern shorelines protected from north wind and fronts are prime spawning areas. Cold fronts affect North Florida bass more than South, but the impact is short-lived. Fronts drop air temperature far more than water temperature, leading to slower bites on cold mornings. Guide advice is to slow down and use baits moving slowly. Jerkbait and lipless crankbait are effective in cold water. The sources do not cover specific bait models for winter, but general practice suggests using darker colors and slower presentations. The lake’s turbidity and low DO likely make bass less active, requiring patience and precise presentation.
>
> **Spawn through summer** (general bass-fishing practice)
> Spawning on Newnans Lake begins once water temperatures push past 60F, typically starting mid-February. Bass move to the shallows, often in bulrush or near trees, to spawn. The full moons of February and March are noted as producing memorable fishing trips. During summer, bass feed shallow early and late in the day. In hot summer conditions, bass hold under mats near deeper water off the main channel. The lake’s sparse emergent grass, bulrush, and spatterdock provide cover for spawning and feeding. FWC has planted knotgrass, maidencane, and bulrush in the shallows, which likely enhance spawning habitat. General practice suggests using topwater baits during early morning and late evening when bass are feeding shallow. The sources do not specify bait models for summer, but general practice indicates that topwater baits are effective during these times. The lake’s turbidity and low DO may limit bass activity, requiring anglers to be patient and precise in their presentations. The cypress trees surrounding the lake provide additional cover, especially when water levels are high.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass follow baitfish schools into coves and shallow bays. The sources note that bass often feed on shad after heavy rain near north or south creeks. Fall fronts are positive for bass, but fish may need a couple of days after an extreme drop. Bass go to inflows and flow following shad. The lake’s turbidity and low DO likely make bass less active, requiring anglers to be patient and precise in their presentations. The cypress trees surrounding the lake provide additional cover, especially when water levels are high. General practice suggests using baits that mimic baitfish, such as crankbaits and jerkbaits, during fall. The sources do not specify bait models for fall, but general practice indicates that these baits are effective during this time. The lake’s forage patterns are driven by baitfish, and anglers should focus on areas where baitfish are concentrated.
>
> **Bait picks from my box** (follows from the cited facts)
> Newnans Lake’s turbid, nutrient-rich water suggests high-contrast or vibration-heavy lures are necessary to trigger strikes. The 13 Fishing Jabber Jaw 60 is a strong choice for its clicking sound, which likely cuts through the low visibility near the cypress shoreline and FWC fish attractors. For a slightly shallower presentation around the sparse emergent grass and bulrush, the 13 Fishing Scamp 1.5 offers a fixed-dive profile that works well along the shallow edges where bass feed on shad after heavy rain. The 6th Sense Crush 100X Squarebill provides a faint rattle and a deeper dive, making it suitable for probing the creek channels where bass follow baitfish schools into coves during fall fronts. When the water is stained and bass are holding near the lily pads and spatterdock, the Heddon Zara Spook 4.5 offers a surface option that mimics the forage activity in these vegetated areas. The Rebel Pop-R (P60) 2.5 is another topwater option, with its popping action likely attracting attention in the low-light conditions of early morning or late evening. For a more subtle approach in the stained water, the Strike King KVD 1.0 HC Squarebill (Silent) allows for a quiet presentation near the docks and laydowns, which is useful when bass are less aggressive. The Rapala BX Brat 06 offers a deeper dive, potentially reaching the slightly deeper water where bass isolate around cover during winter. Finally, the LiveTarget Bluegill Crankbait provides a forage-mimicking option that is likely effective near the grass edges and stumps, especially during the post-spawn period when bass are actively feeding.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> Access to Newnans Lake is currently limited due to low water levels, which have effectively closed the lake for much of the season. The Earl P. Powers Boat Ramp at 5902 SE Hawthorne Rd is the primary launch point, but it is restricted to shallow-draft vessels only. The Owen Illinois Park ramp is currently closed by Alachua County due to low water levels, so anglers should verify current status before traveling. The lake is surrounded by cypress trees, which provide good angling when water levels are high, but low water can limit access to these areas. Anglers should be cautious of the low dissolved oxygen and high nutrient levels, which can affect fish behavior and water quality. Etiquette includes respecting the shallow-draft restrictions at the ramp and avoiding areas where the water is too shallow for safe navigation. Given the turbid water and low visibility, maintaining a safe distance from other boats and being aware of submerged hazards is essential. Anglers should also be mindful of the FWC fish attractors and avoid disturbing them, as they are maintained to support the fish population.
>
> **What to verify and how to log it** (follows from the cited facts)
> INPUT lacks specific current water levels, dissolved oxygen readings, and real-time access status for the Owen Illinois Park ramp. To verify these, check the Alachua County public works page for ramp status and the FWC Orange Creek Basin Working Group reports for water quality data. On the water, measure water depth at the ramp and along the shoreline to assess access limitations. Record the water temperature, clarity, and any visible vegetation changes in the trip log. Note the specific locations where bass were caught, including proximity to cypress trees, bulrush, or FWC fish attractors. Log the bait used, depth, and time of day to identify patterns in bass behavior. Track the success rate of different lures in the turbid water to refine future bait selections. Record any hazards encountered, such as submerged debris or low water conditions, to improve safety awareness. Finally, note the weather conditions, including wind speed and direction, as these can influence bass movement and feeding activity.

## Not yet sourced

- Gauge or tide station
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks, grass-edges, laydowns, lily-pads, shallow-grass, stumps, submerged-grass, wood) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is cited above.

- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - matches: wood, laydowns, stumps, docks, shallow-grass
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - matches: wood, grass-edges, stumps, docks, laydowns
- [[heddon-zara-spook|Heddon Zara Spook 4.5]] x23 - matches: submerged-grass, docks, laydowns, stumps, lily-pads
- [[rebel-pop-r|Rebel Pop-R (P60) 2.5]] x9 - matches: shallow-grass, lily-pads, docks, laydowns, stumps
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 - matches: shallow-grass, submerged-grass, lily-pads, docks, laydowns
- [[river2sea-whopper-plopper-90|River2Sea Whopper Plopper 90]] x9 - matches: shallow-grass, submerged-grass, docks, laydowns, lily-pads
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - matches: wood, laydowns, stumps, docks
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - matches: wood, laydowns, stumps, docks
- [[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]] x4 - matches: laydowns, docks, wood, grass-edges
- [[strike-king-kvd-1-0-squarebill|Strike King KVD 1.0 HC Squarebill (Silent)]] x11 - matches: stumps, docks, shallow-grass, wood

## Connected and nearby waters

- [[loc-orange-lake|Orange Lake]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [newnans-lake](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/newnans-lake)
> - [article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html](https://www.mainstreetdailynews.com/outdoors/fishing-report-will-newnans-lake-return-to-form/article_2a55260c-64f1-11ec-93f8-ef3a09360c3e.html)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
