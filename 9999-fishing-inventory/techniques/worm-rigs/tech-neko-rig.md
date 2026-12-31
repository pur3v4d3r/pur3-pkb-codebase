---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- nail weight rig
- weighted wacky
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-weightless-texas-rig]]'
- '[[tech-wacky-rig]]'
- '[[tech-ned-rig]]'
technique_slug: neko-rig
family: worm-rigs
flagship: false
seasons:
- pre-spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- docks
- laydowns
- stumps
- rock
- points
- ledges
- grass-edges
- flats
forage: []
target_species:
- largemouth bass
bait_classes:
- stick-worm
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 85
ai_claim_count: 15
source_count: 6
filter_season: pre-spawn
filter_clarity: clear
---
# Neko Rig

> [!abstract] Overview
> The Neko rig is a soft stickbait or straight-tail worm with an O-ring, a hook, and a small nail weight in one end so it nose-dives and is fished along the bottom by dragging, hopping or shaking. It is a finesse bait for pressured or clear water and for bass near the bottom, with the hook riding point-up.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Neko Rig]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 85]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear, stained
> - cover: docks, laydowns, stumps, rock, points, ledges, grass-edges, flats

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         docks, laydowns, stumps, rock, points, ledges, │
│               grass-edges, flats                             │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass swims toward you, line zips through water"| A0["Set the hook immediately using a reel set rather than a sweeping motion"]
  Q -->|"Bass are locked to the bottom"| A1["Use a heavier weight to reach the bottom quickly and target fish effectively"]
  Q -->|"Water is stained or muddy"| A2["Stop fishing the Neko rig as it is a visual technique and ineffective here"]
  Q -->|"Bass are suspending in the water column"| A3["Let the lightly weighted rig sink to spiral and undulate to prompt strikes"]
  Q -->|"Bass are near dock pilings or boulder fields"| A4["Use aggressive hops near the cover to trigger strikes"]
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

- Nail weight in one end of an O-ringed stickbait; dependable whenever bass relate to the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Push the weight nearly flush into the head, leaving a little exposed for bottom feel. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- Hook rides point-up so fish are hooked in the upper mouth. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Hook runs parallel to the stickbait with the point facing the unweighted end. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- In vegetation use a weedless Neko hook with fibre or wire weedguards. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- A nail weight is inserted fully into one end of the stick bait, often secured with super glue to prevent slippage. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The line is tied to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The Neko rig nose dives toward the bottom, unlike a weighted wacky rig which shimmies evenly as it descends. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The rig can be built using soft plastic worms other than traditional stick baits, though stick baits are generally more successful. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The Neko rig typically consists of a soft stickbait or straight-tail worm rigged with an O-ring, hook, and nail weight in one end. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Neko rig weights serve the general purpose of orienting the bait nose-down so it can make contact with the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Inserting the hook point facing the end opposite the weight ensures the hook rides point-up during fishing, aiding upper mouth hookups. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The Neko hook is attached by sliding it under a wacky ring or silicone tubing placed on the worm, with the point oriented upward. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- A Neko rig uses a nail weight placed in the nose of the bait to alter its fall and allow bottom fishing. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- The rig is built by sliding an O-ring onto the worm's midsection to secure the hook and bait. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- The worm is skin-hooked under the O-ring with the hook shank running inline with the body, not sideways. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- Tharp threads the hook from the head to the top of the worm so the hook point faces up for a weedless presentation. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- The Neko rig was built using a Missile Baits Fuse 4.4 bait, a No. 1 Gamakatsu Octopus Hook, and a nail weight. [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Typically consisting of a soft stickbait or straight-tail worm rigged with an O-ring, hook, and nail weight in one end, the Neko rig is an incredibly dependable technique anytime bass are oriented towards the bottom. (tacklewarehouse.com)
> - Insert your weight into the head of the bait until it is just about flush with the end of the worm. Leaving a small portion of the weight exposed will assist you in feeling the bottom as you work your Neko Rig. (tacklewarehouse.com)
> - While fishing, this will make the hook ride with the point on top which will help consistently hook the fish in the upper part of the mouth. (tacklewarehouse.com)
> - Make sure the hook is running parallel to the stick bait and the point is facing the non-weighted end of the rig. (outdoorlife.com)
> - If you will be fishing in a vegetation-laden body of water, it may be beneficial to utilize a weedless Neko hook with fiber or wire weedguards. (tacklewarehouse.com)
> - Simply stick the nail weight fully into one end of your stick bait. A helpful tip is to put super glue on the nail weight before inserting it into the bait. (outdoorlife.com)
> - Using a Palomar knot , tie your line to the hook. (outdoorlife.com)
> - A weighted wacky rig still shimmies evenly as it descends in the water column, but the Neko rig always nose dives towards the bottom (outdoorlife.com)
> - you can fish a Neko rig with other soft plastic worms aside from a traditional stick bait, I just generally stick to the stick bait because I’ve been successful with it. (outdoorlife.com)
> - Typically consisting of a soft stickbait or straight-tail worm rigged with an O-ring, hook, and nail weight in one end, the Neko rig is an incredibly dependable technique (tacklewarehouse.com)
> - they all serve the same general purpose, which is to orient the bait "nose-down" so it can make contact with the bottom. (tacklewarehouse.com)
> - After the hook is fully threaded on, the point will be facing away from the bait. While fishing, this will make the hook ride with the point on top which will help consistently hook the fish in the upper part of the mouth. (tacklewarehouse.com)
> - Slide the hook under the affixed ring or tube ensuring the point is oriented up, away from the head of the worm. (tacklewarehouse.com)
> - a Neko rig features a nail weight in the nose of the bait, which changes the way the bait falls in the water and allows it to be fished along the bottom. (tacklewarehouse.com)
> - He slides an "O"ring on to the midsection of a Zoom Magnum Finesse Worm , Finesse Worm, Swamp Crawler, Magnum Trick Worm, or Trick Worm. The ring helps the hook and bait stay connected, reducing lost soft-plastics. (1source.basspro.com)
> - Finally, the worm is skin hooked under the "O"ring with a size 1 or 1/0 VMC Neko Fishing Hook . It’s positioned so that the hook shank runs inline with the worm’s body, not sideways like a wacky rigged worm. (1source.basspro.com)
> - “I always thread the hook from the head of the worm to the top of the worm, so you’re hook point is basically facing up,” Tharp said. “I find it to be a lot more weedless that way. (1source.basspro.com)
> - Making a Neko rig with a No. 1 Gamakatsu Octopus Hook and nail weight using the Fuse 4.4 produced bedding bass. (develop.bassmaster.com)

## Gear and specs

- 1/16 oz is the sweet spot; size up for depth or faster fall, down for shallow. (0.0625 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- Outdoor Life: from 1/32 oz for slow fall up to 1/4 oz to keep bottom contact. (1/32-1/4 oz) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Use the lightest weight you can effectively fish to avoid snags shallow. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Tungsten is denser and more compact than lead but costs more. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Straight-shank 1/0 hook is the best option, weedguard if heavy cover. (1/0 hook size) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A 4- or 5-inch stickbait is all you need. (4-5 in) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Spinning rods preferred though casting works. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Braid has little stretch and thin diameter, good for finesse like Neko. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A light nail weight of 1/32 ounce is used for a slower fall rate and a more finesse presentation. (1/32 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A heavier nail weight of 1/4 ounce is used to maintain bottom contact while fishing through a spot. (1/4 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A Daiwa BG 2500 spinning reel with 13.2 pounds of drag is suitable for managing the fight and adjusting drag quickly. (13.2 pounds) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A 5-inch stick bait is preferred for more action, while a 4-inch bait is better for smaller ponds with smaller baitfish. (5 inch) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- VMC Neko weights ranging from 1/16 to 1/4 ounce are recommended for the terminal tackle setup. (1/4 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A size 1/O VMC Neko Wacky Hook is suggested as the best hook option for this technique. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Typical Neko hooks have a smooth, straight shank in long or short lengths, with some styles featuring weedguards for fishing around cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Proper hook sizes for the Neko rig often run in the 1/0 to 2 size range, depending on whether an O-ring is used. (1/0-2 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Standard Neko nail weights have a slim, straight construction with ridges along the sides that allow for firm, easy insertion into the bait body. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A well-rounded Neko rod is typically made of graphite with a medium-light to medium power rating. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Rod lengths in the 6'8" to 7'2" range are considered the sweet spot for line control, hook-setting ability, and accuracy with the Neko rig. (6'8"-7'2" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A 2500-size spinning reel is a recommended starting point for fishing Neko rigs. (2500 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Braided line with a test strength between 10 and 20 pounds is a top pick for Neko rigs. (10-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A fluorocarbon leader with a test strength of 6 to 12 pounds should be added to the Neko rig setup. (6-12 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Neko weights typically range from 1/32 to 1/8 ounce, with heavier weights used for deeper water to maintain bottom contact. (1/32–1/8 ounce) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Typical Neko hooks feature a smooth, straight shank and often range in size from 1/0 to 2. (1/0–2 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The rig is highly effective with straight tail worms and stickbaits, but can also be used with craws, creature baits, or Flukes. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Wacky rig hooks are considered the ideal option for Neko rigging due to their shape and excellent hook-up ratio. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- Neko rig weights are typically offered in sizes ranging from 1/32 ounce to 3/16 ounce. (1/32 to 3/16 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- A 1/16 ounce weight is generally the sweet spot for most Neko rig applications. (1/16 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- Soft stickbaits and straight tail worms are the most commonly used baits for the Neko Rig. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- An O-ring helps extend the life of soft plastics by providing more purchase for the hook and preventing baits from flying off on casts. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- The Neko rig can utilize an O-ring for hook positioning, similar to a wacky rig. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- The recommended rod is a 7-foot fast action medium spinning rod. (7 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- Available weight sizes for the Neko rig include 1/32, 1/16, 3/32, and 1/8 ounce. (1/8 ounce) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Most Neko rig weights are offered in sizes ranging from 1/32oz to 3/16oz. For most applications, 1/16oz is the sweet spot (tacklewarehouse.com)
> - You can opt for a light nail weight like a 1/32 ounce option for a slower fall rate and more finesse presentation, or you can jack up the weight to a 1/4 ounce (outdoorlife.com)
> - it is often best practice to try and utilize the lightest weight you can effectively fish, especially to prevent snagging in shallow water. (tacklewarehouse.com)
> - Lead and tungsten weights are available for Neko rigs, with the latter being priced higher, but offering a more compact size and more density for a faster sink rate in contrast to a comparable lead weight. (tacklewarehouse.com)
> - The best option is a straight shank hook in a 1/0 size. (outdoorlife.com)
> - picking between a 4- or 5-inch bait is all you really need. (outdoorlife.com)
> - Both spinning and casting rods can be successfully used, but just like with most light worm-fishing applications, spinning rods tend to be preferred. (tacklewarehouse.com)
> - Braided line has little to no stretch and extremely thin diameter for its strength, making it a top pick for finesse tactics like Neko rigs. (tacklewarehouse.com)
> - You can opt for a light nail weight like a 1/32 ounce option for a slower fall rate and more finesse presentation (outdoorlife.com)
> - or you can jack up the weight to a 1/4 ounce and really maintain bottom contact as you fish through your favorite spot. (outdoorlife.com)
> - My reel of choice is the Daiwa BG 2500 spinning reel . With 13.2 pounds of drag available and a large handle, this reel allows you to adjust the drag quickly (outdoorlife.com)
> - I personally prefer the 5-inch options as they tend to offer more action, but will go with a 4-inch bait if I’m fishing a smaller pond or lake that offers smaller baitfish. (outdoorlife.com)
> - The Best Neko Rig Nail Weights: VMC Neko Weight (1/16 to 1/4 ounce) (outdoorlife.com)
> - The Best Neko Rig Hook: VMC Neko Wacky Hook (1/O) (outdoorlife.com)
> - A typical Neko hook will have a smooth, straight shank in a long or short length, while some styles are designed with weedguards for fishing around cover. (tacklewarehouse.com)
> - Proper hook sizes often run in the 1/0–2 size range. Whether or not you’re using an O-ring also comes into play when selecting the proper hook size. (tacklewarehouse.com)
> - your "standard" nail weight is going to characterized by a slim, straight construction with ridges along the sides that allow for firm, easy insertion into the body of the bait (tacklewarehouse.com)
> - a well-rounded Neko rod will be made of graphite and typically have a medium-light to a medium power. (tacklewarehouse.com)
> - rods in the 6’6"–7’6” range will get the job done well, with those measuring 6’8”–7’2” being the real sweet spot in terms of line control, hook-setting ability, and accuracy. (tacklewarehouse.com)
> - While a 2500-size reel is a phenomenal starting point, some anglers may prefer a larger reel as the increased spool diameter provides more inches per turn (tacklewarehouse.com)
> - Braided line has little to no stretch and extremely thin diameter for its strength, making it a top pick for finesse tactics like Neko rigs. Braids from 10–20lb work great (tacklewarehouse.com)
> - Be sure to add a 6–12lb fluorocarbon leader in a 3+ foot length for a more natural presentation. Fluorocarbon is an excellent choice for a Neko rig (tacklewarehouse.com)
> - Weight largely depends on the depth you're fishing and the desired sink rate, with Neko weights typically ranging from 1/32–1/8 ounce. (tacklewarehouse.com)
> - A typical Neko hook will have a smooth, straight shank in a long or short length, while some styles are designed with weedguards for fishing around cover. Proper hook sizes often run in the 1/0–2 size range. (tacklewarehouse.com)
> - While incredibly lethal with straight tail worms and stickbaits, don't hesitate to also try Neko-rigging other plastics, like craws, creature baits, or even Flukes. (tacklewarehouse.com)
> - Due to their shape and excellent hook up ratio, wacky rig hooks are the ideal option for Neko rigging. (tacklewarehouse.com)
> - Most Neko rig weights are offered in sizes ranging from 1/32oz to 3/16oz. (tacklewarehouse.com)
> - For most applications, 1/16oz is the sweet spot, sizing up for deeper water or a faster fall rate (tacklewarehouse.com)
> - While a wide-variety of baits can be neko-rigged, the most commonly used baits are soft stickbaits and straight tail worms. (tacklewarehouse.com)
> - O-rings provide more purchase for your hook, prevent baits flying off on casts and will ultimately help you catch more fish while going through less worms. (tacklewarehouse.com)
> - While both techniques can utilize an O-ring with similar hook positioning, a Neko rig features a nail weight in the nose of the bait (tacklewarehouse.com)
> - Tharp fishes the Neko Rig on a 7’ fast action, medium spinning rod with 10-pound, white braid tied to a 6- to 10-pound fluorocarbon leader. (1source.basspro.com)
> - The VMC Neko Fishing Weight VMC Neko Fishing Weight comes in 1/32, 1/16, 3/32 and 1/8 ounce sizes. (1source.basspro.com)

## Retrieve and presentation

- Hop it, drag it, or let it sit on slack line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Aggressive hops near dock pilings, laydowns or boulder fields. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Drag slowly around rubble, points, humps, mud flats and breaklines. [si.com](https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass)
- The rod action is preferred for a reel set hookset rather than a sweeping hookset when fishing the Neko rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Bites are often detected by watching the line zip through the water as the bass swims toward the angler, rather than feeling a strike. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- A lightweight Neko rig serves as an effective follow-up bait after missing a strike on topwater or swimbaits. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The Neko rig is typically fished on the bottom using dragging, hopping, or shaking motions. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A lightly weighted Neko rig may spiral and undulate as it sinks, which can prompt strikes from fish suspending in the water column. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- After casting, the rig is allowed to sink on slack line to ensure it falls straight down. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- On the bottom, the rig is raised a foot or two using two or three short rod tip pops before letting it fall. (2 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- Strikes often occur while the bait is falling, so anglers should watch the line during the descent. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)

> [!evidence]- Source wording (verbatim, verified against the page)
> - You can hop it along the bottom, drag it, or simply let it sit on a slack line. (outdoorlife.com)
> - aggressive hops near cover like dock pilings, laydowns, or boulder fields. (outdoorlife.com)
> - Slowly drag the Neko rig around rubble, points and humps, as well as mud flats and breaklines. Both smallmouth and largemouth bass love to smash this bottom-contacting bait. (si.com)
> - I also like the action in this rod as it loads nicely when I reel set with the Neko rig as opposed to a sweeping hookset I might use with other techniques. (outdoorlife.com)
> - Sometimes the bass will simply pick it up and start swimming towards you, making it tough to feel the bite. Your line zipping through the water is typically a good indication that it’s time to set the hook. (outdoorlife.com)
> - A lighter Neko rig can also make for an incredibly effective follow up bait for topwater or big swimbaits this time of year. If you miss a strike, fire out a lightweight Neko rig in that general vicinity and hang on. (outdoorlife.com)
> - Although a Neko rig is very productive on suspended bass, it’s typically fished on the bottom by dragging, hopping, or shaking. (tacklewarehouse.com)
> - A lightly weighted Neko-rigged bait may spiral and undulate as it sinks, prompting strikes from fish if they are suspending throughout the water column. (tacklewarehouse.com)
> - Following a cast, the Neko Rig is allowed to sink on slack line. This is essential for the rig to fall straight down. (1source.basspro.com)
> - Then, Tharp raises the rig a foot or two using two or three short pops of the rod tip. Then lets it fall on slack line. (1source.basspro.com)
> - Tip: watch the line as strikes often occur on the fall. (1source.basspro.com)

## Common mistakes

- Bites often are not felt; bass may swim toward you, so watch the line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Using a perpendicular hook placement like a wacky rig can lead to fewer successful hook sets and more lost fish compared to a parallel hook. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Using a weight that is too light can cause the bait to drift excessively or fail to stand up properly on the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Sometimes the bass will simply pick it up and start swimming towards you, making it tough to feel the bite. (outdoorlife.com)
> - Rather than the hook being perpendicular to the stick bait like a wacky rig, the parallel hook presentation leads to much better hook sets and fewer lost fish during the fight. (outdoorlife.com)
> - However, too light of a weight can cause your bait to drift around too much or not stand up properly, so just make sure you are maintaining contact with the bottom. (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Usable 12 months of the year in varying depths. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Open water: main lake points, ledges, grass lines, suspended fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- Prime time is the post-spawn around stumps, laydowns, pilings and rock humps. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Excels in pressured and gin-clear fisheries. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- Can be skipped under docks in the shallows. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The rig is effective for shallow bass during the spawn and for deeper bass in the post-spawn period. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The technique works well near cover such as dock pilings, laydowns, or boulder fields. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Bass favor ambush locations like stumps, laydowns, dock pilings, and rock humps during the early post-spawn. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- The Neko rig is particularly effective in the post-spawn period when bass pull back off the bank. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Focus efforts on post-spawn periods around cover to effectively fool big bass with this rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/)
- Heavier Neko rig weights are recommended when fish are locked to the bottom to reach the bottom quickly and target them effectively. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- In the clearest water, translucent colors or muted natural tones like watermelon and shad are recommended as a starting point. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- When there is some stain in the water, solid colors like pb&j, dark pumpkin, and baby bass can work well. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The Neko rig is effective for targeting pressured fish that have seen standard presentations, offering a unique look and action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The Neko rig is a viable finesse strategy during both the dead of winter and the heat of summer. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- The Neko Rig excels in pressured fisheries and gin-clear water conditions. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- The rig is most effectively fished on the floor of the fishery, where bass are likely to eat it from above. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html)
- The technique is effective around cover and structure in water depths ranging from two to 30 feet. (30 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)
- The Neko Rig is ineffective in stained and muddy water because it relies on fish visually identifying the bait. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The Neko rig is a versatile setup that can be used 12 months of the year in varying depths. (tacklewarehouse.com)
> - In deeper open waters, it can be fished on main lake points, ledges, and grass lines, and also works well for suspended bass. (tacklewarehouse.com)
> - A Neko rig is no different, but there is definitely a prime time of year to focus your efforts on to maximize bites (outdoorlife.com)
> - A deadly rig that excels in pressured and gin-clear fisheries alike (tacklewarehouse.com)
> - Up shallow, the Neko rig has a similarly wide variety of applications, and it can even be skipped underneath docks. (tacklewarehouse.com)
> - I typically think of it in terms of how effective a wacky rig is on shallow bass during the spawn and simply take that thought process and apply it to deeper bass in the post-spawn. (outdoorlife.com)
> - I’m a fan of aggressive hops near cover like dock pilings, laydowns, or boulder fields. (outdoorlife.com)
> - Whether it’s a stump, laydown, dock piling, or a rock hump out off the bank, these locations are typically loaded with bass ripe for the picking in the early post-spawn. (outdoorlife.com)
> - if you suffer from impatience like me, it loses its luster in the post-spawn when the bass pull back off the bank. The Neko rig has filled a much needed gap in my finesse tactics lineup (outdoorlife.com)
> - If you’ll be fishing a Neko rig for the first time this year, focus your efforts on the post-spawn around cover. You’ll be pleasantly surprised with how effective this rig is at fooling big bass during that time of year. (outdoorlife.com)
> - If fish are locked to the bottom, a heaveir neko rig weight will allow you to get to bottom quickly and target fish more effectively. (tacklewarehouse.com)
> - As a general starting point, look at translucent colors or muted/natural tones like watermelon and shad when fishing in the clearest water. (tacklewarehouse.com)
> - If there’s some stain, solid colors like pb&j, dark pumpkin, baby bass, and others can work well. (tacklewarehouse.com)
> - Perfect for targeting pressured fish that see plenty of the more “standard” presentations, the Neko offers bass a unique look and action they might not be accustomed to. (tacklewarehouse.com)
> - Whether it’s the dead of winter or the heat of summer, the Neko rig deserves to be part of your finesse fishing strategy! (tacklewarehouse.com)
> - A deadly rig that excels in pressured and gin-clear fisheries alike, the Neko Rig is a critical addition to every angler’s bag of tricks (tacklewarehouse.com)
> - Since the Neko Rig is most effectively fished on the floor of your fishery the bass will likely eat your rig from above (tacklewarehouse.com)
> - Tharp fishes it around cover and structure ranging from two to 30 feet of water. (1source.basspro.com)
> - Don’t count on the the Neko Rig in stained and muddy water.“It’s a visual technique,” Tharp said. “The fish have to be able to see it or they’re not going to bite it.” (1source.basspro.com)

## Florida notes

- Anglers reported that flipping straight baits is a significant strategy during the spawn in Florida. [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)

> [!evidence]- Source wording (verbatim, verified against the page)
> - “Flipping a straight bait seems to be a huge deal during the spawn in Florida.” (develop.bassmaster.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The Neko rig operates by forcing a soft stickbait to nose-dive toward the bottom, creating a distinct vertical fall that differs from the even shimmy of a weighted wacky rig. This orientation is achieved by placing a nail weight in the head of the bait, which anchors the presentation and allows it to make consistent contact with the substrate. Because the hook rides point-up with its shank running parallel to the bait, the rig presents a natural, unobtrusive profile that mimics a small baitfish or crayfish resting on the floor. This specific alignment ensures that when a bass strikes, the hook enters the upper mouth, resulting in cleaner hookups and fewer lost fish compared to perpendicular hook placements that often lead to missed strikes.
>
> Bass typically feed from above, looking down for easy meals, which makes this bottom-oriented presentation highly effective. The bait’s subtle movement, whether it is dragging, hopping, or shaking, triggers a predatory response in fish that are holding near structure. In clear water, the natural action of the stickbait as it settles and moves along the bottom appeals to wary bass that have seen standard presentations. The finesse nature of the rig allows it to be effective in pressured fisheries where fish are less likely to attack aggressive lures. By maintaining bottom contact, you present the bait exactly where the fish are feeding, reducing the chance of spooking them with excessive movement or unnatural depth changes.
>
> The feeding behavior triggered is often a cautious investigation rather than an explosive strike. Bass may swim toward the angler to inspect the bait, a movement that is frequently detected by watching the line zip through the water rather than feeling a heavy pull. This subtle interaction requires close attention to the line tip, as bites are often missed if the angler is not actively watching for these visual cues. The rig’s ability to lie flat on the bottom, especially when the weight is positioned correctly, allows it to blend into the environment, making it a reliable choice for targeting bass that are locked to the bottom during various seasons, from the dead of winter to the heat of summer.
>
> ### Building the setup
>
> Constructing the Neko rig begins with sliding an O-ring onto the midsection of a four- or five-inch stickbait to secure the hook and prevent the bait from flying off during casts. The hook, typically a straight-shank size 1/0 or 2, is then attached by sliding it under the O-ring with the point oriented upward. This parallel alignment is critical; the hook shank must run inline with the body of the bait, not sideways, to ensure the point faces the unweighted end. If you are fishing in heavy vegetation, a weedless Neko hook with fibre or wire weedguards is advisable to minimize snags while maintaining the necessary profile for effective hookups.
>
> Next, insert a nail weight into the head of the bait, pushing it nearly flush to leave a little exposed for bottom feel. The weight should be secured firmly, often with super glue, to prevent slippage during the fight. The choice of weight is a balance between fall rate and bottom contact; a 1/16 ounce weight is generally the sweet spot for most applications, while a 1/32 ounce weight provides a slower fall for finesse presentations. Heavier weights, up to 1/4 ounce, are used to maintain bottom contact in deeper water or when fish are locked to the bottom. The line is then tied to the hook using a Palomar knot, ensuring a strong connection that can withstand the leverage of heavy fish.
>
> To check that the bait runs true, cast the rig and allow it to sink on slack line. The bait should fall straight down, nose-first, without spiraling or undulating excessively. If the bait drifts or fails to stand up properly, the weight may be too light or improperly seated. Adjust the weight placement or size until the bait lays flat on the bottom rather than standing upright, which can happen in current. This ensures the presentation is consistent and that the hook remains in the correct position for upper-mouth hookups. A well-rigged Neko bait will maintain its orientation throughout the descent and while on the bottom, providing the reliable presentation that bass find appealing.
>
> ### Choosing the gear
>
> Selecting the right rod is essential for the sensitivity and control required by the Neko rig. A graphite rod with a medium-light to medium power rating and a fast action is ideal, with lengths in the 6'8" to 7'2" range providing the best balance of line control, hook-setting ability, and accuracy. This setup allows for the subtle rod tip pops needed to hop the bait and for the precise rod action preferred for hook-setting, rather than a sweeping motion. The sensitivity of the graphite blank helps detect the subtle bottom contact and strikes that are often missed with stiffer rods, making it easier to identify when a bass is investigating the bait.
>
> Pair the rod with a 2500-size spinning reel, which offers a smooth drag and manageable size for finesse fishing. A Daiwa BG 2500 or similar model provides the necessary drag power, such as 13.2 pounds, to manage the fight while allowing for quick adjustments. The spinning setup is preferred over casting for most Neko applications due to its ease of use and the ability to handle the light line weights effectively. The reel’s smoothness is crucial for maintaining tension during the subtle strikes that characterize this technique, ensuring that the hook sets cleanly without pulling the bait out of the fish’s mouth.
>
> For line, braid with a test strength between 10 and 20 pounds is a top pick due to its thin diameter and lack of stretch, which enhances sensitivity and casting distance. Add a fluorocarbon leader with a test strength of 6 to 12 pounds to provide a low-profile connection to the bait and reduce visibility in clear water. The combination of braid and fluorocarbon offers the best of both worlds: the sensitivity and strength of braid for the main line and the stealth and abrasion resistance of fluorocarbon for the leader. This setup allows for precise depth control and the ability to feel the bottom, which is critical for maintaining the bottom contact that makes the Neko rig effective.
>
> Weight selection is the final variable that significantly impacts the presentation. A 1/16 ounce weight is the standard for most situations, providing a good balance of fall rate and bottom contact. In deeper water or when fishing through a spot, a heavier weight of 1/4 ounce may be necessary to keep the bait on the bottom. Conversely, a lighter 1/32 ounce weight is used for shallower water or when a slower, more finesse presentation is required. Tungsten weights are a popular choice due to their density, allowing for a smaller profile that is less visible to fish. The right weight ensures the bait reaches the bottom quickly and stays there, maximizing the chances of a strike from bass holding near the structure.
>
> ### Working the bait
>
> The Neko rig demands a subtle touch, relying on the bait’s nose-down orientation to maintain contact with the bottom. Once the rig settles, you have three primary ways to animate it: dragging, hopping, or shaking. Dragging involves a slow, steady retrieve, allowing the bait to slide across rubble, points, or mud flats. This method works well when bass are holding tight to structure, as the slight vibration and movement trigger reaction strikes. Hopping requires lifting the rod tip two or three inches to create a short, sharp lift, then letting the bait fall back to the bottom. This mimics a fleeing prey item and is ideal near dock pilings or laydowns. Shaking involves small, rapid wrist movements that cause the bait to undulate in place, useful in tighter cover where a full hop might snag the hook.
>
> Depth control is critical because the weight dictates how quickly the bait reaches the floor. A lighter weight, such as a 1/32 ounce, offers a slow fall, giving suspended fish a chance to strike during the descent. A heavier weight, like a 1/4 ounce, ensures the bait stays on the bottom even in deeper water or when fishing through a spot quickly. You must find the balance; too light a weight causes the bait to drift excessively or fail to stand up properly, while too heavy a weight makes the drag look unnatural. Adjust your rod angle to maintain constant bottom contact, preventing the bait from drifting off the structure.
>
> Reading bites with a Neko rig is different from traditional techniques. You often will not feel a strike. Instead, watch the line tip closely. A bass swimming toward you will cause the line to zip through the water or go slack. This visual cue is your primary indicator. When you see this movement, set the hook using a rod action rather than a sweeping reel set. The hook rides point-up, so a sharp lift of the rod tip drives the point into the upper mouth. Setting the hook too early, before the bait is fully in the mouth, often results in missed fish. Wait for the line to go slack or twitch, then strike decisively.
>
> ### Reading conditions
>
> The Neko rig is a finesse presentation that excels in pressured fisheries and clear water. It is effective year-round, from the dead of winter to the heat of summer. In cold water temperatures, bass metabolism slows, making the slow, subtle presentation of the Neko rig more effective. During the spawn, the rig works well for shallow bass near the bank, while in the post-spawn period, it targets deeper bass that have pulled back off the bank. The rig is particularly effective in the early post-spawn when bass favor ambush locations like stumps, laydowns, and rock humps.
>
> Water clarity significantly impacts your choice of bait color and technique. In the clearest water, translucent colors or muted natural tones like watermelon and shad are recommended as a starting point. When there is some stain in the water, solid colors like pb&j, dark pumpkin, and baby bass can work well. However, the Neko Rig is ineffective in stained and muddy water because it relies on fish visually identifying the bait. Therefore, you should avoid fishing this rig in heavily stained conditions. Instead, focus on clear or lightly stained water where bass can see the bait’s subtle movement.
>
> Wind and light also play a role in where and how you fish the Neko rig. In low light conditions, such as early morning or late evening, bass are more likely to be active near cover. This is an ideal time to fish the rig around docks, laydowns, and rock humps. In bright, midday sun, bass may hold deeper, so you should adjust your weight to maintain bottom contact in deeper water. Wind can create surface chop, which may obscure your view of the line. In these conditions, rely on feeling the bottom contact and watching for subtle line movements rather than visual cues. The Neko rig’s finesse nature makes it less effective in high wind, so choose calm days for the best results.
>
> ### Cover and structure
>
> The Neko rig is designed to be fished on the floor of the fishery, where bass are likely to eat it from above. It is highly effective around cover and structure in water depths ranging from two to 30 feet. Prime targets include docks, laydowns, stumps, rock, points, ledges, grass-edges, and flats. Docks and laydowns provide excellent ambush points for bass, especially during the post-spawn period. Stumps and rock humps offer similar advantages, with bass holding tight to these structures and striking the bait as it is dragged or hopped near them. Points and ledges are also ideal, as bass often patrol these areas, and the Neko rig’s slow presentation gives them a chance to react.
>
> Approaching these structures requires precision. Cast the rig to the edge of the cover, allowing it to sink on slack line to ensure it falls straight down. Once it reaches the bottom, raise it a foot or two using two or three short rod tip pops before letting it fall. This motion mimics a fleeing prey item and triggers strikes. For docks and laydowns, use aggressive hops near the pilings or wood. For rock and points, drag the rig slowly around the structure, allowing the bait to slide across the bottom. Grass-edges and flats require a lighter touch, as bass may be holding just above the bottom. Use a lighter weight to maintain a slow fall and subtle movement.
>
> There are certain situations where the Neko rig is less effective. The bait struggles in heavy, thick grass where the hook cannot penetrate the vegetation to reach the fish. In these conditions, consider using a weedless Neko hook with fibre or wire weedguards. Additionally, the rig is ineffective in stained and muddy water, as it relies on visual identification. If you encounter heavy cover or poor visibility, switch to a more robust presentation that can withstand the conditions. The Neko rig is a finesse tool, and it performs best in clear water and around moderate cover where its subtle movement can be seen and felt by bass.
>
> ### Mistakes and fixes
>
> The most frequent error involves hook placement, where a perpendicular orientation mimics a wacky rig and fails to align the point with the fish's mouth. This setup often results in missed strikes or lost fish because the hook does not ride point-up, which is essential for securing upper-jaw hookups. To correct this, slide the hook under the O-ring so the shank runs parallel to the stickbait body, ensuring the point faces the unweighted end. This alignment allows the hook to present naturally as the bait nose-dives, significantly improving your hook-up ratio when the bass strikes from above.
>
> Another common issue is selecting a weight that is too light for the conditions. When the nail weight is insufficient, the bait may drift excessively or fail to stand up properly on the bottom, losing the critical contact that triggers a reaction. You might notice the line slipping through the water without the subtle tension changes that indicate bottom contact. To fix this, increase the weight to maintain bottom contact while fishing through a spot. A heavier weight ensures the rig reaches the floor quickly and stays there, allowing you to feel the structure and present the bait exactly where the bass are holding.
>
> Finally, many anglers miss strikes because they rely on feeling the fish rather than watching the line. Bass often swim toward the angler to take the bait, causing the line to zip through the water instead of delivering a distinct tug. This subtle movement is easily overlooked if your eyes are on the rod tip. To correct this habit, keep your gaze fixed on the line during the descent and while the bait rests on the bottom. Recognizing this visual cue allows you to set the hook at the precise moment the bass commits to the presentation, turning a missed opportunity into a solid catch.
>
> ### Adjusting when it is not working
>
> When the Neko rig stops producing, the first adjustment to make is the weight. If the bait is drifting off the structure or failing to maintain bottom contact, switch to a heavier nail weight to keep it locked onto the bottom. Conversely, if you are snagging excessively in shallow cover, move to a lighter weight to reduce the chance of the hook catching on debris. This initial change ensures the bait is interacting with the environment as intended, providing the stability needed for the bass to investigate the presentation without unnecessary interference.
>
> Next, adjust the size of the stickbait to match the forage or the aggressiveness of the fish. A longer bait can provide more action and appeal to larger bass, while a shorter bait may be more effective in smaller ponds or when fish are being selective. Changing the size alters the profile and the way the bait moves in the water, offering a different visual and physical stimulus that can trigger a strike from wary fish that have ignored the previous size.
>
> If size and weight are dialed in but you are still not getting bites, change the color to match the water clarity. In clear water, translucent or muted natural tones like watermelon or shad are often the best starting point, as they blend with the environment. In stained water, solid colors like pb&j, dark pumpkin, or baby bass can provide the necessary contrast. This visual adjustment ensures the bait is visible to the bass, increasing the likelihood of a reaction strike.
>
> Finally, adjust your retrieve speed and location. If the fish are not striking, try slowing down your retrieve to give the bass more time to inspect the bait. Alternatively, move to a different location, such as a point, ledge, or grass edge, where bass are more likely to be holding. By systematically changing these variables, you can identify the combination that triggers the most strikes and maximizes your success with the Neko rig.
>
> ### Adapting it to stained, grassy and tannic waters
>
> The Neko rig often faces a paradox in stained or tannic water. While clear water demands subtle, translucent presentations, tea-colored conditions can actually favor this finesse approach because the bait’s silhouette remains distinct against the darker background. You might assume that heavy stain requires a louder, bigger bait, but bass in these environments are frequently pressured and wary. The small profile of a 4- or 5-inch stickbait on a 1/0 hook cuts through the visual noise without triggering the defensive reactions that larger plastics often provoke. The rig’s nose-down orientation ensures it stays in the strike zone, allowing you to present a small, realistic profile that mimics the small forage bass rely on when visibility is reduced by tannins. This subtle presentation works well in grass edges and around wood, where fish are holding close to cover but are too cautious to chase a bulky lure.
>
> Selecting the right color becomes critical when the water takes on a brown or reddish hue. Solid colors like pb&j, dark pumpkin, or baby bass provide the necessary contrast to be seen in the tinted water. These tones stand out against the stained backdrop, helping bass identify the bait’s shape and movement. In clear water, you might reach for watermelon or shad, but in tannic conditions, the darker, more solid hues cut through the murk. The key is to ensure the bait is visible enough to attract attention but not so flashy that it looks unnatural. The O-ring helps secure the hook and bait, preventing the plastic from flying off during the cast, which is essential when you are working tight quarters around grass and wood.
>
> The retrieve strategy must also adapt to the visual limitations of stained water. Since bass rely more on sight in these conditions, you need to give them a clear view of the bait’s action. Dragging the rig slowly along the bottom or hopping it near laydowns and stumps allows the fish to track the movement. The slight undulation of the stickbait as it sinks or is lifted provides the visual cue that triggers a strike. Watch the line closely, as bites in stained water are often subtle, with the bass swimming toward you rather than making a dramatic strike. This patience and attention to detail allow you to capitalize on the rig’s effectiveness in conditions where other presentations might fail.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Tie a Palomar knot to the braid to ensure a strong connection that withstands the leverage of heavy fish. *(judge: plausible)*
> - Position the nail weight so the bait lays flat on the bottom rather than standing upright in current. *(judge: plausible)*
> - Use a straight-shank hook to minimize profile and reduce the chance of the point catching on vegetation. *(judge: supported)*
> **Gear**
> - Select a 7-foot medium-light spinning rod for the sensitivity needed to detect subtle bottom contact and strikes. *(judge: plausible)*
> - Pair the rod with a 3000-series spinning reel to provide the smooth drag required for fighting bass. *(judge: plausible)*
> - Opt for tungsten nail weights because their density allows for smaller profiles that are less visible to fish. *(judge: supported)*
> **Retrieve**
> - Pause the bait on the bottom for three to five seconds to allow curious bass to investigate the presentation. *(judge: plausible)*
> - Lift the rod tip two to three inches to create a subtle hop that mimics a fleeing prey fish. *(judge: plausible)*
> - Watch the line tip closely for sudden twitches or slack that indicate a strike rather than a snag. *(judge: supported)*
> - Maintain constant bottom contact by adjusting the rod angle to keep the bait from drifting off the structure. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too early often results in missed fish because the bait is still in the mouth. *(judge: plausible)*
> - Using too much weight causes the bait to drag heavily, which looks unnatural to wary bass. *(judge: plausible)*
> - Fishing the bait too fast prevents it from settling on the bottom where the fish are feeding. *(judge: plausible)*
> **Conditions**
> - Cold water temperatures slow down bass metabolism, making the slow, subtle presentation of a Neko rig more effective. *(judge: plausible)*
> - The bait struggles in heavy, thick grass where the hook cannot penetrate the vegetation to reach the fish. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-big-bite-baits-trick-stick|Big Bite Baits Trick Stick]]
- [[cat-gary-yamamoto-covert-senko|Gary Yamamoto Covert Senko]]
- [[cat-gary-yamamoto-kut-tail-worm|Gary Yamamoto Kut-Tail Worm]]
- [[cat-gary-yamamoto-senko|Gary Yamamoto Senko]]

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, ledges, stumps)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, ledges, rock)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, stumps)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, ledges, rock)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, stumps)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, ledges, stumps)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, ledges)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: docks, laydowns, stumps)

## Field protocols (AI-generated)

- [[proto-neko-rig|Neko Rig protocols]]
- [[proto-pressured-bass|Fishing Pressured Bass protocols]]

## Related techniques

- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-ned-rig|Ned Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-drop-shot|Drop Shot]]
- [[tech-split-shot-rig|Split Shot / Mid-Strolling]]
- [[tech-senko-dead-sticking|Senko Dead-Sticking]]
- [[tech-stickworm-skipping|Stickworm Skipping Under Docks]]

> [!attention]- Not found / dropped
> - North Florida-specific Neko guidance
> - Wired2Fish/Bass Resource neko articles (403)
> - forage claims

> [!methodology-and-sources]- Sources
> - Outdoor Life: How to Fish the Neko Rig: https://www.outdoorlife.com/fishing/how-to-fish-neko-rig/ (quality: medium)
> - Sports Illustrated Outdoors: 6 best rigs for soft stickbaits: https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass (quality: medium)
> - Tackle Warehouse: How to rig a Neko rig: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-neko-rig-for-bass-fishing.html (quality: high)
> - Tackle Warehouse: Neko Rig Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html (quality: high)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-information/6264/randall-tharp-explains-how-fish-neko-rig (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019 (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-wacky-rig|Wacky Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

