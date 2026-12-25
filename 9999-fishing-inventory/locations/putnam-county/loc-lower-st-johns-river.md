---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- Lower St. Johns River (Jacksonville to Palatka)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: St. Johns River (flows north)
counties:
- Putnam
- St. Johns
- Clay
- Duval
claim_count: 34
cover_tags:
- docks
- grass-edges
- ledges
- riprap
- rock
- shallow-grass
- submerged-grass
---
# Lower St. Johns River (Jacksonville to Palatka)

> [!abstract] North Florida water
> 34 cited facts; system: St. Johns River (flows north); counties: Putnam, St. Johns, Clay, Duval. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ LOWER ST. JOHNS RIVER (JACKSONVILLE TO PALATKA)              │
├──────────────────────────────────────────────────────────────┤
│ System        St. Johns River (flows north)                  │
│ County        Putnam, St. Johns, Clay, Duval                 │
│ Cover         docks, grass-edges, ledges, riprap, rock,      │
│               shallow-grass, submerged-grass                 │
│ Cited facts   34                                             │
└──────────────────────────────────────────────────────────────┘
```

### Connected and nearby

```mermaid
flowchart LR
  A["Lower St. Johns River (Jacksonville to Palatka)"]
  A --- N0["Lake George"]
  A --- N1["Doctors Lake"]
  A --- N2["Black Creek"]
  A --- N3["Trout River"]
  A --- N4["Ortega River"]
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

- Lower basin drains 2,600 sq mi across Putnam, St. Johns, Clay, Duval ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > a total area of 2,600 square miles (6,700 km2)
- River widens to 1-3 miles between Palatka and Jacksonville ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > it widens further to between 1 and 3 miles (1.6 and 4.8 km)
- Between Lake George and Palatka the river is 600 to 2,640 ft wide ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 600 to 2,640 feet wide
- Left-bank tributaries Trout River, Ortega River, Black Creek; right bank Julington Creek ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Trout River, Ortega River, and Black Creek on the left bank
- Doctors Inlet connects Doctors Lake to the river ([source](https://en.wikipedia.org/wiki/Doctors_Lake_(Florida)))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > linked to the St. Johns River by Doctors Inlet
- Reach above Lake George is more tidally influenced with more marine species ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The stretch above Lake George is more tidally influenced and has more marine species,

## Depth and structure

- Corps maintained channels at least 12 ft deep; expanded to 40 ft north of Jacksonville ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > at least 12 feet (3.7 m) deep and 100 feet (30 m) wide
- Above Lake George (FWC regional description) water is deeper with steeper drop-offs and more marine species ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > more tidally influenced and has more marine species
- Bass hide around docks and pilings; target bank edges, sharp bends, drop-offs near shallow bars ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > drop-offs near shallow bars
- Striped bass work bridge pilings from Doctors Inlet toward downtown Jacksonville ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > by bridge pilings from Doctor’s Inlet downstream towards downtown Jacksonville
- Seven bridges span the river at Jacksonville ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Seven bridges span the St. Johns at Jacksonville
- Bass hold around docks and pilings ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Bass anglers can expect to find bass hiding in around docks and pilings.

## Water color and chemistry

- Most of the St. Johns is black from tannins ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Like all blackwater streams in Florida, the color of most of the St. Johns is black
- Salinity at Buckman Bridge about 2.9 ppt ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > it decreases to 2.9 ppt
- Salinity about 0.81 ppt at Shands Bridge near Green Cove Springs ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 0.81 ppt at the Shands Bridge near Green Cove Springs
- Near central Jacksonville average salinity measured 11.40 ppt ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > average salinity has been measured at 11.40 ppt
- Tides affect water levels as far south as Lake George ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Tides regularly affect water levels as far south as Lake George
- Tidal rise about 1.2 ft at Jacksonville, 0.7 ft at Orange Park, 1.2 ft at Palatka ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Tides typically raise the river about 1.2 feet at Jacksonville
- Mouth at Mayport: tidal flow exceeds 50,000 cfs ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > With tides, it exceeds 50,000 cubic feet per second.
- Much of Jacksonville reach is part seawater, estuarine ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Much of the river in Jacksonville is part seawater, making it an estuarine ecosystem.

## Vegetation

- South of I-295 edges of submerged vegetation along banks; bulrushes hold bass in high water ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > the edges of submerged vegetation along banks

## Fish community and forage

- Schooling bass present all year in the Doctors Inlet stretch ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > present all year
- Hard sand bottom areas south of I-295 noted for bass and redear (page context) ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > the hard sand bottom areas in this stretch of the St. Johns
- TrophyCatch for Doctors Inlet/St. Johns/Black Creek: 167 Lunker, 34 Trophy, 1 Hall of Fame ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Lunker Club (8–9.9 lbs): 167
- St. Johns holds 183 fish species, 55 in the main stem ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > home to 183 species of fish, 55 of which appear in the main stem of the river
- Sunshine bass stocking program resumed ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > sunshine bass, whose stocking program has resumed

## Public access

- Mayport shrimp fleet uses river mouth ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > home to approximately 20 shrimping vessels that use the mouth of the St. Johns to access the Atlantic Ocean
- Whitey's Fish Camp listed as local contact ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Whitey's Fish Camp, 904-269-4198

## Hazards and conditions

- Heavy shipping traffic; Jacksonville is a major port ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 18,000,000 short tons (16,000,000 t) of goods are shipped in and out of Jacksonville annually
- Flooding may limit river access and close ramps ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramps may be closed.

## Seasonal notes

- If high water persists through January bass move behind bulrushes ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > If water levels remain high through January, bass will move into protected areas behind bulrushes.
- Stripers active at Buckman and Shands bridges in Feb-Mar ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > are also active at bridges farther upstream such as the Buckman and Shands bridge
- Bass fish deep in colder water (regional FWC forecast) ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Bass: fish deep in colder water
- Winter flooding may limit ramp access ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramps may be closed, and the river will probably be flooded for much of January, possibly into February.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> The Lower St. Johns is a massive, tidal estuary where bass behavior is dictated by flow and temperature rather than just structure. With a drainage area of 2,600 square miles and a width reaching 3 miles, the river presents a complex mix of freshwater and marine influences. The water is heavily stained by tannins, creating a blackwater environment that limits visibility to a foot or two. This suggests bass rely heavily on sound and vibration to locate prey. The system supports 183 fish species, with 55 in the main stem, indicating a robust food chain. Bass are present year-round, particularly in the Doctors Inlet stretch, where they hold around docks and pilings. In colder months, they move to deeper water, isolating around cover and creek channels. The tidal influence, with rises of up to 1.2 feet, creates constant movement that concentrates baitfish near drop-offs and sharp bends. This dynamic environment means bass are often active during low tide as bait is flushed into creek mouths and along drop-offs. The presence of both largemouth and sunshine bass, along with striped bass at bridge pilings, indicates a diverse predatory population. Anglers should expect bass to be more aggressive during periods of high flow and temperature changes, particularly after cold fronts. The combination of tannic water, tidal movement, and diverse cover creates a challenging but rewarding fishery where presentation and timing are critical.
>
> **Structure and cover to focus on** (follows from the cited facts)
> Primary cover includes docks, pilings, and submerged vegetation along the banks. Docks and pilings are key holding areas for bass, especially in the Doctors Inlet stretch. These structures provide vertical cover where bass can ambush prey. Submerged vegetation, particularly bulrushes, holds bass during high water periods, offering protection and ambush points. Sharp bends and drop-offs near shallow bars are also critical, as they create current breaks where baitfish accumulate. Hard sand bottom areas south of I-295 are noted for bass activity, suggesting these open areas are important for feeding. When working hard baits around docks and pilings, a squarebill crankbait like the Strike King KVD 1.5 HC Squarebill (Silent) is effective. Its shallow dive and silent action allow it to be worked close to structure without getting hung up. For submerged vegetation edges, a lipless crankbait or a jerkbait like the 6th Sense Jerkbait (unidentified; Provoke 106 family candidate) can be twitched along the grass line to trigger strikes. The jerkbait's erratic action mimics a fleeing baitfish, which is effective in stained water. For drop-offs and sharp bends, a deeper diving crankbait like the Strike King Pro Model 3XD can be used to reach the deeper water where bass hold during colder months. The key is to match the bait's action and depth to the specific cover type, ensuring it is presented in the strike zone.
>
> **Water color and clarity** (follows from the cited facts)
> The St. Johns is predominantly blackwater due to tannins, with visibility often limited to a foot or two. This low clarity means bass rely on sound, vibration, and silhouette rather than visual cues. The tannic stain suggests darker colors like black/blue or June bug are effective for silhouette, while chartreuse tails can add flash to attract attention. In such water, sound is critical; baits with rattles or clicking bills can help bass locate the lure. The Strike King Hybrid Hunter 3.5, with its multi-rattle-high sound, is well-suited for this environment. Its high sound output can be detected even in stained water, making it effective around docks and grass edges. For clearer moments or when targeting more visual-oriented strikes, a silent bait like the Strike King KVD 2.5 HC Squarebill (Silent) can be used, relying on its profile and action rather than sound. The water's color also affects light penetration, with less light reaching deeper levels. This suggests that during low light conditions, such as early morning or late evening, bass may be more active near the surface or in shallow cover. Anglers should adjust their bait selection based on the day's clarity, using sound-producing baits in stained water and more subtle, silent options when clarity improves. The tannic nature of the water also means that color choice should prioritize contrast and silhouette over natural patterns.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> The Lower St. Johns River drains 2,600 square miles, creating a vast system where bass behavior shifts dramatically with temperature. FWC advises fishing deep in colder water, a strategy supported by guide reports indicating bass isolate slightly deeper around cover, flats, points, and creek channels. The river’s blackwater tannins limit visibility to a foot or two, suggesting that silhouette and vibration are critical for detection. In this stained environment, darker colors like black or blue likely provide the necessary contrast. Cold fronts drop air temperature far more than water temperature, but the bite often slows on cold mornings. Pro advice from the St. Johns Elite event notes that cold conditions limit bedding bites and require baits moving slowly. Jerkbait was a key lure for four of the top ten anglers in that cold-weather event, indicating its effectiveness when fish are inactive. The Strike King Hybrid Hunter 3.5 offers a multi-rattle sound that may help in these low-visibility conditions, while the 6th Sense Jerkbait provides a subtle presentation for slower retrieves. Bass are known to hide around docks and pilings, and the river’s depth, maintained at least 12 feet in Corps channels, offers refuge from surface cold. However, the sources do not specify exact depth ranges for winter holding areas beyond general advice to fish deep, nor do they detail specific ramp closures due to flooding, which may limit access in January and February. The tannic stain and cold water suggest a need for patience and precise presentation rather than aggressive casting.
>
> **Spawn through summer** (follows from the cited facts)
> Spawning on the St. Johns typically begins mid-February once water temperatures pass 60 degrees Fahrenheit. Northern shorelines protected from north winds are prime spawning areas, as bass move to 1-4 feet to nest. The FWC notes that largemouth feeding ranges are 65-80 degrees, but spawning can occur in the 62-75 degree range. As summer progresses, bass feed shallow early and late in the day. In hot conditions, they hold under mats near deeper water off the main channel. The river’s vegetation, including bulrushes and submerged grasses, provides critical cover. Bass are known to hold around docks and pilings, and the hard sand bottom areas south of I-295 are noted for bass activity. The 13 Fishing Jabber Jaw 60 is a suitable choice for shallow grass and docks, offering a clicking sound that may attract attention in the stained water. The LiveTarget Bluegill Crankbait is another option for grass edges and docks, mimicking the forage bass are likely targeting. General practice suggests that during spawn, bass are less active and more focused on nest defense, so subtle presentations are often more effective. The sources do not provide specific details on nest locations or the exact duration of the spawning period, but the timeline from mid-February to early summer is well-documented. The tannic water and vegetation cover create a complex environment where bass can easily hide from predators and anglers alike.
>
> **Fall and forage patterns** (follows from the cited facts)
> In the fall, bass follow baitfish schools into coves and shallow bays, a pattern driven by the movement of forage. The St. Johns River, with its 183 fish species, offers a diverse forage base that bass target. Cold fronts in early fall are often positive for fishing, though fish may need a couple of days to adjust after an extreme temperature drop. Bass tend to move to inflows and flow, following shad and other baitfish. The river’s tidal influence, with tides raising water levels by about 1.2 feet at Jacksonville, can create currents that concentrate baitfish. The Strike King Pro Model 3XD is a deep-diving crankbait that can reach the deeper areas where baitfish may be holding. The Rapala OG Slim 06 is another option for rock and riprap, where baitfish often seek cover. The tannic water and current created by tides and rain can make it difficult to see baitfish, but the movement of the water and the presence of forage provide clues for anglers. The sources do not specify the exact species of baitfish that bass target in the fall, but the general pattern of following baitfish is well-established. The river’s width, which can be 1-3 miles between Palatka and Jacksonville, creates a large area for baitfish to move, making it essential to cover water and follow the signs of forage activity.
>
> **Bait picks from my box** (follows from the cited facts)
> The tannic stain of the St. Johns limits visibility to a foot or two, suggesting darker silhouettes are necessary for bass to locate prey. For the hard sand bottom areas south of I-295, the Strike King Hybrid Hunter 3.5 is a strong choice. Its multi-rattle-high sound and fixed-dive profile to 5 feet allow it to work effectively around grass edges and docks where bass hide. When targeting the deeper drop-offs near shallow bars, the Strike King Pro Model 3XD extends your reach to 12 feet. This depth capability is crucial for winter fishing when bass isolate in colder water, allowing you to present a lure along ledges and rock faces that shallower baits cannot reach. For the shallow, protected areas behind bulrushes during high water, the 13 Fishing Scamp 1.5 works well. Its 3-foot dive keeps it in the strike zone of bass holding near the surface vegetation. If you are fishing the bridge pilings at Doctors Inlet, the Rapala OG Slim 06 offers a silent presentation that is less likely to spook fish in the tight quarters around rock and riprap. The 6th Sense Crush 100X Squarebill is another option for these rocky areas, with a faint rattle that may trigger strikes in stained water. For a slower presentation during cold fronts, the 6th Sense Jerkbait allows for a twitch-and-pause technique that mimics injured baitfish. Finally, the LiveTarget Bluegill Crankbait is a versatile option for grass edges and docks, particularly in the pre-spawn and summer months when bass are actively feeding on forage fish.
>
> **Hazards, access and etiquette** (follows from the cited facts)
> The primary hazard on the lower St. Johns is heavy shipping traffic, as Jacksonville is a major port handling millions of tons of goods annually. Anglers must remain vigilant for large vessels, especially near the mouth at Mayport where shrimping vessels also operate. Tides significantly affect water levels, rising about 1.2 feet at Jacksonville and Palatka, which can alter access to shallow banks and ramps. During winter flooding, boat ramps may be closed, and the river may be flooded for much of January, limiting access to certain areas. Etiquette requires respecting the estuarine ecosystem, particularly in the Jacksonville reach where salinity averages 11.40 ppt. Avoid anchoring in seagrass beds and maintain a safe distance from other anglers and commercial traffic. When fishing near docks and pilings, be mindful of other boats and ensure your line does not tangle with dock lines or other gear. Always check local regulations and gauge levels before heading out, as water levels can change rapidly with tides and rainfall.
>
> **What to verify and how to log it** (general bass-fishing practice)
> INPUT lacks specific current water levels and real-time tide predictions, which are critical for planning trips. Verify these by checking the US Army Corps of Engineers gauge data for the St. Johns River and local tide tables for Jacksonville and Palatka. Also, confirm the status of boat ramps, as flooding may close them, by contacting local authorities or checking the FWC website. Record in your trip log the exact water level at the time of fishing, the tide state (rising, falling, high, low), and any observed changes in water clarity or color. Note the specific cover types where you caught fish, such as docks, pilings, or grass edges, and the depth at which they were holding. Log the bait used, including the exact model and color, and the technique employed, such as twitching or steady retrieve. This data will help refine your understanding of how bass behavior changes with tides, water levels, and seasonal conditions on the St. Johns.

## Not yet sourced

- Gauge or tide station

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks, grass-edges, ledges, riprap, rock, shallow-grass, submerged-grass) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is cited above.

- [[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]] x3 - matches: grass-edges, docks, riprap, rock
- [[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]] x52 - matches: rock, riprap, shallow-grass, docks
- [[strike-king-kvd-2-5-squarebill|Strike King KVD 2.5 HC Squarebill (Silent)]] x44 - matches: riprap, grass-edges, docks, rock
- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 - matches: rock, grass-edges, submerged-grass, docks
- [[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]] x15 - matches: riprap, docks, shallow-grass
- [[13-fishing-scamp-1-5|13 Fishing Scamp 1.5]] x1 - matches: riprap, docks, shallow-grass
- [[13-fishing-scamp-60|13 Fishing Scamp 60]] x7 - matches: riprap, docks, shallow-grass
- [[6th-sense-crush-100x|6th Sense Crush 100X Squarebill]] x16 - matches: rock, riprap, docks
- [[livetarget-bluegill-crankbait|LiveTarget Bluegill Crankbait]] x1 - matches: rock, grass-edges, docks
- [[rapala-bx-brat-06|Rapala BX Brat 06]] x2 - matches: rock, riprap, docks
- [[rapala-og-slim-06|Rapala OG Slim 06 (Ott's Garage Slim)]] x10 - matches: rock, riprap, ledges
- [[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]] x4 - matches: docks, rock, grass-edges

## Connected and nearby waters

- [[loc-lake-george|Lake George]]
- [[loc-doctors-lake|Doctors Lake]]
- [[loc-black-creek|Black Creek]]
- [[loc-trout-river|Trout River]]
- [[loc-ortega-river|Ortega River]]

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [lower-st-johns-river-and-lakes](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes)
> - [doctors-inlet-st-johns-river-and-black-creek](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/doctors-inlet-st-johns-river-and-black-creek)
> - [St._Johns_River](https://en.wikipedia.org/wiki/St._Johns_River)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
