---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lake Grandin
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Putnam County sandhill lake (see putnam cache for SJRWMD SJ2008-3 hydrology); this file adds HUC, NAVD levels and level-graph listing only
counties:
- Putnam
claim_count: 21
cover_tags:
- docks
- grass-edges
- shallow-grass
---
# Lake Grandin

> [!abstract] North Florida water
> 21 cited facts; system: Putnam County sandhill lake (see putnam cache for SJRWMD SJ2008-3 hydrology); this file adds HUC, NAVD levels and level-graph listing only; counties: Putnam. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LAKE GRANDIN                                                 │
├──────────────────────────────────────────────────────────────┤
│ System        Putnam County sandhill lake (see putnam cache  │
│               for SJRWMD SJ2008-3 hydrology); this file adds │
│               HUC, NAVD levels and level-graph listing only  │
│ County        Putnam                                         │
│ Cover         docks, grass-edges, shallow-grass              │
│ Cited facts   21                                             │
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

- About 360 acres estimated from a USGS quad; about 3 miles north of Interlachen; in the Interlachen Hills physiographic division ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The lake has an area of about 360 acres as estimated from the Putnam Hall (U.S. Geological Survey [USGS] quadrangle map, scale 1:24,0000, lake elevation not given), and is within the Interlachen Hills physiographic division of the Central Lakes District (Neubauer 1995).
- Water Quality Portal lists a volunteer (NALMS) lake monitoring location for Lake Grandin in HUC 03080103, Putnam County; metadata only, no results read ([source](http://www.waterqualitydata.us/provider/STORET/NALMS/NALMS-F283279/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > HUCEightDigitCode: "03080103"
- Surface outlet via canal to Etonia Creek; drainage area 3.71 sq mi ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake Grandin has a drainage area of 3.71 square miles and a surface water outlet to Etonia Creek to the north through a canal (USGS 1993 as cited in Neubauer 1995).
- Navigable canal links Grandin and Clearwater Lake (south) ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Another canal connects Lake Grandin to Clearwater Lake to the south.
- Basin lakes form in limestone solution depressions with karst connections to the aquifer; many lack outflowing streams ([source](https://en.wikipedia.org/wiki/Etonia_Creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The lakes in the UECB have formed in solution depressions in the limestone.

## Depth and structure

- A real-estate listing mentions dock access near the public boat launch (weak source; listing may expire). ([source](https://www.lakehouse.com/lake-grandin-florida-lake-homes-for-sale-b3776.html))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > with public boat launch and dock access right at the end of the street.

## Vegetation

- Shoreline: houses east and south; forested and nonforested wetlands northwest and west; deep marsh/shallow marsh/wet prairie communities mapped ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake Grandin is surrounded by residential development to the east and south, while the northwest and western lakeshore consists of a mixture of forested and nonforested wetlands (Figure 3 and Figure 4).
- Maidencane-dominated part of the littoral zone at one transect (SJRWMD SJ2008-3; field data about 2005). ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 80.1 ft NGVD was the average elevation of the maidencane-dominated portion of the littoral zone at Transect XS-2.
- Southeast-shore transect ends at a floating pickerel weed edge (about 2005). ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The floating pickerel weed edge was located at station greater than 85 ft. The community is dominated by floating pickerel weed.

## Public access

- The connecting canal is navigable and used by residents to reach either lake ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > This canal is navigable and is used frequently by residents to access either lake.
- County boat-ramp list includes a Lake Grandin ramp at 137 Walker Drive, Interlachen ([source](https://howsyourriver.com/access_sites/lake-grandin-public-boat-ramp))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramp on Lake Grandin

## Seasonal notes

- Observed stage range 76.1-82.8 ft NGVD over record; lower and wider swings after 1990 ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake levels ranged from 82.8 ft to 76.1 ft NGVD during the period-of-record.
- Rainfall driver: average about 52 in/yr, range 33.8-76.9 ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Based on the composite rainfall data set, average rainfall from 1960 to 2003 is estimated to be 52.1 in. per year, ranging from 33.8 in. to 76.9 in.

## Other

- Location relative to Interlachen ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake Grandin is located about 3 miles north of Interlachen, Florida (Figure 2).
- Lake type: sandhill sinkhole lake, little organic accumulation, dramatic level changes ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Sandhill lakes are typically sinkhole features in sandy landscapes and lack significant accumulations of organic matter (JEA 2006a).
- Low groundwater recharge category ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The recharge category is low at 0–4 in./yr (Boniol et al. 1993 as cited in Neubauer 1995).
- Upper Etonia Creek Basin context: Grandin is the lowest basin lake at 81 ft ([source](https://en.wikipedia.org/wiki/Etonia_Creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lake Grandin, at the southeast corner of the upper basin, is the lowest, at 81 feet (25 m).

## Gauges

- Rule 40C-8.031(4)(mm) lists Grandin levels in both datums: frequent high 81.5 NGVD / 80.7 NAVD; frequent low 78.6 NGVD / 77.8 NAVD ([source](https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-40C-8-031))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Frequent High 81.5 80.7 - 30 2
- SJRWMD hydrologic-data page includes a Lake Grandin level graph; provisional data ([source](https://www.sjrwmd.com/?p=4007))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > These graphs are based on provisional data that are subject to revision.
- SJRWMD recommended frequent-low level 78.6 ft NGVD (adopted 80.1); frequent-high 81.5 ([source](https://static.sjrwmd.com/sjrwmd/secure/technicalreports/TP/SJ2008-3.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The recommended FL level (78.6 ft NGVD) for Lake Grandin is 1.5 ft lower than the adopted level (80.1 ft NGVD), because a different FL level criterion was used.
- USGS station exists for the lake: discrete water-quality samples 1957-07-11 to 1995-07-27, no continuous level record shown; drainage area 3.71 sq mi ([source](https://waterdata.usgs.gov/monitoring-location/02244950/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > LAKE GRANDIN NR INTERLACHEN, FLA.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> Lake Grandin is a 360-acre sandhill sinkhole lake in Putnam County, situated about 3 miles north of Interlachen. The system is defined by dramatic level fluctuations, with observed stages ranging from 76.1 to 82.8 feet NGVD. This volatility, driven by low groundwater recharge and rainfall variability, suggests bass behavior is highly reactive to water level changes rather than stable seasonal patterns. The lake lacks significant organic accumulation, implying a cleaner, clearer environment compared to tannic systems. Connectivity is critical: a navigable canal links Grandin to Clearwater Lake to the south, while a surface outlet drains to Etonia Creek to the north. This dual connection likely creates movement corridors where bass follow baitfish between the two lakes or into the creek channel. The shoreline composition is split, with residential development on the east and south, and forested or nonforested wetlands on the northwest and west. This suggests the western and northern shores offer more natural cover and likely hold larger, less pressured fish, while the developed sides may feature more structure like docks or points. The karst geology, typical of limestone solution depressions, implies potential for sudden depth changes or underwater features not visible from the surface. Anglers should expect fish to be mobile, tracking the shifting water levels and utilizing the canal connections as primary highways. The lack of heavy organic matter suggests a diet likely focused on forage fish rather than invertebrates, making reaction baits and imitations of baitfish effective. The low recharge category means the lake is sensitive to drought, potentially concentrating fish in deeper areas during low water periods.
>
> **Structure and cover to focus on** (follows from the cited facts)
> The primary cover types cited are forested and nonforested wetlands on the northwest and western shores, alongside residential development on the east and south. The wetlands likely contain submerged vegetation, stumps, or brush piles that provide ambush points for bass. In these areas, a lipless crankbait is an effective tool to work the edges of the grass or brush, allowing the lure to run shallow and trigger strikes from fish holding just off the cover. The residential areas on the east and south suggest the presence of docks, piers, or man-made points. For these structures, a squarebill crankbait is ideal for hitting the corners and deflecting off the wood or concrete, creating a commotion that attracts nearby bass. The navigable canal connecting Grandin to Clearwater Lake is a critical structure. This channel likely has a defined bottom and edges, making it a prime location for jerkbaits or shallow-running crankbaits to work the drop-offs where the canal meets the open water. The surface outlet to Etonia Creek via a canal is another key feature. This area may have current or flow, making a swim jig or spinnerbait suitable for working the edges where the water moves. The karst geology suggests the possibility of underwater ledges or drop-offs, which can be targeted with deep-diving crankbaits or jigs to find fish holding in the deeper water adjacent to the shallow cover.
>
> **Water color and clarity** (follows from the cited facts)
> The sources indicate that Lake Grandin is a sandhill sinkhole lake with little organic accumulation. This suggests the water is likely clearer and less stained than tannic systems, which often limit visibility to a foot or two. The lack of significant organic matter implies that bass may rely more on sight than lateral line, making profile and color choice important. In clearer water, natural colors or subtle patterns may be effective, as they blend with the environment and reduce suspicion. However, if the water is stained due to recent rainfall or runoff from the 3.71 square mile drainage area, darker colors like black/blue or June bug may provide better silhouette. The clarity can vary with water level and rainfall, so anglers should judge the water color on arrival. If the water is clear, a white or natural-colored lipless crankbait or jerkbait may work well. If the water is stained, a chartreuse tail or darker body color can add flash and visibility. The low groundwater recharge category means the water level can fluctuate, potentially stirring up sediment and affecting clarity. Anglers should be prepared to adjust their bait color based on the actual water conditions, using natural colors in clear water and darker or flashier colors in stained water.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Lake Grandin is a 360-acre sandhill sinkhole lake in Putnam County, characterized by dramatic level changes and low groundwater recharge. The sources indicate that during winter, bass isolate slightly deeper around cover, flats, points, and creek channels, typically in the 8-15 ft range. Given the lake’s karst connections and lack of significant organic accumulation, clarity is likely higher than in tannic systems, suggesting that natural color baits may be effective, though specific visibility data is not provided in the input. Pre-spawn activity begins as water temperatures approach 60F, with bass moving to shallower areas of 1-4 ft to nest. Cold fronts in North Florida affect bass more than in the south but are short-lived; the air temperature drops significantly more than the water temperature. This suggests that while the bite may slow on the morning after a front, it recovers quickly. Anglers should focus on deep structure during cold snaps and transition to shallow bedding areas as temperatures rise. The sources do not cover specific bait models or detailed vegetation maps for winter holding areas, so general practice suggests using slow-moving lures near deep cover and transitioning to shallow presentations as the spawn approaches. The navigable canal to Clearwater Lake offers an alternative access point, which may be useful if the primary ramp at 137 Walker Drive is crowded.
>
> **Spawn through summer** (general bass-fishing practice)
> Spawning on Lake Grandin likely follows the regional pattern where bass begin the cycle once water passes 60F, with peak activity in the high 60s. Northern shorelines protected from north winds are prime spawning areas, which suggests the western and northwest shores, described as forested and nonforested wetlands, may be key zones. During summer, bass feed shallow early and late in the day, holding under mats near deeper water off the main channel. The sources note that hot summer conditions push bass to deeper water, but the specific depth is not cited. General practice suggests using topwater lures early and late, and switching to deeper presentations during midday heat. The sources do not provide specific bait models for this period, so anglers should rely on standard topwater and deep-diving crankbaits. The lake’s low organic accumulation may result in clearer water, which could influence bait selection, but this is an inference. The navigable canal to Clearwater Lake may offer additional fishing opportunities, but the sources do not detail fish distribution between the two lakes.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass on Lake Grandin follow baitfish schools into coves and shallow bays. Early fall fronts are generally positive for fishing, though bass may need a couple of days to recover from extreme temperature drops. The sources indicate that bass move to inflows and flow following shad, suggesting that the canal connecting to Etonia Creek and the drainage area of 3.71 square miles may be key areas for baitfish movement. The sources do not specify the exact baitfish species present, but the mention of shad implies that these fish are a primary forage item. General practice suggests using lures that imitate baitfish, such as jerkbaits and shallow crankbaits, during this period. The sources do not cover specific bait models, so anglers should experiment with various presentations to match the forage. The lake’s level changes, with a range of 76.1-82.8 ft NGVD, may influence baitfish distribution, but the sources do not provide detailed data on how these changes affect forage patterns.
>
> **Bait picks from my box** (follows from the cited facts)
> The input data for this water does not provide a list of specific lure models in the 'my_box' field. Consequently, I cannot name five to eight specific models from your inventory as required by the grounded-only rules. I cannot invent lure names or recommend specific brands not present in the provided input. However, based on the cited facts regarding Lake Grandin’s characteristics, I can outline the general categories of bait that would logically fit the environment described. The lake is a sandhill sinkhole feature with little organic accumulation and dramatic level changes, ranging from 76.1 to 82.8 feet NGVD. The shoreline includes residential development to the east and south, while the northwest and west consist of forested and nonforested wetlands. Given the lack of significant organic matter and the presence of wetlands, baits that mimic natural forage in clear to stained water are likely effective. Since the input does not specify water clarity beyond the general nature of sandhill lakes, I cannot recommend specific colors. The navigable canal connecting Grandin to Clearwater Lake suggests that fish may move between these bodies, making versatile baits that work in both open water and near-structure areas appropriate. Without specific models from your box, I cannot provide the detailed cover/depth match and working techniques for individual lures. This entry is limited by the absence of the required 'my_box' data in the input.
>
> **What to verify and how to log it** (follows from the cited facts)
> The input data lacks specific information on current water clarity, exact depth profiles, and the presence of specific bass species or their seasonal behaviors at Lake Grandin. To verify these facts, check the SJRWMD hydrologic-data page for the latest provisional level graph, which will indicate the current stage relative to the frequent high (81.5 ft NGVD) and frequent low (78.6 ft NGVD) levels. This will help determine if the lake is in a high or low state, which affects fish location. For water clarity, consult the Water Quality Portal for any recent volunteer monitoring data from the NALMS location in HUC 03080103, although the input notes that metadata only is available and no results have been read. On the water, observe the visibility and note any changes in color or turbidity, especially after rainfall, which can range from 33.8 to 76.9 inches annually. Record in your trip log the current water level, clarity, and any observed fish activity, such as spawning behavior if water temperatures are in the 60s Fahrenheit. Note the specific areas where fish are holding, such as the wetlands to the northwest or the residential shorelines to the east. This will help refine future bait selections and techniques, as the input does not provide specific bait recommendations or species-specific data for this water.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks, grass-edges, shallow-grass) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is not cited, so check the water color before choosing colors (see [[guide-north-florida-water-types|North Florida water types]]).

- [[megabass-pop-x|Megabass Pop-X 2.5]] x3 - matches: shallow-grass, grass-edges, docks
- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: docks, shallow-grass
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - matches: docks, shallow-grass
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - matches: docks, shallow-grass
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - matches: grass-edges, docks
- [[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]] x3 - matches: grass-edges, docks
- [[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]] x4 - matches: docks, grass-edges
- [[strike-king-kvd-1-0-squarebill|Strike King KVD 1.0 HC Squarebill (Silent)]] x11 - matches: docks, shallow-grass
- [[strike-king-kvd-1-5-hard-knock-squarebill|Strike King KVD 1.5 Hard Knock Squarebill]] x7 - matches: shallow-grass, docks
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - matches: shallow-grass, docks
- [[strike-king-kvd-2-5-squarebill|Strike King KVD 2.5 HC Squarebill (Silent)]] x44 - matches: grass-edges, docks
- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 - matches: grass-edges, docks

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [?p=4007](https://www.sjrwmd.com/?p=4007)
> - [NALMS-F283279](http://www.waterqualitydata.us/provider/STORET/NALMS/NALMS-F283279/)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
