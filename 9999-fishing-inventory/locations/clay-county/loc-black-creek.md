---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Black Creek
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: tributary of St. Johns River
counties:
- Clay
claim_count: 16
cover_tags:
- grass-edges
- shallow-grass
- submerged-grass
---
# Black Creek

> [!abstract] North Florida water
> 16 cited facts; system: tributary of St. Johns River; counties: Clay. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ BLACK CREEK                                                  │
├──────────────────────────────────────────────────────────────┤
│ System        tributary of St. Johns River                   │
│ County        Clay                                           │
│ Cover         grass-edges, shallow-grass, submerged-grass    │
│ Cited facts   16                                             │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Black Creek"]
  A --- N0["Kingsley Lake"]
  A --- N1["Julington Creek / Durbin Creek"]
  A --- N2["Trout River"]
  A --- N3["Ortega River"]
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

- Main stem 13.0 miles from forks to mouth ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > is 13.0 miles (20.9 km) long
- North Fork runs 14 miles ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > It runs 14 miles (23 km) northward
- Middleburg grew at military road crossing, cotton port until 1860 railroad ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Middleburg became a cotton-shipping port until the Florida Railroad reached Alachua County in 1860
- Forms where North and South Forks meet at Middleburg ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > on the east side of MIddleburg
- Enters St. Johns about 3 miles north of Green Cove Springs ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Enters the St. Johns River about 3 miles north of Green Cove Springs
- North Fork arises from Kingsley Lake outflow; South Fork from lakes in Camp Blanding starting at Stevens Lake ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > South Fork: arises in three lakes in Camp Blanding, starting at Stevens Lake
- Peters Creek joins near mouth; Yellow Water Creek on North Fork ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Peters Creek joins just before the mouth.

## Depth and structure

- Black Creek is deep with vegetated shorelines ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Nearby Black Creek is deep with vegetated shorelines.
- High water pushes bass behind bulrushes and into wind-protected coves ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > bass will move into protected areas behind bulrushes and into wind-protected coves.

## Water color and chemistry

- Blackwater stream ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Black Creek is a blackwater stream.
- North Fork color up to 240 Pt-Co units ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > as high as 240 Platinum-Cobalt units

## Public access

- Black Creek Ravines Conservation Area (SJRWMD) along 2.7 miles of main stem ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Black Creek Ravines Conservation Area, a St. Johns River Water Management District site along 2.7 miles
- Main Street Boat Ramp on North Fork; Old Ferry Rd boat ramp ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Main Street Boat Ramp on the North Fork

## Hazards and conditions

- Slow speed/minimum wake zones on forks, Peters Creek, lower ramps ([source](https://en.wikipedia.org/wiki/Black_Creek_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > slow speed/minimum wake

## Seasonal notes

- Stripers may use Black Creek in summer if water cooler ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > During the summer heat, striped bass may utilize Black Creek if water temperatures are lower.
- Schooling bass year-round ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Schooling bass are present all year and redear are caught spring, summer and fall.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> Black Creek is a blackwater system where the North Fork, running 14 miles from Kingsley Lake, meets the South Fork at Middleburg before joining the St. Johns River. The main stem extends 13.0 miles to the mouth near Green Cove Springs. This network creates a complex habitat defined by deep channels and vegetated shorelines. The water is heavily stained, with the North Fork reaching 240 Platinum-Cobalt units, which suggests limited visibility for fish. Bass here are likely schooling year-round, a behavior consistent with the creek’s structure. During high water events, bass move into protected areas behind bulrushes and wind-protected coves, indicating they seek shelter from current and wind. The presence of stripers in summer, if water temperatures remain lower, adds a predatory dynamic that may influence bass movement. The connection to the St. Johns River means tidal and flow changes likely affect baitfish distribution, pushing bass toward inflows and drop-offs. The creek’s depth and vegetation provide refuge, but the tannic stain means bass rely more on sound and vibration than sight. This environment favors baits that create strong sensory cues, as visual detection is limited by the dark water. The seasonal presence of schooling bass suggests they are responsive to collective movement, making them likely to strike in groups when presented with the right trigger.
>
> **Structure and cover to focus on** (follows from the cited facts)
> The primary cover in Black Creek consists of bulrushes and vegetated shorelines, which serve as refuge during high water. Bass move behind these bulrushes and into wind-protected coves, making these areas critical for targeting. The creek’s depth and vegetated edges suggest that grass lines are key holding areas. For hard baits, a lipless crankbait like the 13 Fishing Magic Man 65 or the 6th Sense Quake Lipless Crankbait works well around these grass edges. The variable countdown depth allows anglers to adjust the bait’s position relative to the grass, ensuring it runs just above or through the vegetation. The rattle sound in the Quake model is particularly effective in the stained water, as it provides a strong auditory cue. A squarebill crankbait, such as the Strike King KVD 1.5 Deep Diver Squarebill, is suited for deeper grass edges and submerged grass, where it can maintain a consistent depth. The fixed dive of the squarebill helps it stay in the strike zone, while the lipless baits offer more versatility in depth control. Jerkbait options like the 6th Sense Jerkbait are also effective, especially in pre-spawn and fall, when bass are more active. The jerkbait’s erratic movement mimics a wounded baitfish, triggering strikes from bass holding near the cover. Topwater baits like the Megabass Pop-X 2.5 or River2Sea Whopper Plopper 110 can be used during spawn and post-spawn, when bass are feeding near the surface. The popping sound and propeller noise of these baits are ideal for the low-visibility conditions, as they create a strong disturbance that attracts bass from the cover.
>
> **Water color and clarity** (follows from the cited facts)
> Black Creek is a blackwater stream, with the North Fork exhibiting color levels up to 240 Platinum-Cobalt units. This high level of tannic staining significantly limits visibility, likely to a foot or two, as noted in similar St. Johns River systems. The dark water color implies that bass rely heavily on sound, vibration, and silhouette rather than visual cues. For bait selection, darker colors such as black/blue or June bug are recommended to provide a strong silhouette against the stained background. Chartreuse tails can add flash, enhancing the bait’s visibility in the low-light conditions. The tannic stain also suggests that baits with strong sound profiles, such as lipless crankbaits with rattle cores or topwater baits with propeller noise, are more effective. The limited visibility means that anglers should focus on creating a strong sensory presence, as bass are less likely to see the bait clearly. On arrival, anglers can judge the water’s clarity by observing the depth at which the bottom is visible and the color of the water, which will likely be a dark brown or tea-like hue. The high color units indicate that the water is heavily stained, and this should inform bait choice and presentation speed, favoring slower retrieves and baits that create a strong disturbance.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> Black Creek’s blackwater character, with North Fork color reaching 240 Pt-Co units, suggests limited visibility likely restricts sight fishing. In winter, bass isolate slightly deeper around cover, flats, points, and creek channels, roughly 8-15 ft per summary. FWC advises fishing deep in colder water for bass on the lower St. Johns. Cold fronts affect North Florida bass more than South but don't last as long; fronts drop air temp far more than water temp. St. Johns cold-front mornings bring a slower bite, so guide advice is to slow down. At a cold-weather St. Johns Elite event, bass wanted baits moving slowly, and cold limited bedding bite. Jerkbait was a key lure for four of the Top 10 at that event. For pre-spawn, Lake Seminole bass are in prespawn at 58-63F, moving en masse to bedding at ~62F early morning. On the St. Johns, spawning typically starts mid-February once water passes 60F. Northern shorelines protected from north wind/fronts are prime spawning areas. Pro Kreiger notes north of Orlando the timeline runs Jan-May, with Florida Jan-April often bed fish. For stained water, Pro Grigsby points to darker colors like black/blue or June bug for silhouette, with chartreuse tails adding flash. Swim jigs or spinnerbaits work for stained water or current. In your box, the 6th Sense Jerkbait (unidentified; Provoke 106 family candidate) matches grass-edges and submerged-grass, recorded for pre-spawn and fall. The 13 Fishing Magic Man 65 lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, post-spawn, summer, fall, and winter. The Lucky Craft LV-500 Max lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, fall, and winter. The Strike King Red Eyed Shad 2-TAP lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The Strike King Red Eyed Shad lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The 13 Fishing Cliff Banger 70 crankbait matches submerged-grass, recorded for pre-spawn, summer, and fall. The 13 Fishing Jabber Jaw 60 crankbait matches shallow-grass, recorded for pre-spawn, spawn, post-spawn, and fall. The River2Sea Whopper Plopper 110 topwater matches shallow-grass and submerged-grass, recorded for pre-spawn, spawn, post-spawn, summer, and fall. The Megabass Pop-X 2.5 topwater matches shallow-grass and grass-edges, recorded for spawn, post-spawn, summer, and fall. The River2Sea Whopper Plopper 90 topwater matches shallow-grass and submerged-grass, recorded for post-spawn, summer, and fall. The Strike King KVD 1.5 Deep Diver Squarebill crankbait matches grass-edges and submerged-grass, recorded for fall. The 6th Sense Quake Lipless Crankbait matches grass-edges and submerged-grass, recorded for pre-spawn, post-spawn, summer, fall, and winter. The sources do not cover specific ramp names beyond Main Street Boat Ramp on North Fork and Old Ferry Rd boat ramp, or detailed regulations for Black Creek itself.
>
> **Spawn through summer** (follows from the cited facts)
> On the St. Johns, spawning typically starts mid-February; bass begin the cycle once water passes 60F. FWC lists largemouth feeding range 65-80F and spawning range 62-75F, noting feeding temps are preferred ranges with wide variation. St. Johns guide-style report: bass move to 1-4 ft and nest once water warms into high 60s. Northern shorelines protected from north wind/fronts are prime spawning areas. Pro Kreiger: north of Orlando the timeline runs Jan-May; Florida Jan-April often bed fish. In summer, bass feed shallow early and late. Hot summer: bass hold under mats near deeper water off main channel. Stripers may use Black Creek in summer if water cooler. Schooling bass are present all year, and redear are caught spring, summer, and fall. High water pushes bass behind bulrushes and into wind-protected coves. For stained water, Pro Grigsby points to darker colors like black/blue or June bug for silhouette, with chartreuse tails adding flash. Swim jigs or spinnerbaits work for stained water or current. In your box, the Megabass Pop-X 2.5 topwater matches shallow-grass and grass-edges, recorded for spawn, post-spawn, summer, and fall. The River2Sea Whopper Plopper 110 topwater matches shallow-grass and submerged-grass, recorded for pre-spawn, spawn, post-spawn, summer, and fall. The River2Sea Whopper Plopper 90 topwater matches shallow-grass and submerged-grass, recorded for post-spawn, summer, and fall. The 13 Fishing Magic Man 65 lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, post-spawn, summer, fall, and winter. The 6th Sense Quake Lipless Crankbait matches grass-edges and submerged-grass, recorded for pre-spawn, post-spawn, summer, fall, and winter. The Strike King Red Eyed Shad 2-TAP lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The Strike King Red Eyed Shad lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The 13 Fishing Cliff Banger 70 crankbait matches submerged-grass, recorded for pre-spawn, summer, and fall. The 13 Fishing Jabber Jaw 60 crankbait matches shallow-grass, recorded for pre-spawn, spawn, post-spawn, and fall. The Strike King KVD 1.5 Deep Diver Squarebill crankbait matches grass-edges and submerged-grass, recorded for fall. The 6th Sense Jerkbait (unidentified; Provoke 106 family candidate) matches grass-edges and submerged-grass, recorded for pre-spawn and fall. The Lucky Craft LV-500 Max lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, fall, and winter. The sources do not cover specific spawning habitat details for Black Creek beyond general St. Johns patterns, or summer-specific bait recommendations beyond general stained-water advice.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass follow baitfish schools into coves and shallow bays. Fall fronts: pro Bernie Schultz (Florida) calls early fall fronts positive; fish may need a couple days after an extreme drop; bass go to inflows/flow following shad. Fronts affect North Florida bass more than South but don't last as long; fronts drop air temp far more than water temp. St. Johns cold-front mornings bring a slower bite, so guide advice is to slow down. For stained water, Pro Grigsby points to darker colors like black/blue or June bug for silhouette, with chartreuse tails adding flash. Swim jigs or spinnerbaits work for stained water or current. In your box, the Strike King KVD 1.5 Deep Diver Squarebill crankbait matches grass-edges and submerged-grass, recorded for fall. The 6th Sense Jerkbait (unidentified; Provoke 106 family candidate) matches grass-edges and submerged-grass, recorded for pre-spawn and fall. The 13 Fishing Magic Man 65 lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, post-spawn, summer, fall, and winter. The 6th Sense Quake Lipless Crankbait matches grass-edges and submerged-grass, recorded for pre-spawn, post-spawn, summer, fall, and winter. The Lucky Craft LV-500 Max lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, fall, and winter. The Strike King Red Eyed Shad 2-TAP lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The Strike King Red Eyed Shad lipless crankbait matches submerged-grass and grass-edges, recorded for pre-spawn, summer, and fall. The Megabass Pop-X 2.5 topwater matches shallow-grass and grass-edges, recorded for spawn, post-spawn, summer, and fall. The River2Sea Whopper Plopper 110 topwater matches shallow-grass and submerged-grass, recorded for pre-spawn, spawn, post-spawn, summer, and fall. The River2Sea Whopper Plopper 90 topwater matches shallow-grass and submerged-grass, recorded for post-spawn, summer, and fall. The 13 Fishing Cliff Banger 70 crankbait matches submerged-grass, recorded for pre-spawn, summer, and fall. The 13 Fishing Jabber Jaw 60 crankbait matches shallow-grass, recorded for pre-spawn, spawn, post-spawn, and fall. The sources do not cover specific forage species for Black Creek beyond general shad references in fall front patterns, or detailed baitfish-driven patterns beyond general cove and shallow bay movement.
>
> **Bait picks from my box** (follows from the cited facts)
> Black Creek’s blackwater nature and high tannin levels suggest that visual clarity is limited, likely restricting sight to a foot or two. This environment favors baits that rely on vibration, flash, and silhouette rather than precise color matching. The Strike King KVD 1.5 Deep Diver Squarebill is a fixed-dive crankbait that works well along grass edges and submerged grass, particularly in fall when bass follow baitfish. Its fixed dive profile allows for consistent depth presentation near cover. The 6th Sense Jerkbait, a candidate for the Provoke 106 family, offers a fixed-dive action suited for pre-spawn and fall periods, targeting grass edges where schooling bass are present year-round. For variable depth control, the 13 Fishing Magic Man 65 lipless crankbait is versatile across pre-spawn, post-spawn, summer, fall, and winter, allowing anglers to adjust presentation depth based on water temperature and bass location. The 6th Sense Quake Lipless Crankbait adds a rattle sound, which is beneficial in stained water to attract attention from a distance. The Lucky Craft LV-500 Max, with a maximum depth of 15 feet, is ideal for pre-spawn, fall, and winter, reaching deeper areas where bass may hold during colder months. The Strike King Red Eyed Shad 2-TAP and Strike King Red Eyed Shad both feature rattle sounds and are effective in pre-spawn, summer, and fall, providing a lifelike action that mimics baitfish. For surface presentations, the Megabass Pop-X 2.5 is a popping topwater suitable for spawn, post-spawn, summer, and fall, creating a disturbance that attracts bass in shallow grass areas. The River2Sea Whopper Plopper 110 and River2Sea Whopper Plopper 90 offer propeller tail noise and glass bead sounds, effective in pre-spawn, spawn, post-spawn, summer, and fall, particularly in shallow grass and submerged grass where bass are feeding. These baits cover a range of depths and presentations, ensuring that anglers can adapt to changing conditions on Black Creek.

## Not yet sourced

- Gauge or tide station

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (grass-edges, shallow-grass, submerged-grass) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is cited above.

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

## Connected and nearby waters

- [[loc-kingsley-lake|Kingsley Lake]]
- [[loc-julington-creek-durbin-creek|Julington Creek / Durbin Creek]]
- [[loc-trout-river|Trout River]]
- [[loc-ortega-river|Ortega River]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [Black_Creek_(Florida)](https://en.wikipedia.org/wiki/Black_Creek_(Florida))
> - [doctors-inlet-st-johns-river-and-black-creek](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
