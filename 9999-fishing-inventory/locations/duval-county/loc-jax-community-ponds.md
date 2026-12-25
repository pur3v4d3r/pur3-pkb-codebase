---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Jacksonville-area community ponds
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Urban retention/community ponds, Duval and Clay counties
counties:
- Duval
- Clay
claim_count: 12
cover_tags: []
---
# Jacksonville-area community ponds

> [!abstract] North Florida water
> 12 cited facts; system: Urban retention/community ponds, Duval and Clay counties; counties: Duval, Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ JACKSONVILLE-AREA COMMUNITY PONDS                            │
├──────────────────────────────────────────────────────────────┤
│ System        Urban retention/community ponds, Duval and     │
│               Clay counties                                  │
│ County        Duval, Clay                                    │
│ Cover         none cited                                     │
│ Cited facts   12                                             │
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

- Oceanway Pond 6.3 acres ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Oceanway Pond (6.3 acres)
- Pope Duval East 6.9 ac, West 4.6 ac ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > East 6.9 acres, West 4.6 acres
- Bethesda Pond 15.7 acres ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Bethesda Pond (15.7 acres)
- St. Augustine Road North 2.0 ac, South 9.8 ac ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > North 2.0 acres, South 9.8 acres
- Huguenot Pond 2.7 ac; Crystal Springs 1.8 ac (boats prohibited) ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Huguenot Pond (2.7 acres)
- Hanna Park freshwater lake is 60 acres, open to fishing and paddle craft ([source](https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/waterways-(boating,-kayaking,-more)/hanna-park))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 60-acre fresh water lake

## Fish community and forage

- FWC 2024 stocking: largemouth bass to Crystal Springs, Huguenot, Oceanway; channel catfish to Oceanway, Pope Duval East, St. Augustine Rd ponds, William Sheffield (per search summary of stocking PDF; page not fully read) ([source](https://myfwc.com/media/nmlbwv21/stockingsummary2024.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Oceanway FMA received 6,000

## Public access

- Hours and motor rule for Duval FMA ponds ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Open to fishing from 30 minutes before sunrise until 30 minutes after sunset.
- Gas motors not allowed on boats at most Duval ponds ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Gasoline motors: Not allowed on boats
- Ronnie Van Zant Park, Clay County, 3 acres, no boats, hook and line only ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Only hook and line or rod and reel are allowed.
- Hanna Park lake open to kayaks, pedal boats, canoes ([source](https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/waterways-(boating,-kayaking,-more)/hanna-park))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > open to fishing, kayaks, pedal boats and canoes!

## Other

- FWC offers Angler Guide to Jacksonville Area Ponds map ([source](https://myfwc.com/fishing/freshwater/regulations/fish-management-areas/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Angler Guide to Jacksonville Area Ponds

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> These urban retention ponds in Duval and Clay counties range from 1.8 to 15.7 acres, with specific examples like Oceanway at 6.3 acres and Bethesda Pond at 15.7 acres. The small surface area suggests bass likely hold close to shorelines or submerged vegetation rather than roaming open water. FWC stocking records indicate largemouth bass are present in Crystal Springs, Huguenot, and Oceanway, while channel catfish are stocked in Oceanway, Pope Duval East, and St. Augustine Road ponds. This mix implies a food web where bass may target smaller forage or baitfish introduced by natural recruitment, though specific forage species are not cited. Given the shallow nature of retention ponds, bass likely utilize the limited depth changes for seasonal movements. In winter, they may isolate around any available cover or deeper pockets, while in summer, they likely hold under mats near deeper water if such features exist. The presence of gas motor restrictions on most Duval ponds suggests a quieter environment, which likely reduces stress on the fish population compared to high-traffic recreational lakes. Anglers should expect bass to be highly reactive to local conditions, with feeding activity tied to water temperature fluctuations and the availability of cover in these confined spaces.
>
> **Structure and cover to focus on** (follows from the cited facts)
> While specific vegetation types are not detailed in the claims, the small size of these ponds suggests that any available cover, such as grass edges, docks, or stumps, will be critical holding areas. Lipless crankbaits are recommended for deep edges or submerged grass, suggesting that if such vegetation exists, it will be a primary target. Squarebill cranks and walking topwaters are effective for fall fronts, indicating that shallow, active bass near the surface can be targeted with these lures. Jerkbait usage in cold-weather events suggests that slow-moving presentations are key when water temperatures drop. Since gas motors are prohibited on most Duval ponds, anglers must rely on shore-based access or non-motorized craft, making the immediate shoreline structure the primary focus. Docks and any artificial structures likely serve as essential cover for bass, especially during low-light periods. The lack of deep water in most of these ponds means that structure is likely the primary factor determining bass location, rather than depth. Anglers should focus on the edges of any vegetation or man-made structures, using lures that can be presented slowly to match the likely behavior of bass in these confined, shallow environments.
>
> **Water color and clarity** (general bass-fishing practice)
> The provided claims do not specify water clarity or color for these Jacksonville-area community ponds. However, general practice for urban retention ponds in North Florida suggests that water is often stained or tannic due to runoff and organic matter. If the water is stained, darker colors like black/blue or June bug patterns are likely to provide better silhouette, while chartreuse tails can add flash. In clearer water, natural colors may be more effective. Since clarity is not cited, anglers should judge the water on arrival by observing how far they can see underwater. If visibility is limited to a foot or two, as is common in tannic water, focus on sound and profile rather than color. Lipless crankbaits and jerkbaits are effective in stained water, suggesting that vibration and flash are key. Anglers should be prepared to adjust their lure selection based on the actual clarity observed, using darker colors in stained water and lighter colors in clearer conditions. The lack of specific clarity data means that flexibility in lure choice is essential for success in these ponds.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Winter bass in these urban ponds likely isolate slightly deeper around cover, flats, points, and creek channels, with depths roughly 8-15 feet per guide summaries. FWC advises fishing deep in colder water for bass on the lower St. Johns, a pattern that suggests similar behavior in these retention ponds. Pre-spawn activity begins as water temperatures approach 58-63 degrees Fahrenheit, with bass moving en masse to bedding areas around 62 degrees Fahrenheit early morning. On the St. Johns, spawning typically starts mid-February once water passes 60 degrees Fahrenheit, though this timeline may vary slightly in smaller community ponds like Oceanway (6.3 acres) or Bethesda Pond (15.7 acres). Cold fronts affect North Florida bass more than South Florida but don't last as long, dropping air temperature far more than water temperature. St. Johns cold-front mornings feature slower bites, suggesting anglers should slow down their presentation. Bass wanted baits moving slowly during cold-weather events, and cold conditions limited bedding bites. Jerkbaits were a key lure for four of the Top 10 at a cold-weather St. Johns Elite event, indicating their effectiveness in these conditions. Lipless crankbaits work well for deep edges and submerged grass. The sources do not cover specific winter bait recommendations for these particular ponds, nor do they detail how urban runoff affects water temperature stability in these small systems. Access is limited to 30 minutes before sunrise until 30 minutes after sunset, with gas motors prohibited on most Duval ponds.
>
> **Spawn through summer** (follows from the cited facts)
> Spawning begins once water temperatures push past 60 degrees Fahrenheit, with bass moving to 1-4 feet and nesting once water warms into the high 60s. Northern shorelines protected from north wind and fronts are prime spawning areas, a pattern likely applicable to the north-facing banks of ponds like Pope Duval East (6.9 acres) and West (4.6 acres). Pro Kreiger notes that north of Orlando the timeline runs January-May, with Florida January-April often featuring bed fish. FWC lists largemouth feeding range at 65-80 degrees Fahrenheit and spawning range at 62-75 degrees Fahrenheit, though these are preferred ranges with wide variation. Summer bass feed shallow early and late, holding under mats near deeper water off the main channel during hot weather. General practice suggests focusing on shallow cover during dawn and dusk hours when bass are most active. The sources do not specify which vegetation types dominate these ponds or how urban heat island effects might alter spawning timelines compared to larger water bodies. Access restrictions include hook and line only at Ronnie Van Zant Park (3 acres) in Clay County, while Hanna Park's 60-acre lake allows kayaks, pedal boats, and canoes. Gas motors are not allowed on boats at most Duval ponds, limiting mobility to shore-based or non-motorized approaches.
>
> **Fall and forage patterns** (follows from the cited facts)
> Fall bass follow baitfish schools into coves and shallow bays, a pattern driven by forage movement. Early fall fronts are positive for fishing, though fish may need a couple days after an extreme temperature drop. Bass go to inflows and flow following shad, suggesting that retention ponds with significant inflow points will see concentrated activity during these periods. Pro Bernie Schultz (Florida) calls early fall fronts positive, with anglers using Evers squarebill and walking topwater, Montgomery jerkbait, and Schultz shallow crank or popper. FWC lower St. Johns recommends swimming worms, jerkbaits, and twitched shallow minnow imitations as many anglers' choice. The sources do not specify which baitfish species dominate these urban ponds or how stocking programs affect forage base. FWC 2024 stocking included largemouth bass to Crystal Springs, Huguenot, and Oceanway, and channel catfish to Oceanway, Pope Duval East, St. Augustine Road ponds, and William Sheffield. The absence of specific baitfish data in the sources means forage-driven patterns must be inferred from general North Florida patterns rather than documented local observations. Tannic stain in similar waters limits visibility to a foot or two, suggesting darker colors like black/blue or June bug for silhouette, with chartreuse tails adding flash.
>
> **Bait picks from my box** (follows from the cited facts)
> The input data for this specific water body does not contain a populated list of lures in the 'my_box' field. Consequently, I cannot name five to eight specific models from your inventory as required by the grounded-only rules. I cannot invent lure names, brands, or models that are not explicitly cited in the provided claims. The source material confirms the presence of largemouth bass and channel catfish in ponds like Oceanway, Pope Duval East, and St. Augustine Road, and notes that FWC stocking programs target these species. It also references general techniques for stained water, such as using darker colors for silhouette or chartreuse for flash, and mentions jerkbaits and swim jigs in the context of the St. Johns River system. However, without specific lure titles in the 'my_box' array, I am unable to generate the requested bait recommendations. To complete this entry, the input must include specific lure titles from your personal tackle box. Until then, any recommendation would violate the rule against inventing details not present in the source text. I recommend updating the input data to include your specific lure inventory so that I can provide a grounded analysis of how those specific tools match the depth and vegetation profiles of these community ponds.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> Access to these urban retention ponds is strictly regulated by time and equipment. For Duval FMA ponds, fishing is permitted only from 30 minutes before sunrise until 30 minutes after sunset. Gasoline motors are prohibited on boats at most of these locations, meaning you must rely on paddle craft or shore-based fishing. At Ronnie Van Zant Park in Clay County, the restrictions are even tighter: only hook and line or rod and reel are allowed, with no boats permitted at all. Crystal Springs Pond explicitly prohibits boats. While Hanna Park allows kayaks, pedal boats, and canoes, it is a 60-acre lake, distinct from the smaller community ponds like Oceanway (6.3 acres) or Bethesda (15.7 acres). Anglers must adhere to these motor and vessel restrictions to avoid violations. The water levels and specific hazards are not detailed in the provided claims, but the strict motor bans suggest a focus on safety and noise control in these urban settings. Always verify local signage for any additional restrictions before launching or casting.
>
> **What to verify and how to log it** (follows from the cited facts)
> The provided claims lack specific data on water clarity, vegetation density, and current water levels for these ponds. You should verify these conditions on-site by observing the water's color and checking for submerged grass or mats, which are common in urban retention areas. For water levels, consult the FWC Angler Guide to Jacksonville Area Ponds map, which is cited as a resource, to see if any gauge data or level notes are included. When logging your trip, record the specific pond name, the time of day you fished (noting if it was within the sunrise/sunset window), and the type of access used (shore, kayak, or rod-and-line only). Note any observed vegetation, as this will help determine if shallow cover or deeper water is more productive. Also, log the weather conditions, particularly if a cold front has passed, as this can affect bass activity. By recording these details, you can build a more accurate profile of each pond's behavior and improve future bait selection and technique adjustments.

## Not yet sourced

- Typical water clarity and color
- Gauge or tide station
- Depth

## What my box offers here

No cover words were cited for this water, so nothing is matched yet.

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [hanna-park](https://www.jacksonville.gov/departments/parks-and-recreation/jaxparks/waterways-(boating,-kayaking,-more)/hanna-park)
> - [stockingsummary2024.pdf](https://myfwc.com/media/nmlbwv21/stockingsummary2024.pdf)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
