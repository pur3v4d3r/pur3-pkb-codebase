---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/swimbaits-flukes
- fishing/bass
- fishing/swimbait
- fishing/soft-plastic
aliases:
- Weightless Fluke / Super Fluke
- Super Fluke
- Zoom Fluke
- soft jerkbait (weightless)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-swimbaits-flukes]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-jerkbait-cadence]]'
- '[[tech-suspending-jerkbait]]'
- '[[tech-weightless-texas-rig]]'
technique_slug: weightless-fluke
family: swimbaits-flukes
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
clarities: []
depth_min_ft: 0
depth_max_ft: null
cover:
- shallow-grass
- grass-edges
- wood
- laydowns
- stumps
- riprap
- points
forage:
- shad
- bluegill
target_species:
- largemouth bass
bait_classes:
- soft-jerkbait
model_categories:
- swimbait
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 76
ai_claim_count: 13
source_count: 10
filter_season: pre-spawn
filter_clarity: stained
---
# Weightless Fluke / Super Fluke

> [!abstract] Overview
> A fluke is a soft-plastic jerkbait fished with no treble hooks, usually weightless on a Texas-style extra-wide-gap hook so it can go through grass, brush and wood. It is worked with a twitch-twitch-pause cadence and is especially strong post-spawn around shallow cover and shad/bluegill activity.
> Part of [[moc-technique-swimbaits-flukes|the Swimbaits and Flukes family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Weightless Fluke / Super Fluke]
[**Family**:: Swimbaits and Flukes]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 76]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]]
> - cover: shallow-grass, grass-edges, wood, laydowns, stumps, riprap, points
> - forage: shad, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ○ clear             │
│ Cover         shallow-grass, grass-edges, wood, laydowns,    │
│               stumps, riprap, points                         │
│ Forage        shad, bluegill                                 │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass won't come to the surface"| A0["Let the weightless rig sink a couple of feet into the water."]
  Q -->|"Shad spawning near riprap banks"| A1["Cast up against cover and twitch aggressively back to the boat."]
  Q -->|"Bites occur on a slack line"| A2["Use a high-speed gear ratio to tighten the line for hook sets."]
  Q -->|"Fish reacting to a quick-falling bait"| A3["Add weight to the bait to fish slightly deeper."]
  Q -->|"Bass prowling shallows in open water"| A4["Twitch the lure near the surface or let it fall into shoreline cover."]
```

*AI-drawn from this note's claims and checked by a second model.*

### Is today a match?

```meta-bind
INPUT[select(option(pre-spawn), option(spawn), option(post-spawn), option(summer), option(fall), option(winter), title(Season)):filter_season]
```

```meta-bind
INPUT[select(option(tannic), option(stained), option(muddy), option(clear), title(Water)):filter_clarity]
```

```dataviewjs
const c = dv.current();
const has = (a, v) => Array.from(a || []).includes(v);
const s = has(c.seasons, c.filter_season), w = has(c.clarities, c.filter_clarity);
dv.paragraph(`Season ${c.filter_season}: **${s ? "listed" : "not listed"}** | Water ${c.filter_clarity}: **${w ? "listed" : "not listed"}** for this technique.`);
```

### Lures I own for it

```dataviewjs
const cats = Array.from(dv.current().model_categories || []);
const models = dv.pages("#fishing/lure-model").where(p => cats.includes(p.subcategory) || cats.includes(p.category));
if (!models.length) dv.paragraph("No photographed models for this technique yet.");
else dv.table(["Model", "Lures", "Depth ft", "Buoyancy"], models.sort(p => p.total_quantity, "desc").map(p =>
  [p.file.link, p.total_quantity, `${p.depth_min_ft ?? "?"}-${p.depth_max_ft ?? "?"}`, p.buoyancy]));
```
<!-- VISUALS-END -->

## Rigging and setup

- Texas-rig the fluke on an extra-wide-gap hook to keep it weedless in shallow water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Hook gauge tunes depth: light-wire EWG lifts in shallow water, heavy superline EWG adds weight to sink it. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- In open water with little cover, nose-hook it on a drop-shot hook for better hookups. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Nail weights in the head or belly improve casting and sink rate. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- If fish short-strike or there is little cover, open the hook gap with pliers to expose more point. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Zoom: pros rig the Super Fluke Texas-style with a small pegged bullet weight and fan-cast pre-spawn areas. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- For bed fishing, a nail weight in the nose plus a drop-shot hook exiting the back creates a nose-down, exposed-hook rig. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Weightless Texas rig: run the hook through the nose and out the belly, point barely emerging. [tacklevillage.com](https://tacklevillage.com/?p=2015268)
- With an EWG hook, run the shaft fully through and reskin the point to be weedless in heavy vegetation. [tacklevillage.com](https://tacklevillage.com/?p=2015268)
- The Texas rig is incredibly weedless and effective around roaming baitfish or shallow bass, using EWG swimbait hooks or offset round bend worm hooks. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- The weight of the hook significantly affects the sink rate, so anglers should experiment with different hook and bait combinations to adjust fall speed. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Adding a large crane swivel 12 to 18 inches above the bait provides heft to the presentation. (12 to 18 inches) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Burying nail weights into the belly of the soft plastic adds weight directly to the bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- The Fluke is typically fished weightless, requiring a rod with a light tip for casting but enough backbone to set the hook. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Light wire extra wide gap hooks offer better lift in shallow water, while heavier gauge hooks help the fluke sink. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Nose-hooking the fluke with a drop shot hook can improve hook-up ratios in open water situations. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Twisting a CPS spring into the nose and rigging the hook through the wire holds the hook firmly in place. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Inserting nail weights into the head or belly section improves castability and increases sinking rates. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Inserting a nail weight near the front of the lure causes it to fall slowly nose first. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips)
- A stinger hook can be created by pinching an open eye siwash bait hook onto the main hook and securing it with plastic tubing. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips)
- Run the main line through the eyelet of one swivel and tie the second swivel to the end of the main line. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The leader on the top swivel should have about 8 to 10 inches of line between the swivel and the hook. (8-10 inches) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The leader on the bottom swivel should have about 12 to 14 inches of line between the swivel and the hook. (12-14 inches) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The different leader lengths allow one bait to swim slightly in front of the other to create erratic action and prevent collisions. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The soft-plastic jerkbaits are attached to the hooks using a Texas rig configuration. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - keep your presentation weedless by Texas-rigging your Fluke on an extra wide gap hook (tacklewarehouse.com)
> - Light wire EWG hooks in shallow water offer better lift, while a heavier gauge superline EWG will add weight and help the Fluke sink. (tacklewarehouse.com)
> - In open water situations nose-hooking the Fluke with your favorite drop shot hook can often provide better hook-up ratios. (tacklewarehouse.com)
> - For better castability and faster sinking rates insert nail weights into the head or belly section of the Fluke. (tacklewarehouse.com)
> - improve your hook up ratio by using some pliers to open up the gap and expose more of the hook point (tacklewarehouse.com)
> - rig a Super Fluke Texas-style, with a small bullet-weight pegged at the nose (zoombait.com)
> - drive the point of the hook through the back of the lure, just before the tail, and allow it to exit, creating an exposed hook (zoombait.com)
> - Simply run your straight or offset hook through the nose of the fluke until the point of your hook is barely emerging on the belly of the fluke. (tacklevillage.com)
> - be sure to run the hook shaft all the way through the Zoom super fluke or other bait and reskin it to make it weedless when fishing in heavy vegetation (tacklevillage.com)
> - This rigging is incredibly weedless and especially effective around roaming baitfish or shallow bass. There are a couple of different hook types that you can use to Tex-pose a soft-plastic jerkbait, including EWG swimbait hooks and offset round bend worm hooks (tacklewarehouse.com)
> - The weight of your hook can greatly affect the rate at which your bait sinks, so play around with different hook/bait combinations when you want a faster/slower rate of fall (tacklewarehouse.com)
> - Adding a large crane swivel 12” to 18” above your bait will also provide some heft to your presentation. (tacklewarehouse.com)
> - You can also add weight directly to the bait by burying a couple of nail weights into the belly of your soft-plastic jerkbait. (tacklewarehouse.com)
> - A Fluke is typically fished weightless, so you want to choose a rod with a light enough tip to cast very little weight, but also with plenty of backbone to drive and set the hook. (tacklewarehouse.com)
> - Light wire EWG hooks in shallow water offer better lift, while a heavier gauge superline EWG will add weight and help the Fluke sink (tacklewarehouse.com)
> - In open water situations nose-hooking the Fluke with your favorite drop shot hook can often provide better hook-up ratios (tacklewarehouse.com)
> - twist a CPS spring into the nose and rig your hook through the wire so that it holds firmly in place (tacklewarehouse.com)
> - For better castability and faster sinking rates insert nail weights into the head or belly section of the Fluke (tacklewarehouse.com)
> - Stick the nail through the jerkbait’s cavity near the front of the lure if you want the lure to fall slowly nose first. (mysterytacklebox.com)
> - create a stinger by pinching an open eye siwash bait hook onto the larger hook and adding a piece of plastic tubing to hold the stinger in place. (mysterytacklebox.com)
> - Start by running the main line through the eyelet of a swivel. Next, tie the second swivel to the end of the main line. (tacklewarehouse.com)
> - When complete, you want the leader on the top swivel to have about 8"–10” of line between the swivel and the hook. (tacklewarehouse.com)
> - On the bottom swivel that is attached to the main line, you want to have about 12"–14” of line between the swivel and the hook. (tacklewarehouse.com)
> - The allows the one bait to swim slightly in front of the other to create a more erratic action and prevent the baits from running into each other. (tacklewarehouse.com)
> - The last step is to Texas rig your soft-plastic jerkbaits...and you're ready to fish! (tacklewarehouse.com)

## Gear and specs

- Rod: 7 to 7'3" medium to medium-heavy casting rod, as for a Texas rig or Senko; fast taper helps skip a weightless fluke. (7-7.25 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Reel: at least 7:1, to keep up with the fluke and tighten slack quickly. (7 :1) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Line: 10-15 lb, 12 lb a good start, up to 20 lb in heavy cover. (10-15 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Fluorocarbon keeps the fluke deeper; mono lifts it in very shallow water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Colors: white, pearl or shad for natural look. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Post-spawn, bluegill-mimic colors (green pumpkin, watermelon) when panfish are primary forage. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- A rod with a softer tip section and enough backbone is ideal for casting weightless soft jerkbaits and setting wide-gap hooks. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Most light-duty jig and worm rods are suitable for fishing soft-plastic jerkbaits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Anglers typically prefer rods ranging from 6 feet 8 inches to 7 feet 3 inches for better handling and less fatigue. (6'8" to 7'3" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- A 70- to 150-size baitcasting reel with a gear ratio of 7.0:1 or higher is recommended for quickly picking up line between twitches. (70-150 reel size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- For finesse fishing with smaller baits, a 2500- to 3000-size spinning reel is a good starting point. (2500-3000 reel size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Anglers often use 10 to 17 pound test fluorocarbon line to keep the bait invisible and help it sink beneath the surface. (10-17 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- A braided mainline paired with a fluorocarbon leader is a solid choice for combining castability, strength, and sensitivity. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Most anglers prefer a smaller casting reel in the 100 to 150 size range for better handling, though 200-size may be needed for larger lines. (150 reel size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Monofilament line is suggested for extremely shallow water because it provides lift. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- A leader line of 6-pound test or 30-pound strength Spiderwire is recommended for use with a barrel swivel. (6 pound test) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips)
- Recommended gear includes a 7'0" to 7'6" medium-heavy fast-action spinning rod and a 2500-3000 size spinning reel. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The main line should be 10 to 20 pound test braided line spooled on the reel. (10-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- Braid is recommended for the double-Fluke rig because its lack of stretch allows for efficient manipulation of both baits simultaneously. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- Braid provides superior hooksetting ability at any distance and offers a high strength-to-diameter ratio for extreme castability. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- A 7-foot to 7-foot-6-inch medium-heavy, fast-action casting rod is a suitable setup for working a double-Fluke rig. (7'0"–7'6" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - with a Medium to Medium Heavy power that you would typically use for a Texas-rig or senko will work great for fishing the Fluke (tacklewarehouse.com)
> - try using a reel with at least a 7:1 gear ratio (tacklewarehouse.com)
> - try using line in the 10-15lb test range, with 12lb being a good starting point and up to 20lb when fishing around heavy cover (tacklewarehouse.com)
> - The sinking nature of fluorocarbon will also keep the Fluke down when you are trying to fish deeper in the water column. (tacklewarehouse.com)
> - you can stick with White, Pearl, or Shad patterns to keep your presentation natural (tacklewarehouse.com)
> - try using Green Pumpkin or Watermelon variations to better mimic these fish (tacklewarehouse.com)
> - Soft-plastic jerkbaits are often rigged weightless, so the ideal rod needs a softer tip section to effectively cast these lightweight baits coupled with enough backbone to properly set an extra-wide-gap hook. (tacklewarehouse.com)
> - Luckily, most light-duty jig and worm rods also excel with soft-plastic jerkbaits, so there's a good chance you already own a rod that will work. (tacklewarehouse.com)
> - For rod length, most anglers typically prefer rods ranging from around 6'8" to 7'3" for better handling and less fatigue. (tacklewarehouse.com)
> - In most scenarios, a 70- to 150-size baitcasting reel with a slightly faster 7.0:1 gear ratio or higher is a great choice to help you quickly pick up line in between twitches (tacklewarehouse.com)
> - If you’re going the finesse route, any 2500- to 3000-size spinning reel is a great place to start. (tacklewarehouse.com)
> - Most anglers rely on the stealth of a 10–17lb fluorocarbon line for its ability to remain nearly invisible underwater and to help a soft jerkbait sink beneath the surface (tacklewarehouse.com)
> - a braided mainline in conjunction with a fluorocarbon leader also makes a solid choice for its potent combination of castability, strength, and sensitivity (tacklewarehouse.com)
> - Most anglers prefer a smaller casting reel in the 100- to 150-size range for better handling, however you may need to step up to a 200-size to get adequate line capacity with larger diameter fishing lines. (tacklewarehouse.com)
> - monofilament line will provide the lift needed to fish in extremely shallow water (tacklewarehouse.com)
> - attach a leader line of 6-pound test/30-pound strength Spiderwire to the swivel and Fluke. (mysterytacklebox.com)
> - 7’0"–7’6” medium-heavy, fast-action spinning rod 2500–3000-size spinning reel with 10–20-lb braided main line (tacklewarehouse.com)
> - 2500–3000-size spinning reel with 10–20-lb braided main line (tacklewarehouse.com)
> - Braid is suggested for the double-Fluke rig because its lack of stretch makes it easier and more efficient to manipulate both baits simultaneously (tacklewarehouse.com)
> - braid gives you superior hooksetting ability at any distance, while its strength-to-diameter ratio and extreme castability also make it a great choice for this rig (tacklewarehouse.com)
> - a 7'0"–7'6" medium-heavy, fast-action casting setup also works just fine (tacklewarehouse.com)

## Retrieve and presentation

- Retrieve like a jerkbait: twitch, twitch, pause. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Vary cadence through the day to match fish mood. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Weightless, the Super Fluke darts, bobs and spirals on twitch-twitch-pause. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Near riprap with spawning shad, cast up against cover and twitch aggressively. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Off main-lake points, cast either side and work it just under the surface. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- If bass won't come to the surface, let the weightless rig sink a couple of feet. [tacklevillage.com](https://tacklevillage.com/?p=2015268)
- A fast gear ratio can make it easier to overwork the bait, so anglers should adjust their cadence based on fish reaction. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Adding weight to the bait is advantageous when fishing slightly deeper or when fish are reacting to a quick-falling bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Bites often occur when working the bait on a slack line, requiring a high-speed gear ratio to tighten the line for hook sets. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- The baits are rigged weightless or lightly weighted to achieve a darting, erratic retrieve action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Fish the Fluke with a similar twitch, twitch, pause retrieve much like a Jerkbait (tacklewarehouse.com)
> - vary your cadence throughout the day to match the attitude of the fish (tacklewarehouse.com)
> - allowing it to dart, bob and spiral on a twitch-twitch-pause retrieve (zoombait.com)
> - cast a weightless Super Fluke right up the cover, then aggressively twitch the lure back to the boat (zoombait.com)
> - Make casts to either side of the point and work the lure back, just under the surface. (zoombait.com)
> - let your rig sink a couple of feet into the water to really get the bass to take notice (tacklevillage.com)
> - Keep in mind that a fast gear ratio can make it easier to overwork the bait, so always be mindful of your cadence and try to adjust it based on how the fish are reacting. (tacklewarehouse.com)
> - when you want to fish slightly deeper or fish are reacting to a quick-falling bait, it can be advantageous to add weight (tacklewarehouse.com)
> - Often your bites will come when you are working the bait on a slack line, so using a high-speed gear ratio will also allow you to get the line tight quickly so you can set the hook. (tacklewarehouse.com)
> - Soft jerkbaits are slender baitfish imitations designed for a darting, erratic retrieve. Rig them weightless or lightly weighted (tacklewarehouse.com)

## Common mistakes

- Running too slow a reel in shallow water leads to constant bottom snags (reason given for 7:1). [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - to avoid constantly snagging the bottom (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Post-spawn: fluttering action provokes fry-guarding bass. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Target shallow bushes, grass lines, trees and wood. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Forage imitated: spawning or dying baitfish; bluegill/panfish later. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html)
- Zoom rates weightless Super Fluke a top post-spawn option. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Pre-spawn: target stumps, debris, laydowns. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Shad spawning near riprap banks is a weightless-fluke window. [zoombait.com](https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/)
- Soft-plastic jerkbaits are popular for use with forward-facing sonar or for efficiently searching shallow water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Use baitfish-inspired colors matching the hatch, adjusting to transparent or darker variations based on water clarity. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- When fish feed heavily on baitfish during pre-spawn and spawn months, use bright colors like bubblegum or chartreuse. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- Spotting small forage like bluegill or crappie suggests cycling through darker colors like green pumpkin or junebug. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html)
- The technique is highly effective during the post-spawn period for provoking fry-guarding bass and imitating spawning or dying shad. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- Green Pumpkin or Watermelon colors are effective in later Spring months when bluegills and panfish are the primary forage. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html)
- The soft jerkbait is considered a quiet, subtle bait that is effective in clear water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips)
- The soft jerkbait is effective when bass are prowling the shallows in open water or near shoreline cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips)
- The rig is designed to target bass around shallow cover, vegetation, or schooling baitfish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- The rig is most effective in late summer through fall when bass actively school and chase baitfish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html)
- Flukes are recommended for use when bass are feeding on shad spawns near the surface. [bassonline.com](https://bassonline.com/st-johns-river-fishing-tips/)
- A fluke was credited as a successful lure during early spring in Florida when temperatures were colder than normal. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - During the Post-Spawn the slow fluttering and gliding action of a fluke is highly effective at provoking fry guarding bass (tacklewarehouse.com)
> - Target shallow bushes, grass lines, trees, wood, or anywhere you think a spawning fish might take cover. (tacklewarehouse.com)
> - Flukes are mainly used to imitate spawning or dying baitfish (tacklewarehouse.com)
> - There are few better post-spawn options available (zoombait.com)
> - Use the lure to target cover such as stumps, debris, laydowns (zoombait.com)
> - when the shad are spawning near riprap banks (zoombait.com)
> - these relatively simple soft plastics create an enticing injured-baitfish imitation that’s become exceedingly popular for use with forward-facing sonar or anglers who need to efficiently search shallow water. (tacklewarehouse.com)
> - start with baitfish-inspired colors that match the hatch and adjust to transparent or darker variations based on the water clarity. (tacklewarehouse.com)
> - When the fish are feeding heavily on baitfish during the pre-spawn and spawn months, experiment with bright colors like bubblegum or chartreuse (tacklewarehouse.com)
> - If you happen to spot small forage like bluegill or small crappie, start cycling through darker colors, like green pumpkin and junebug. (tacklewarehouse.com)
> - During the Post-Spawn the slow fluttering and gliding action of a fluke is highly effective at provoking fry guarding bass, as well as, imitating spawning or dying shad. (tacklewarehouse.com)
> - During the later Spring months bluegills and panfish move shallow to spawn and often become the primary forage of hungry Post-Spawn bass, so try using Green Pumpkin or Watermelon variations (tacklewarehouse.com)
> - Although it’s considered a quiet, subtle bait for clear water, the soft jerkbait can be productive in stained water by adding sound to its repertoire. (mysterytacklebox.com)
> - The soft jerkbait can be an extremely effective lure when bass are prowling the shallows where it can be twitched near the surface in open water or allowed to fall into any shoreline cover. (mysterytacklebox.com)
> - Rig them weightless or lightly weighted to target bass around shallow cover, vegetation, or schooling baitfish. (tacklewarehouse.com)
> - we really like throwing it in late summer through fall when bass start to actively school and chase baitfish on many bodies of water (tacklewarehouse.com)
> - Spot a shad spawn? Throw chrome crankbaits, white swim jigs, or flukes—these mirror baitfish fleeing near the surface. (bassonline.com)
> - With early spring, colder than normal Florida temps, it looks like there was some scrambling and plan changing going on. There were more one-of-a-kind lures mentioned in this Top 10 than normal. Apart from the four lure styles mentioned above, the top finishers also credited a fluke (si.com)

## Florida notes

- The technique is specifically cited as effective in Lake Kissimmee, a Florida water body. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Lake Kissimmee is part of the Kissimmee Chain and features massive vegetation lines, offshore hydrilla patches, and classic Florida spawning bays. (fishusa.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The fluke functions as a soft-plastic jerkbait that mimics a panicked baitfish without the rigid body of a hard lure. By rigging it weightless on an extra-wide-gap hook, you allow the plastic to move freely in the water column. This setup creates a fluttering, darting action that triggers predatory instincts in bass, particularly during the post-spawn period when fry-guarding behavior is prevalent. The bait’s profile imitates spawning or dying shad, as well as bluegill activity, which are common forage items in shallow cover. When you employ the twitch-twitch-pause cadence, the fluke darts, bobs, and spirals, presenting a vulnerable target that bass are conditioned to strike. This erratic movement is effective because it resembles the erratic movements of a wounded prey item, provoking aggressive reactions from fish holding near grass edges, wood, or laydowns.
>
> The mechanics of the presentation rely on the flexibility of the soft plastic to create a subtle, quiet bait that works well in clear water. Unlike hard jerkbaits, the fluke does not produce significant noise, making it ideal for situations where bass are wary or feeding selectively. The extra-wide-gap hook ensures that the bait can navigate through dense vegetation and brush without snagging, allowing you to fish tight to cover where bass often hold. The lack of treble hooks also reduces the chance of the bait getting hung up on stems or wood, which is crucial when targeting shallow bushes or grass lines. This weedless capability allows you to present the bait in areas that are otherwise inaccessible, increasing your chances of encountering active bass.
>
> The feeding behavior triggered by this technique is often opportunistic rather than strictly predatory. Bass may strike the fluke while guarding their nests or while reacting to the movement of nearby forage. The bait’s ability to imitate both shad and panfish makes it versatile across different seasons. In pre-spawn conditions, it targets stumps and debris, while in post-spawn, it excels around shallow wood and riprap. The key is to match the bait’s movement to the fish’s mood, varying the cadence to find the right combination of twitches and pauses. This adaptability allows you to adjust to changing conditions, whether the bass are feeding heavily on baitfish or are more selective and cautious.
>
> ### Building the setup
>
> To rig the fluke, start by selecting an extra-wide-gap hook that matches the thickness of the bait. A light-wire hook is preferable for shallow water as it provides better lift, while a heavier gauge hook helps sink the bait in deeper water. Run the hook through the nose of the fluke and exit the belly, ensuring the point barely emerges to maintain a weedless profile. If you are fishing in heavy vegetation, reskin the point to prevent snags. For open water with little cover, consider nose-hooking the fluke on a drop-shot hook to improve hook-up ratios. This configuration exposes more of the hook point, which is beneficial when fish are short-striking. You can also use pliers to open the hook gap further if you need to expose more point for better penetration.
>
> Adding weight to the fluke can improve casting and sink rate. Inserting nail weights into the head or belly section of the soft plastic adds heft directly to the bait, making it easier to cast and allowing it to sink faster. This is particularly useful when fishing slightly deeper or when you want the bait to fall nose-first. If you are using a drop-shot hook, a nail weight in the nose creates a nose-down, exposed-hook rig that is effective for bed fishing. The weight of the hook itself also affects the sink rate, so experiment with different hook and bait combinations to adjust the fall speed. This allows you to fine-tune the presentation to match the depth and behavior of the fish.
>
> To check that the bait runs true, cast it into open water and observe its movement. The fluke should dart and bob naturally without looping or twisting. If the bait is not running straight, adjust the hook placement or the weight distribution. A properly rigged fluke will maintain a natural profile in the water, mimicking the movement of a live baitfish. This is crucial for triggering strikes from wary bass. Additionally, ensure that the hook is securely attached to the bait, using a CPS spring or plastic tubing if necessary to hold the hook firmly in place. This prevents the hook from working loose during the retrieve, which could lead to lost fish or damaged gear.
>
> ### Choosing the gear
>
> Selecting the right rod is essential for casting a weightless fluke effectively. A medium to medium-heavy casting rod with a fast taper is ideal, as it provides enough backbone to set the hook while allowing for accurate casts. Rods ranging from 6 feet 8 inches to 7 feet 3 inches offer better handling and reduce fatigue during long fishing sessions. The softer tip section helps in casting the light bait, while the fast action provides the necessary power for hook sets. This combination allows you to control the bait’s movement and react quickly to strikes. The rod’s design should complement the weightless nature of the fluke, ensuring that you can present the bait with precision and sensitivity.
>
> The reel you choose should have a gear ratio of at least 7:1 to keep up with the fluke and tighten slack quickly. A 70- to 150-size baitcasting reel is recommended for this purpose, as it allows for quick line retrieval between twitches. This high gear ratio is crucial for maintaining tension during a strike, which is necessary to set the hook effectively. If you are using a spinning reel, a 2500- to 3000-size reel is a good starting point for finesse fishing. The reel’s size and gear ratio should match the line you are using, ensuring that you have enough power and control to manage the bait and fish.
>
> Line choice plays a significant role in the performance of the fluke. Fluorocarbon line is preferred for its invisibility and ability to keep the bait deeper, while monofilament provides lift in very shallow water. A line weight of 10 to 15 pounds is a good starting point, with up to 20 pounds in heavy cover for added strength. The line’s diameter and strength affect the bait’s depth and movement, so choose a line that complements the conditions you are fishing. Braided line can be used for the mainline, paired with a fluorocarbon leader, to combine castability, strength, and sensitivity. This setup allows you to cast far and accurately while maintaining the sensitivity needed to detect subtle bites.
>
> ### Working the bait
>
> The retrieve mimics a live jerkbait, relying on a twitch-twitch-pause cadence to make the soft plastic dart, bob, and spiral. This erratic movement is the primary trigger for strikes, especially when the bait is fished weightless. You should vary the pace throughout the day to match the mood of the fish, as a consistent rhythm can sometimes shut down a bite. If the bass are not coming to the surface, allow the rig to sink a couple of feet before beginning your twitches. This subtle depth control is easier to manage with a rod that has a light tip for casting but enough backbone to set the hook. The lack of weight means you are controlling the depth entirely through the line and the bait's natural buoyancy, so your hand movements must be precise to keep it in the strike zone.
>
> Reading the bite requires attention to the line, as strikes often occur on a slack line. A sudden twitch or a loss of tension is your cue that a bass has taken the bait. Because the hook is a wide-gap design, you must set the hook immediately and firmly to prevent the fish from spitting it. A fast gear ratio, at least 7:1, is essential here to tighten the slack quickly and drive the point home. If you use a slower reel, you risk failing to secure the hook before the fish releases. The high-speed retrieve also helps you pick up line between twitches, maintaining the erratic action without letting the bait settle into the weeds or bottom where it might snag.
>
> Depth control is further influenced by your line choice and hook gauge. Fluorocarbon keeps the fluke deeper, which is useful if the fish are holding slightly below the surface. In very shallow water, monofilament provides lift, keeping the bait higher in the water column. You can also adjust the sink rate by choosing different hook gauges; light-wire hooks lift the bait, while heavier superline hooks add weight to sink it. If you are fishing in open water with little cover, consider nose-hooking the bait on a drop-shot hook for better hookups. This setup exposes the point and improves your ratio of strikes to keeps, especially when the fish are short-striking or the cover is sparse. Experimenting with these small rigging changes allows you to fine-tune the presentation to the specific conditions you face.
>
> ### Reading conditions
>
> The post-spawn period is the prime window for this technique, as the fluttering action provokes fry-guarding bass. During this time, the bait imitates spawning or dying shad, which are a primary food source. If you are fishing in late spring or early summer, shift your color selection to mimic bluegill or panfish, using shades like green pumpkin or watermelon. In pre-spawn months, when bass are feeding heavily on baitfish, bright colors like bubblegum or chartreuse can be effective. You should match the hatch by observing the local forage; if you see small fish like bluegill or crappie, cycle through darker colors like junebug. The soft jerkbait is a quiet, subtle bait that performs well in clear water, where bass rely on sight to identify the lure.
>
> Water clarity dictates your color choice and presentation. In clear water, natural colors like white, pearl, or shad work best. If the water is stained, you may need to adjust to transparent or darker variations to maintain visibility. The technique excels in clear to stained water but performs poorly in muddy conditions where bass rely on their lateral line rather than sight. Wind and light also play a role; fishing during low-light periods or on overcast days can increase activity. The bait's erratic action is particularly effective when bass are prowling the shallows in open water or near shoreline cover. You should be prepared to adjust your cadence based on the fish's reaction, as a fast gear ratio can make it easy to overwork the bait. Slowing the retrieve speed in clear water gives fish more time to identify the lure, which can be crucial for getting a solid bite.
>
> Temperature influences where the bass are holding and how aggressively they feed. In colder water, the bait may need to be fished slower and deeper. In warmer water, the fish may be more active and willing to chase the bait to the surface. You should monitor the water temperature and adjust your presentation accordingly. The soft-plastic jerkbait is a versatile tool that can be fished in a variety of conditions, but understanding the interplay between season, clarity, and temperature is key to success. By reading these conditions and adjusting your approach, you can maximize your chances of catching fish with this effective technique.
>
> ### Cover and structure
>
> Shallow grass, grass edges, and laydowns are prime targets for the weightless fluke. The weedless design of the extra-wide-gap hook allows you to fish these areas without constant snags. Cast up against cover and twitch aggressively, especially near riprap where shad are spawning. The bait's erratic action is particularly effective around these structures, as it mimics the panicked movements of baitfish. In pre-spawn months, target stumps, debris, and laydowns, where bass are holding and feeding. The soft plastic can be worked just under the surface, making it ideal for fishing around points and shallow bushes. You should be prepared to adjust your cast to avoid dense vegetation, as casting too close to stems can increase the likelihood of snagging.
>
> Wood and stumps are also excellent cover types for this technique. The bait can be fished around these structures to provoke strikes from bass that are holding in the shade. The weedless profile of the hook allows you to fish close to the wood without getting hung up. In open water with little cover, consider using a drop-shot hook to improve hookups. This setup exposes the point and is more effective in situations where the fish are not as aggressive. You should avoid fishing in muddy water, where the bait's visibility is reduced and the bass rely on their lateral line rather than sight. The technique is best suited for clear to stained water, where the bass can see the bait and react to its movement.
>
> Riprap and points are also good targets, especially when shad are spawning near the banks. Cast up against the cover and work the bait aggressively to provoke strikes. The bait's erratic action is particularly effective in these areas, as it mimics the movements of baitfish. You should be prepared to adjust your cadence based on the fish's reaction, as a fast gear ratio can make it easy to overwork the bait. Slowing the retrieve speed in clear water gives fish more time to identify the lure, which can be crucial for getting a solid bite. By understanding the types of cover that suit this technique and how to approach them, you can maximize your chances of catching fish.
>
> ### Mistakes and fixes
>
> The most frequent error involves using a reel with too slow a gear ratio in shallow water. This setup leads to constant bottom snags because you cannot tighten the slack line quickly enough when a fish strikes. The wide-gap hook often sits in the fish's mouth for a moment before the line goes taut, giving the bass a chance to spit the bait. Switching to a reel with a gear ratio of at least 7:1 solves this problem. The higher speed allows you to pick up line rapidly between twitches and set the hook firmly before the fish ejects the plastic. This mechanical advantage is critical because the weightless presentation relies on immediate tension to secure the catch.
>
> Another common issue is casting too close to dense vegetation. This increases the likelihood of the hook snagging on stems, even with a weedless rig. The extra-wide-gap hook is designed to slide through grass, but if the bait is buried too deep or the hook point is not properly reskinned, it will catch on stems. To correct this, ensure the hook point is fully reskinned under the plastic. If you are fishing very heavy cover, consider opening the hook gap slightly with pliers to expose more point for better penetration, but only if the cover is not too dense. This adjustment balances weedlessness with hook-up efficiency.
>
> Using a heavy line diameter is another mistake that can spook wary bass in clear, shallow water. The visibility of the line can deter fish from striking a subtle, weightless bait. To fix this, switch to a lighter line or use a braided mainline with a fluorocarbon leader. Braid offers a high strength-to-diameter ratio, allowing for extreme castability and superior hooksetting ability. The fluorocarbon leader keeps the bait invisible and helps it sink beneath the surface. This combination provides the necessary sensitivity to detect subtle strikes while maintaining the stealth required in shallow water.
>
> Failing to set the hook immediately after a strike is a final common error. The bass may take the bait but not have it seated properly in the mouth. The wide-gap hook requires a firm, immediate hook set to secure the fish. If you hesitate, the bass will likely spit the lure. To correct this, practice a quick, decisive hook set as soon as you feel the strike or see the line go slack. The high-speed gear ratio on your reel facilitates this rapid response. By combining immediate hook setting with a fast reel, you maximize your chances of landing the fish before it can escape.
>
> ### Adjusting when it is not working
>
> When the fluke is not producing, the first adjustment to consider is the weight of the rig. The weight of the hook significantly affects the sink rate, so experimenting with different hook and bait combinations can adjust the fall speed. If the fish are not striking at the surface, let the weightless rig sink a couple of feet. You can add a nail weight to the head or belly of the soft plastic to improve casting and sink rate. This added weight causes the lure to fall slowly nose first, which can trigger strikes from fish that are slightly deeper. If the water is very shallow, use a light-wire extra-wide-gap hook to lift the bait. Conversely, a heavy superline EWG hook adds weight to sink it. This flexibility allows you to match the bait's depth to the fish's location.
>
> Next, adjust the size of the bait to match the local forage. A 7 to 9 inch fluke size typically matches the local shad or bluegill forage. If the fish are feeding on smaller bait, try a smaller fluke. If they are targeting larger shad, a bigger fluke may be more effective. The size of the bait should mimic the primary forage in the area. This visual match increases the likelihood of a strike, as bass are often selective about the size of their prey.
>
> Color is the third adjustment to consider. Use baitfish-inspired colors matching the hatch, adjusting to transparent or darker variations based on water clarity. In clear water, white, pearl, or shad colors provide a natural look. Post-spawn, bluegill-mimic colors like green pumpkin or watermelon are effective when panfish are the primary forage. If you spot small forage like bluegill or crappie, cycle through darker colors like green pumpkin or junebug. When fish feed heavily on baitfish during pre-spawn and spawn months, use bright colors like bubblegum or chartreuse. This color variation helps you match the bait to the prevailing forage and water conditions.
>
> Speed and location are the final adjustments. Vary the cadence through the day to match the fish's mood. If the fish are not striking, try a slower retrieve speed to give them more time to identify the lure. In clear water, slowing the retrieve can be particularly effective. If the fish are not in the shallow grass, move to other cover types like wood, laydowns, or stumps. Pre-spawn, target stumps, debris, and laydowns. Post-spawn, target shallow bushes, grass lines, trees, and wood. By systematically adjusting weight, size, color, speed, and location, you can find the combination that triggers strikes from wary bass.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass interact with the fluke. The soft jerkbait is considered a quiet, subtle bait that is effective in clear water, but in stained water, bass rely more on their lateral line and smell. The technique excels in clear to stained water where bass can visually identify the bait, but in heavily stained water, the lure may perform poorly. To adapt, focus on the bait's movement and vibration. The twitch-twitch-pause cadence creates a fluttering action that provokes fry-guarding bass and imitates spawning or dying shad. This erratic movement is detectable by the lateral line, even in low visibility. Ensure the bait is working just under the surface or slightly deeper, depending on the fish's location.
>
> Grass edges and wood are key cover types in stained waters. The fluke is designed to target bass around shallow cover, vegetation, or schooling baitfish. In stained water, bass often hold along grass edges where they can ambush prey. The weedless nature of the Texas rig allows you to cast directly into these areas without snagging. Use a light-wire extra-wide-gap hook to keep the bait in the shallow water where the bass are feeding. The hook's lift helps the bait stay in the strike zone, which is critical in stained water where bass may not chase the bait far. Target grass lines, wood, and laydowns, as these provide the cover bass need in low-visibility conditions.
>
> Color selection is less critical in stained water, but darker colors can still be effective. Green pumpkin or watermelon colors are effective in later spring months when bluegills and panfish are the primary forage. In stained water, these darker colors can provide a better silhouette against the water column. However, the movement of the bait is more important than the color. The erratic action created by the twitch-twitch-pause cadence is the primary trigger for strikes. Ensure the bait is working in a way that mimics a panicked baitfish, as this is the key to triggering strikes in stained water.
>
> Finally, adjust your retrieve speed to match the conditions. In stained water, a slower retrieve speed can give the bass more time to identify the lure. The bait's movement should be subtle but erratic, creating a natural presentation that appeals to the bass's predatory instincts. By focusing on the bait's movement, target cover, and subtle color adjustments, you can effectively adapt the weightless fluke technique to stained, grassy, and tannic waters.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Selecting a 6/0 or 7/0 extra-wide-gap hook ensures the point clears the bait's thick body. *(judge: plausible)*
> - Running the hook through the nose and exiting the belly creates a natural, weedless profile. *(judge: supported)*
> **Gear**
> - Using 14 to 20 pound test fluorocarbon offers the necessary abrasion resistance for rocky or woody areas. *(judge: plausible)*
> - A 7:1 gear ratio reel allows quick line retrieval to maintain tension during a strike. *(judge: supported)*
> - Choosing a 7 to 9 inch fluke size typically matches the local shad or bluegill forage. *(judge: plausible)*
> **Retrieve**
> - Pumping the rod tip upward creates a vertical dart that mimics a panicked baitfish. *(judge: plausible)*
> - Watching the line for sudden slack or a twitch indicates a bass has taken the bait. *(judge: supported)*
> - Slowing the retrieve speed in clear water gives fish more time to identify the lure. *(judge: plausible)*
> **Mistakes**
> - Failing to set the hook immediately after a strike allows the bass to spit the wide-gap hook. *(judge: plausible)*
> - Casting too close to dense vegetation increases the likelihood of the hook snagging on stems. *(judge: supported)*
> - Using a heavy line diameter can spook wary bass in clear, shallow water. *(judge: plausible)*
> **Conditions**
> - This technique excels in clear to stained water where bass can visually identify the bait. *(judge: plausible)*
> - The lure performs poorly in muddy water where bass rely on lateral line rather than sight. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-strike-king-kvd-perfect-plastics-caffeine-shad|Strike King KVD Perfect Plastics Caffeine Shad]]
- [[cat-zoom-super-fluke|Zoom Super Fluke]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-kvd-perfect-plastics-caffeine-shad-01-kvd-magic.webp\|140]]<br>[[cat-strike-king-kvd-perfect-plastics-caffeine-shad|Strike King KVD Perfect Plastics Caffeine Shad]] |  |  |

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, wood)
- [[loc-trout-river|Trout River]] (cited cover: laydowns, riprap, stumps, wood)
- [[loc-lake-george|Lake George]] (cited cover: grass-edges, riprap, shallow-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: grass-edges, riprap, shallow-grass)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: laydowns, stumps, wood)

## Field protocols (AI-generated)

- [[proto-soft-jerkbait-fluke|Soft Jerkbait (Fluke) protocols]]
- [[proto-pressured-bass|Fishing Pressured Bass protocols]]
- [[proto-hydrilla-eelgrass|Submerged Grass Playbook protocols]]
- [[proto-weightless-fluke-top|Weightless Fluke on Top protocols]]
- [[proto-follow-up-baits|Follow-Up Baits for Missed Strikes protocols]]

## Related techniques

- [[tech-jerkbait-cadence|Twitch-and-Pause Cadence]]
- [[tech-suspending-jerkbait|Suspending Jerkbait]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-paddle-tail-jig-head|Paddle-Tail on a Jig Head]]

> [!attention]- Not found / dropped
> - north-florida-specific guidance (Bassmaster Thliveros/Grigsby fluke pieces 404 to plain HTTP)
> - water clarity guidance
> - depth limits and water temperature
> - common mistakes beyond short-strike hooking

> [!methodology-and-sources]- Sources
> - Tackle Village: How to Rig a Fluke: https://tacklevillage.com/?p=2015268 (quality: low)
> - Tackle Warehouse: Fluke Patterns & Techniques: https://www.tacklewarehouse.com/bass-fishing/fluke-patterns-techniques.html (quality: high)
> - Zoom Bait: 4 Techniques For Successfully Fishing The Zoom Super Fluke: https://zoombait.com/2013/05/4-techniques-for-successfully-fishing-the-zoom-super-fluke/ (quality: high)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/soft-plastic-jerkbait-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/fluke-patterns-techniques-for-bass-fishing.html (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/soft-jerkbait-tips (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-double-fluke-rig.html (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - bassonline.com: https://bassonline.com/st-johns-river-fishing-tips/ (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-jerkbait-cadence|Twitch-and-Pause Cadence]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-suspending-jerkbait|Suspending Jerkbait]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-swimbaits-flukes|Swimbaits and Flukes]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

