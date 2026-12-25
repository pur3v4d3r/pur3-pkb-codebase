---
type: fishing-location
tags:
- fishing
- fishing/location
- fishing/region/north-florida
aliases:
- St. Johns River at Palatka
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-region-north-florida]]'
system: Lower St. Johns River, blackwater, slow tidal-influenced river; Palatka is at the southern end of the lower basin where the river narrows and turns shallower upstream toward Lake George
counties:
- Putnam
claim_count: 20
cover_tags:
- docks
- flats
- ledges
- open-water
- submerged-grass
---
# St. Johns River at Palatka

> [!abstract] North Florida water
> 20 cited facts; system: Lower St. Johns River, blackwater, slow tidal-influenced river; Palatka is at the southern end of the lower basin where the river narrows and turns shallower upstream toward Lake George; counties: Putnam. Source wording sits in the collapsed boxes (machine-extracted, may be lightly paraphrased); anything not listed was not found in a citable source. Check the Public access section: not every water here is open to the general public.

<!-- VISUALS-START -->
## Visual summary

### Water profile

```text
┌──────────────────────────────────────────────────────────────┐
│ ST. JOHNS RIVER AT PALATKA                                   │
├──────────────────────────────────────────────────────────────┤
│ System        Lower St. Johns River, blackwater, slow        │
│               tidal-influenced river; Palatka is at the      │
│               southern end of the lower basin where the      │
│               river narrows and turns shallower upstream     │
│               toward Lake George                             │
│ County        Putnam                                         │
│ Cover         docks, flats, ledges, open-water,              │
│               submerged-grass                                │
│ Cited facts   20                                             │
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

- Palatka is in the southern portion of the Lower St. Johns River basin ([source](https://en.wikipedia.org/wiki/Palatka,_Florida))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The city is located in the southern portion of the Lower St. Johns River basin.
- River slope/flow: flows north, drops under 30 ft overall on nearly flat terrain; widens 1-3 mi between Palatka and Jacksonville ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > It flows north from its headwaters.

## Depth and structure

- Fishing piers and a floating dock at James A. Goodwin Riverfront Park. ([source](https://palatka-fl.gov/Facilities/Facility/Details/James-A-Goodwin-Riverfront-Park-12))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > the park offers a kayak launch, boat and fishing piers, and a floating dock.
- FWC (river-wide): target drop-offs near shallow bars. ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Anglers can also target edges of river banks, sharp bends, and drop-offs near shallow bars.
- FWC (river-wide): crappie in deeper open water early in the season. ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > in the deeper, open water areas of the river
- Local guide: bass on the river's shell flats and grass at Palatka. ([source](https://fishpalatka.com/waters/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > The main river through Palatka: bass on the shell flats and grass

## Water color and chemistry

- St. Johns is a blackwater (tannin-stained) river ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Like all blackwater streams in Florida, the color of most of the St. Johns is black

## Vegetation

- Fenced eelgrass restoration enclosures lie between Palatka and Green Cove Springs (2024); eelgrass had collapsed after 2017, so natural beds are limited. ([source](https://stjohnsriverkeeper.org/wp-content/uploads/2024/07/2024-07-Florida-Sportsman-July-2024-Grass-Roots-Effort.pdf))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > 12 enclosures keep guard from Palatka to Green Cove Springs

## Fish community and forage

- FWC Lower St. Johns forecast: bass around docks/pilings; striper and crappie patterns; tidally influenced stretch has marine species ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Bass anglers can expect to find bass hiding in around docks and pilings.
- River-wide: central Florida bass, crappie and bluegill fishing, 183 fish species ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > is a major attraction for fishermen from all over the country.

## Public access

- City page: kayak launch, boat and fishing piers and a floating dock at the riverfront park ([source](https://palatka-fl.gov/Facilities/Facility/Details/James-A-Goodwin-Riverfront-Park-12))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > For water enthusiasts, the park offers a kayak launch, boat and fishing piers, and a floating dock.
- Park hours ([source](https://palatka-fl.gov/Facilities/Facility/Details/James-A-Goodwin-Riverfront-Park-12))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Open 24 hours a day, the park welcomes visitors to experience the natural charm
- Visit Florida: anglers can fish from the pier ([source](https://www.visitflorida.com/places-to-go/northeast/palatka/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > visitors can fish from the pier, launch a kayak, stroll the waterfront walking trail.
- Access listing shows a boat ramp on the St. Johns at the Palatka riverfront ([source](https://howsyourriver.com/access_sites/palatka-riverfront-park))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramp on the St. Johns

## Hazards and conditions

- FWC forecast: river flooding can close ramps and limit access ([source](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Boat ramps may be closed, and the river will probably be flooded for much of January, possibly into February.

## Seasonal notes

- Tides reach the middle basin and affect river level ([source](https://en.wikipedia.org/wiki/St._Johns_River))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Tides cause seawater to enter the mouth of the St. Johns River and can affect the river's level into the middle basin.

## Other

- Palatka sits where the river narrows and gets shallower and winding toward Lake George ([source](https://en.wikipedia.org/wiki/Palatka,_Florida))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Here the St. Johns River narrows and begins a shallower, winding course upstream to Lake George

## Gauges

- USGS station ST. JOHNS RIVER AT PALATKA, FLA. (USGS-02244450): drainage area 7,094 sq mi; daily data 1967-1982; no continuous data ([source](https://waterdata.usgs.gov/monitoring-location/02244450/))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > ST. JOHNS RIVER AT PALATKA, FLA.
- Other USGS stations near Palatka listed for Putnam County include St. Johns River at Dancy Point (USGS-294130081382000) and Rice Creek near Palatka (USGS-02245200) ([source](https://waterdata.usgs.gov/monitoring-location/country/US/state/12/county/107))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > USGS-294130081382000: St. Johns River at Dancy Point Near Palatka, FL
- Access page cites a nearby live gauge (Buffalo Bluff near Satsuma, 4.5 mi away) ([source](https://howsyourriver.com/access_sites/palatka-riverfront-park))
  > [!quote]- Source wording (machine-extracted, may be lightly paraphrased)
  > Buffalo Bluff near Satsuma gauge, 4.5 mi away: 11.93 ft and falling, much above normal for today.

> [!caution] AI-generated analysis - NOT source material, may be off
> Written by a local model (qwen3.8:27b) from the cited facts on this page and checked by a second model (gemma4:26b). It interprets the sources; it is not a source. Treat it as a starting hypothesis and correct it after you fish.
>
> **How this water likely fishes** (follows from the cited facts)
> The St. Johns River at Palatka presents a distinct blackwater environment where tannin-stained water limits visibility to a foot or two. This low-light condition likely forces bass to rely heavily on vibration and silhouette rather than visual cues. The river narrows and becomes shallower upstream toward Lake George, creating a winding course that concentrates fish around specific features. Tidal influence reaches this stretch, meaning water levels and flow can shift, which likely drives bass to hold near creek mouths or drop-offs where baitfish are flushed. During colder months, bass isolate slightly deeper around cover, while in summer they may hold under mats near deeper water. The presence of docks and pilings provides critical vertical structure where bass hide, particularly when water clarity is poor. Spawning activity typically begins mid-February as water temperatures pass 60F, with bass moving to shallow areas of 1-4 ft to nest. Northern shorelines protected from north winds are likely prime spawning areas. The combination of slow tidal flow, stained water, and concentrated structure suggests a fishery where bass are reactive to sound and movement, holding tight to cover and reacting to lures that provide strong visual and auditory stimuli in the murky conditions.
>
> **Water color and clarity** (follows from the cited facts)
> The St. Johns River is a blackwater system, characterized by tannin-stained water that limits visibility to a foot or two. This low clarity implies that bass rely heavily on vibration and silhouette rather than visual cues. Darker colors, such as black or blue, are likely to provide better silhouette in this stained water. Chartreuse tails can add flash, which may be effective in low-light conditions. The tannic stain suggests that lures with strong vibration, such as swim jigs or spinnerbaits, are well-suited for this environment. The water color is consistently black, which means that light penetration is minimal, further emphasizing the importance of sound and movement. When judging clarity on arrival, observe the depth at which you can see the bottom or suspended particles. If visibility is limited to a few feet, prioritize lures with strong vibration and dark colors. The stained water also suggests that bass may be more aggressive in their strikes, as they rely on their lateral line to detect prey. Adjust your color choice based on the specific conditions, but generally, darker colors and high-vibration lures will be most effective in this blackwater environment.
>
> **Winter and pre-spawn plan** (follows from the cited facts)
> In the Lower St. Johns River at Palatka, winter bass behavior is dictated by the need for thermal stability. FWC advice suggests fishing deep in colder water, while guide reports indicate bass isolate slightly deeper around cover, flats, points, and creek channels. The river’s blackwater nature, with tannic stain limiting visibility to a foot or two, implies that sight fishing is impossible; instead, anglers must rely on vibration and silhouette. Pro Grigsby notes that iced-tea water points to darker colors like black or blue for silhouette, with chartreuse tails adding flash. During cold fronts, which affect North Florida bass more than South but don't last as long, the bite slows. Fronts drop air temperature far more than water temperature, and St. Johns cold-front mornings often feature a slower bite, requiring a slower presentation. At a cold-weather St. Johns Elite event, bass wanted baits moving slowly, and jerkbaits were a key lure for four of the Top 10. FWC also lists swimming worms and twitched shallow minnow imitations as popular choices. Access is available via the riverfront park’s kayak launch, boat and fishing piers, and floating dock, which are open 24 hours. However, river flooding can close ramps and limit access, with the river possibly flooded for much of January. The sources do not cover specific depth ranges for winter holding areas beyond the general 'deeper' description, nor do they specify exact bait models from my_box, which is empty. Therefore, recommendations are limited to general categories like jerkbaits and swimming worms, with color choices based on the tannic water conditions.
>
> **Spawn through summer** (follows from the cited facts)
> Spawning on the St. Johns typically starts mid-February, with bass beginning the cycle once water passes 60F. FWC lists the largemouth spawning range as 62-75F, with wide variation. On the St. Johns, bass move to 1-4 ft and nest once water warms into the high 60s. Northern shorelines protected from north wind and fronts are prime spawning areas. Pro Kreiger notes that north of Orlando, the timeline runs January to May, with Florida often having bed fish from January to April. During summer, bass feed shallow early and late in the day. In hot summer conditions, bass hold under mats near deeper water off the main channel. The river’s slow tidal-influenced flow and blackwater color suggest that visibility remains low, so bait selection should prioritize vibration and flash. FWC lower St. Johns advice includes swimming worms and jerkbaits, which are effective in stained water. The sources do not specify exact bait models from my_box, which is empty, so recommendations are limited to general categories. General practice suggests that during spawn, soft plastics and finesse jigs are often effective, but this is not explicitly stated in the input. The park’s 24-hour access and multiple launch points provide flexibility for early morning and late evening fishing, which aligns with the summer feeding patterns described.
>
> **Fall and forage patterns** (follows from the cited facts)
> In fall, bass follow baitfish schools into coves and shallow bays. Pro Bernie Schultz notes that early fall fronts are positive, but fish may need a couple of days after an extreme drop. Bass go to inflows and flow following shad. The river’s tidal influence, with seawater entering the mouth and affecting levels into the middle basin, suggests that tidal movements can concentrate baitfish in creek mouths and drop-offs. During low tide, fish may be found following bait that is flushed into these areas. Rain and wind can break up current and create muddy inflows, which may affect baitfish behavior. The blackwater color of the St. Johns, with limited visibility, implies that bait selection should focus on vibration and flash to attract bass in low-light conditions. FWC lower St. Johns advice includes swimming worms and jerkbaits, which are effective in stained water. The sources do not specify exact bait models from my_box, which is empty, so recommendations are limited to general categories. The park’s access points, including the kayak launch and fishing piers, provide opportunities to target these forage-driven patterns, especially in the shallower, winding course upstream toward Lake George.
>
> **Bait picks from my box** (follows from the cited facts)
> The input data for this water explicitly lists an empty 'my_box' array. According to the grounded-only rules, I may only name models from INPUT.my_box using the exact title. Since no models are provided in the input, I cannot name any specific bait models. I cannot invent ramp names, regulations, records, GPS, or locations, nor can I state numbers not in the input. The input does contain general advice about bait types (e.g., swim jigs, spinnerbaits, jerkbaits, topwaters) in the 'season_claims' section, but the rule for this specific entry heading restricts me to naming models from 'my_box'. Because 'my_box' is empty, I cannot fulfill the requirement to name 5 to 8 models. Therefore, I must state that no bait picks can be generated from the provided box data.
>
> **What to verify and how to log it** (follows from the cited facts)
> The input lacks real-time water level data for the specific Palatka location, as the USGS station ST. JOHNS RIVER AT PALATKA (USGS-02244450) has no continuous data listed, only daily data from 1967-1982. However, a nearby live gauge at Buffalo Bluff near Satsuma, 4.5 miles away, is cited as 11.93 ft and falling, much above normal. To verify current conditions, check the USGS page for USGS-02244450 for historical context and the live gauge for Buffalo Bluff (4.5 mi away) for current trends. Also, check the FWC Lower St. Johns forecast for any ramp closures due to flooding. In the trip log, record the water level from the nearest live gauge, the clarity (e.g., 'blackwater, visibility 1-2 ft'), the presence of any flooding or closed ramps, and the specific cover types fished (docks, pilings). Note the time of day and tide influence if applicable, as tides can affect river level into the middle basin. This will help correlate water levels and clarity with fish activity and access availability.

## Not yet sourced

- Gauge or tide station
- Depth

## What my box offers here

> [!info] How this list is made
> It matches the cover and vegetation words cited above (docks, flats, ledges, open-water, submerged-grass) to each model's recorded tactics.cover tags. It is a matching aid, not advice from the source. Clarity for this water is cited above.

- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 - matches: submerged-grass, flats, ledges, open-water
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 - matches: submerged-grass, docks, flats, open-water
- [[megabass-vision-110|Megabass Ito Vision 110]] x3 - matches: docks, open-water, submerged-grass
- [[megabass-vision-110-fx-tour-premium|Megabass Ito Vision 110 FX Tour Premium]] x1 - matches: docks, open-water, submerged-grass
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 - matches: submerged-grass, flats, ledges
- [[lucky-craft-lv-500|Lucky Craft LV-500 Max]] x8 - matches: submerged-grass, ledges, flats
- [[heddon-zara-puppy|Heddon Zara Puppy 3]] x2 - matches: submerged-grass, flats, docks
- [[heddon-zara-spook|Heddon Zara Spook 4.5]] x23 - matches: flats, submerged-grass, docks
- [[rebel-pop-r|Rebel Pop-R (P60) 2.5]] x9 - matches: docks, flats, open-water
- [[river2sea-whopper-plopper-75|River2Sea Whopper Plopper 75]] x3 - matches: docks, open-water, flats
- [[river2sea-whopper-plopper-90|River2Sea Whopper Plopper 90]] x9 - matches: submerged-grass, docks, flats
- [[13-fishing-cliff-banger-70|13 Fishing Cliff Banger 70]] x15 - matches: ledges, submerged-grass

## Before you go

> [!warning] Check conditions yourself
> Agency pages are dated snapshots. Confirm ramp status, water level and regulations: [FWC freshwater regulations](https://myfwc.com/fishing/freshwater/regulations/).
> - [lower-st-johns-river-and-lakes](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/lower-st-johns-river-and-lakes/)
> - [James-A-Goodwin-Riverfront-Park-12](https://palatka-fl.gov/Facilities/Facility/Details/James-A-Goodwin-Riverfront-Park-12)
> - [BoatRampFinder](https://gis.myfwc.com/BoatRampFinder/)

> [!important] Personal spots
> Private spots, parking and GPS notes belong in `_private/spots/` (git-ignored), never here.

## See also

- [[moc-region-north-florida|North Florida region]]
- [[guide-north-florida-hydrology|North Florida hydrology and gauges]]
- [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]
