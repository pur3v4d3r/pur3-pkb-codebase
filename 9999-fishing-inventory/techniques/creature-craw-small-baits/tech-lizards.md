---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Lizards
- plastic lizard
- Zoom lizard
- Carolina-rigged lizard
- Texas-rigged lizard
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-texas-rig]]'
- '[[tech-carolina-rig]]'
- '[[tech-weightless-texas-rig]]'
technique_slug: lizards
family: creature-craw-small-baits
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
depth_min_ft: null
depth_max_ft: null
cover:
- submerged-grass
- rock
forage: []
target_species:
- largemouth bass
bait_classes:
- lizard
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 58
ai_claim_count: 12
source_count: 10
filter_season: pre-spawn
filter_clarity: clear
---
# Lizards

> [!abstract] Overview
> Plastic lizards are soft baits with four legs and a tail, most commonly Texas-rigged (or weightless) for cover and Carolina-rigged for bottom dragging. Sources single out the spawn as their best time because nest-guarding bass strike lizard-shaped intruders. They also catch fish year-round.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Lizards]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 58]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear
> - cover: submerged-grass, rock

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ Cover         submerged-grass, rock                          │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fishing shallow cover"| A0["Convert casts to short pitches to effectively catch fish on the rig."]
  Q -->|"Other rigs are not getting bites"| A1["Use a split-shot rig in open, clear water."]
  Q -->|"Visible bed"| A2["Cast the lizard to the edge and let it sit."]
  Q -->|"Plagued by short bites"| A3["Trim the bait or remove appendages to improve the hookup ratio."]
  Q -->|"Fishing heavy cover"| A4["Use a pegged weight so the entire assembly moves together."]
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

- Texas rig is described as the most popular lizard rig. [panfishnation.com](https://panfishnation.com/?p=3345)
- Texas- or Carolina-rigging a soft lizard is a top choice for pros and weekend anglers alike. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- The Texas rig is used most often with plastic worms and lizards. [fieldandstream.com](https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- For a Carolina rig, Texas-rig the worm or lizard but leave the hook eye exposed. [fieldandstream.com](https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- Lizards are among the soft plastics Tackle Warehouse lists for Carolina rigs. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html)
- Split-shot lizard: size 2 or 4 shot 10-18 inches above the hook, for a finesse look. (10-18 in) [panfishnation.com](https://panfishnation.com/?p=3345)
- The Texas rig consists of a hook, a bullet-shaped worm weight, and a soft-plastic bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Lizards are a specific soft-plastic bait type that can be used on a Texas rig to crawl the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Adding a peg stop to a Texas rig prevents the weight from sliding up the line, keeping the presentation compact for heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- The best hook size is usually a 3/0 or 4/0 offset or EWG worm hook. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A Texas rig consists of a bullet weight, a worm hook, and a soft-plastic lure. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- Offset-shank worm hooks are recommended for fishing lizards on a Texas rig. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The hook point must be slipped just under the skin of the bait's back to make the rig weedless. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The Texas Rig keeps the hook point nearly buried in the plastic, making it weedless and adaptable to multiple bait styles. [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- Rotate the hook upward and push the bait body forward to secure the hook point through the plastic without fully exiting. [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- Lizards are recommended to be rigged on a Carolina rig for use in deeper water. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The Texas rig is the most popular rig to be used with lizards. (panfishnation.com)
> - Texas-rigging or Carolina-rigging a soft-plastic lizard is a top choice for pro and weekend bassers alike. (1source.basspro.com)
> - It is used most often with plastic worms and lizards but is also adaptable to other baits, like jerkbaits. (fieldandstream.com)
> - To begin, Texas-rig (see below) a worm or lizard but leave the hook eye exposed. (fieldandstream.com)
> - A wide variety of soft-plastic baits can be successfully fished on a Carolina Rig, including worms, lizards, crawfish, creature baits, and more. (tacklewarehouse.com)
> - place a size 2 or 4 shot weight around 10 to 18 inches above the hook (panfishnation.com)
> - The magic of the Texas rig lies in its simplicity, as it is only comprised of a hook, a bullet-shaped worm weight (either pegged or unpegged), and a soft-plastic bait. (tacklewarehouse.com)
> - This method allows anglers to crawl the bottom with virtually any soft plastic in existence, including worms, creatures, lizards, craws, and more. (tacklewarehouse.com)
> - Adding a peg stop to your Texas rig will prevent the weight from sliding up your line and drastically change its performance. When fishing around heavy cover, pitching into stick ups, or trying to bust through matted cover, a pegged weight helps keep your presentation more compact. (tacklewarehouse.com)
> - Usually the best hook size is a 3/0 or 4/0 offset or EWG (extra wide gap) worm hook. (tacklewarehouse.com)
> - A Texas rig consists of a bullet weight , a worm hook , and a soft-plastic lure . (fieldandstream.com)
> - Offset-shank worm hooks are the gold standard for this technique when fishing with thinner baits, like finesse worms and lizards. (fieldandstream.com)
> - Once the bait is lying straight, slip the point just under the skin of the back of your bait to make the rig weedless. (fieldandstream.com)
> - The Texas Rig keeps the hook point nearly buried in the plastic, making it weedless and adaptable to multiple bait styles. (fieldandstream.com)
> - Rotate the hook until it faces upward toward the worm’s body. Grab the worm right behind the hook bend, push its body slightly forward, then bring it back down on the hook point (fieldandstream.com)
> - Deep diving crank baits and Carolina-rigged soft plastics (worms, lizards, and crawfish) are preferred in the deeper water. (myfwc.com)

## Gear and specs

- Texas-rig kit for a lizard: bullet weight 1/4 to 1 oz and a 3/0 to 5/0 hook. (1/4-1 oz) [panfishnation.com](https://panfishnation.com/?p=3345)
- Carolina leader about 18 inches between rigged hook and a small barrel swivel. (18 in) [fieldandstream.com](https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- Traditional Carolina leader length is 18 to 36 inches. (18-36 in) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html)
- Panfish Nation suggests a Carolina lizard leader of 12 to 48 inches depending on need. (12-48 in) [panfishnation.com](https://panfishnation.com/?p=3345)
- Fluorocarbon is the usual Carolina leader for its sensitivity, low stretch and sink. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html)
- Lizards have a big profile and are decent big-fish baits. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Zoom plastic takes dye well, so lizards can be customised on the water (e.g. chartreuse tails). [tacklewarehouse.com](https://www.tacklewarehouse.com/Zoom_Lizards/descpage-Z6L.html)
- A casting reel with a gear ratio of 6:1 to 7:1 or faster is suitable for Texas rigging. (6:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A 70- or 150-size reel is a good choice because it fits in the palm and allows direct line contact for bite detection. (150 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Fluorocarbon line with a test strength between 12 and 20 pounds is recommended for most Texas rig applications. (12-20 lb test) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A weight range of 1/4 oz to 3/8 oz is generally recommended for fishing a Texas rig. (1/4 oz to 3/8oz oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Bullet-shaped weights are used because their point slides through and over cover to keep the rig weedless. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The rig pairs well with worms and creature baits of various shapes and sizes. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The Carolina Rig uses an 18-inch leader between a swivel and a Texas-rigged hook for bottom-dredging presentations. (18 inches) [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- A brass weight clicking against a glass bead creates noise that helps attract bass on the Carolina Rig. [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- The Texas Rig works well with a 3/0 Gamakatsu offset-shank worm hook. (3/0 hook size) [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- A 3/0 Gamakatsu offset-shank worm hook is recommended for typical 6- or 7-inch soft baits like lizards. (3/0 hook size) [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)

> [!evidence]- Source wording (verbatim, verified against the page)
> - a bullet weight (1/4 ounce to 1 ounce), a 3/0 to 5/0 hook, and your plastic lizard (panfishnation.com)
> - Tie about 18 inches of clear leader between the rigged hook and a small barrel swivel. (fieldandstream.com)
> - The traditional leader length for most Carolina rigging applications is 18 to 36 inches. (tacklewarehouse.com)
> - This should be anywhere from 12 to 48 inches long depending on your needs. (panfishnation.com)
> - This is most often Fluorocarbon Line so anglers can take advantage of its sensitivity, low stretch, and sinking properties. (tacklewarehouse.com)
> - Lizards also have a sizable profile, making them a decent big-fish bait. (1source.basspro.com)
> - Zoom plastic also takes dye very well, enabling you to customize your baits for changing situations while out on the water. (tacklewarehouse.com)
> - Generally speaking, almost any casting reel with a 6:1 to 7:1 gear ratio or faster will set you up for success here. (tacklewarehouse.com)
> - As far as size is concerned, a 70- or 150-size reel makes a great choice and easily fits in the palm of your hand, allowing you to keep your fingers in direct contact with the rod blank and/or your line to help detect subtle bites. (tacklewarehouse.com)
> - For most applications, fluorocarbon lines ranging from 12- to 20-lb test offer the near invisibility, abrasion resistance, and minimal stretch that Texas rigs require. (tacklewarehouse.com)
> - Typically 1/4 oz to 3/8oz is a good weight range when fishing a Texas rig. (tacklewarehouse.com)
> - These bullet-shaped weights help make the rig weedless, as the point slides through and over cover. (fieldandstream.com)
> - there are even more plastic baits you can pair it with, including worms and creature baits of just about every shape and size. (fieldandstream.com)
> - The Carolina Rig uses an 18-inch leader between a swivel and a Texas-rigged hook for bottom-dredging presentations. (fieldandstream.com)
> - On the Carolina Rig, a brass weight clicking against a glass bead creates noise that helps attract bass. (fieldandstream.com)
> - The Texas Rig works well with a 3/0 Gamakatsu offset-shank worm hook. (fieldandstream.com)
> - I use a 3/0 Gamakatsu ­offset-shank worm hook for a typical 6- or 7-inch worm, but any similar style is fine. (fieldandstream.com)

## Retrieve and presentation

- Carolina-rigged lizard: drag along bottom, covers water quickly. [panfishnation.com](https://panfishnation.com/?p=3345)
- Texas-rigged lizard around vegetation: sweep the rod in 2-3 ft sections, then take in slack. (2-3 ft) [panfishnation.com](https://panfishnation.com/?p=3345)
- Split-shot rig suits open, clear water when other rigs are not getting bites. [panfishnation.com](https://panfishnation.com/?p=3345)
- The Texas-rigged lizard can be pitched, flipped and dragged around rocks and heavy vegetation. [panfishnation.com](https://panfishnation.com/?p=3345)
- On a visible bed, cast the lizard to the edge and let it sit. [panfishnation.com](https://panfishnation.com/?p=3345)
- A pegged weight makes the rig more reactive because the entire assembly moves together when action is imparted with the rod tip. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- When you feel a bite, reel down while lowering the rod tip to remove slack before lifting to hook the fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Anglers can work the rig by pitching, flipping, skipping, casting and dragging along the bottom, or hopping it up and down. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- For shallow cover, anglers should convert casts to short pitches to effectively catch fish on the rig. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The Carolina Rig is a common choice for bottom dredging presentations. [fieldandstream.com](https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The Carolina rig excels at working the bottoms with your plastic lizard and will help you cover a lot of water as quickly as possible. (panfishnation.com)
> - sweep your rod to the side in 2 to 3-foot sections of line and then take in the slack (panfishnation.com)
> - This rig works great in open and clear water when other rigs are not producing a bite. (panfishnation.com)
> - The Texas rig can be pitched, flipped, and dragged around structures, rocks, and heavy vegetation. (panfishnation.com)
> - cast your plastic lizard right on the edge of the bed (panfishnation.com)
> - A pegged weight also makes your Texas rig more reactive, as the entire rig moves together when you impart action with the rod tip. When not using a peg, the Texas rig and weight create separation as the lure sinks towards the lake bottom with a slow descent. (tacklewarehouse.com)
> - When you feel a bite reel down as you lower your rod tip, once you have reeled out all the slack in your line, quickly lift the rod tip to drive the hook through the fish’s mouth, ensuring a solid hookset. (tacklewarehouse.com)
> - You can pitch it, flip it, or skip it. You can also cast it, and then drag the rig along the bottom or hop it up and down. (fieldandstream.com)
> - Around the shallow cover, convert those casts to short pitches, and you’ll be catching fish on a Texas rig in no time. (fieldandstream.com)
> - The Carolina Rig is a common choice for bottom dredging. (fieldandstream.com)

## Common mistakes

- To fix short bites, anglers should trim the bait or remove appendages to improve the hookup ratio, especially with large creature baits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When you are plagued by short bites, try trimming your bait down or removing some appendages to boost your hookup ratio, especially if you’re using a large creature bait. (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Lizards usually work best in spring during the spawn. [panfishnation.com](https://panfishnation.com/?p=3345)
- Bass defend nests and may strike a lizard from aggression during the spawn. [panfishnation.com](https://panfishnation.com/?p=3345)
- Lizards can catch bass any time of year. [panfishnation.com](https://panfishnation.com/?p=3345)
- Field & Stream says the Carolina rig works best in more than 10 ft of water after the spawn. (10 ft) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass)
- Braided mainline is suggested when fishing during the spawn or targeting bass in shallow cover to aid extraction. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Fluorocarbon line is useful for clear water and bottom-contact techniques because it sinks and is less visible underwater. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Anglers generally use pegged weights for heavy cover and un-pegged rigs for a finesse approach with a subtle fall in open water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Craw and bluegill patterns become increasingly effective during spring as fish move up to spawn, while natural colors work year-round. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Bright colors like white, chartreuse, and merthiolate are effective for bedding fish or in heavily stained and dirty water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Heavier weights around 1/2 oz are better suited for deeper water and heavier cover. (1/2oz oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Lighter weights around 1/8 oz or weightless setups are better for shallow water and slower sink rates. (1/8oz oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- The Texas rig is primarily fished around cover in water depths of less than 10 feet. (10 feet) [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The rig is effective for finesse fishing in 10 to 15 feet of water around submerged cover like brush piles and rock. (15 feet) [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)
- The rig is particularly effective around shallow vegetation, docks, and wood in all seasons. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - plastic lizards will usually work the best when used in the spring during the time when the bass are spawning. (panfishnation.com)
> - Even if the bass is not hungry, they will often strike a lizard out of aggression during the spawn. (panfishnation.com)
> - Plastic lizards can catch bass during any time of the year (panfishnation.com)
> - it works best in more than 10 feet of water after bass are done spawning (fieldandstream.com)
> - In the event that you are fishing during the spawn or simply targeting bass sheltering in shallow cover, the added power of a braided mainline may be necessary for successful extraction. (tacklewarehouse.com)
> - Fluorocarbon sinks and is less visible underwater than most other fishing lines, making it useful for clear water, leaders, and bottom-contact techniques. (tacklewarehouse.com)
> - As a general rule of thumb, most anglers will add a peg to keep the weight connected to the bait in heavy-cover situations and fish an un-pegged Texas rig for a more finesse approach and a subtle rate of fall in open water. (tacklewarehouse.com)
> - While natural colors like green pumpkin and watermelon produce year-round, craw and bluegill patterns become increasingly effective during the spring as the fish move up to spawn. (tacklewarehouse.com)
> - Bright colors like white, chartreuse, and merthiolate are a great choice once you’ve located bedding fish or are fishing heavily stained and dirty water. (tacklewarehouse.com)
> - Heavier weights around 1/2oz are better for deeper water and heavier cover. (tacklewarehouse.com)
> - Lighter weights around 1/8oz or fishing a weightless Texas Rig are better for shallow water and providing a slower sink rate. (tacklewarehouse.com)
> - This rig is meant to be fished primarily around cover in less than 10 feet of water. (fieldandstream.com)
> - it’s also a great rig for slightly more finesse-style fishing in 10- to 15-feet of water around submerged cover, like brush piles and rock. (fieldandstream.com)
> - When fishing around shallow vegetation, docks, and wood, for example, a light Texas rig with a 3/8- to 1/2-ounce weight rigged with a 4/0 hook and a creature bait can be absolutely killer in winter, spring, summer, and fall. (fieldandstream.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The plastic lizard presents a bulky, four-legged profile that mimics the silhouette of small amphibians or crustaceans. Its broad body and distinct tail create a strong visual signature in the water column. This shape is not subtle, which makes it highly visible to predators scanning for movement. The bait’s design relies on this conspicuousness to draw attention from a distance. Bass often react to the general outline before focusing on specific details. This initial attraction is the primary driver of the first strike. The presentation works by exploiting the predatory instinct to investigate unusual shapes. The legs flap naturally as the bait moves, adding a secondary layer of motion. This combination of size and movement makes the lure stand out against the background. It is a bait that demands attention rather than blending in. The mechanics are simple: present a large, moving object near cover. The bass sees the shape and decides whether it is prey or a threat. This decision process is rapid and often instinctive. The lizard’s profile triggers a defensive or aggressive response. This behavior is most pronounced during specific seasonal windows. The bait’s effectiveness is tied to the fish’s state of mind. When bass are in a reactive mood, the lure’s boldness is an asset. The presentation leverages this aggression to force a strike. The visual impact is the core of the technique. It is a direct appeal to the predator’s senses. The bait does not need to be perfectly realistic to work. It needs to be large enough to be seen and moved enough to be noticed. This straightforward approach makes it a reliable option for various conditions. The mechanics are consistent regardless of the season. The core principle remains the same: offer a large, moving target. The bass’s reaction is the result of this simple interaction. The bait’s design facilitates this response. It is a tool for triggering a specific type of strike. The visual profile is the key element. It works by being obvious and active. This makes it a powerful choice for many fishing scenarios.
>
> ### Building the setup
>
> Start by selecting an offset-shank worm hook, typically a 3/0 or 4/0 size, which pairs well with standard six or seven-inch lizards. Thread a bullet-shaped weight onto your line, then pass the hook point through the weight and up into the plastic body. Rotate the hook upward and push the bait forward so the point slips just under the skin of the back, securing it without fully exiting the material. This configuration keeps the hook point nearly buried, creating a weedless profile that slides through submerged grass and rock. If you intend to fish heavy cover, add a peg stop to prevent the weight from sliding up the line, ensuring the presentation remains compact and reactive when you impart action with the rod tip.
>
> For line selection, fluorocarbon with a test strength between 12 and 20 pounds offers the necessary sensitivity and low visibility, particularly in clear water where bass rely on sight. The bullet weight should generally range from 1/4 to 3/8 ounces, though heavier weights around 1/2 ounce suit deeper water or heavier cover. Lighter weights near 1/8 ounce or a weightless setup work better in shallow areas where a slower sink rate is required. The point of the bullet weight is critical because it slides through and over vegetation, maintaining the weedless integrity of the rig while allowing the bait to crawl along the bottom.
>
> To verify the rig runs true, cast it into open water and observe the action as it sinks. A straight-shank worm hook can help the lizard swim straighter in current, but the offset design is standard for its weedless properties. Watch the line tip for a sudden twitch to distinguish a fish bite from debris, though this is more relevant during the retrieve. Before fishing, ensure the hook point is properly buried by gently tugging the bait; if it slips, re-thread the hook. The compact assembly moves together when you pulse the rod tip, mimicking a struggling prey item that often triggers a reactive strike from nearby bass.
>
> Adjust your gear to match the technique. A 70- or 150-size reel fits in the palm, allowing direct line contact for bite detection, while a gear ratio of 6:1 to 7:1 suits the Texas rig. A medium-heavy rod provides the backbone needed to set hooks in heavy cover. By combining the correct hook, weight, and line, you create a reliable system that handles the specific demands of fishing lizards around structure, ensuring the bait presents naturally and hooks fish effectively when they strike.
>
> ### Choosing the gear
>
> Select a medium-heavy rod to provide the backbone needed for setting hooks in heavy cover. A 7 to 7.5 foot length offers a good balance of power and control. This rod action helps absorb the shock of a strike while allowing for accurate casts. The reel should be a casting type with a gear ratio of 6:1 to 7:1. This ratio provides a good balance of speed and power for retrieving the bait. A 70- or 150-size reel fits comfortably in the palm, allowing for direct line contact. This setup enhances bite detection, especially in clear water. For line, fluorocarbon with a test strength of 12 to 20 pounds is recommended. It sinks and is less visible, making it ideal for bottom-contact techniques. Braided mainline can be used during the spawn or in shallow cover to aid in extraction. The choice of line affects how the bait moves and how bites are felt. Heavier weights, around 1/2 ounce, are better for deeper water and heavier cover. Lighter weights, around 1/8 ounce, are suitable for shallow water and slower sink rates. The weight choice directly impacts depth control and the bait’s presentation. A heavier weight allows for faster descent and better penetration of cover. A lighter weight provides a more subtle fall, which can be effective in finesse situations. The gear choices work together to create a cohesive system. The rod, reel, line, and weight must be compatible to function effectively. This integration ensures that the bait is presented as intended. The feel of the setup is influenced by the rod’s action and the line’s sensitivity. Depth control is determined by the weight and line type. Hookups are improved by the rod’s power and the hook’s size. Each component plays a specific role in the overall performance. The goal is to create a setup that is both effective and comfortable to use. The right gear makes a significant difference in the outcome. It is important to choose components that complement each other. This ensures that the rig performs at its best. The selection of gear is a critical part of the fishing process. It should be tailored to the specific conditions and target species. The right setup can mean the difference between a catch and a miss. Paying attention to these details is essential for success.
>
> ### Working the bait
>
> The Texas rig remains the dominant setup for lizards, relying on a bullet weight and an offset hook to navigate heavy cover without snagging. You secure the bait by slipping the hook point just under the skin of the back, rotating it upward, and pushing the body forward so the point stays buried. This configuration allows you to pitch, flip, or drag the lure along the bottom with confidence. For shallow vegetation, convert long casts into short pitches to maintain control. When working around rocks or dense grass, sweep the rod in short sections of two to three feet, then take in the slack to keep the presentation compact. A pegged weight prevents the bullet from sliding up the line, ensuring the entire assembly moves together when you impart action with the rod tip. This reactive movement is vital when you need to hop the bait up and down or drag it through tight spaces.
>
> Depth control depends heavily on your weight selection and rigging style. Lighter weights, such as one-eighth ounce, suit shallow water where a slower sink rate keeps the bait in the strike zone. Heavier weights, around one-half ounce, handle deeper water and heavier cover better. If you move to a Carolina rig for bottom dragging, the presentation changes entirely. You Texas-rig the lizard but leave the hook eye exposed, attaching it to a leader between eighteen and thirty-six inches long. This setup allows the bait to swim straighter and cover water quickly. The brass weight clicking against a glass bead creates noise that attracts bass, while the leader length keeps the bait away from the swivel. Fluorocarbon is the preferred material for this leader because it sinks and offers low stretch, giving you direct line contact for bite detection.
>
> Reading bites on a Texas rig requires attention to the line tip. A sudden twitch or a heavy drag often signals a fish, distinguishing it from debris snagging the hook. When you feel a bite, reel down while lowering the rod tip to remove slack before lifting to hook the fish. This technique prevents the hook point from being pulled out of the lizard's mouth. If you find yourself dealing with short bites where the fish spits the bait, trim the appendages or remove legs to improve the hookup ratio. Using a hook that is too small for the body allows fish to spit the bait easily, so ensure your hook size matches the lizard. A three-zero or four-zero offset hook is generally the best choice for typical six or seven-inch lizards, providing the necessary penetration power while maintaining a weedless profile.
>
> ### Reading conditions
>
> Spring marks the peak efficiency for this bait, as bass shift their focus from feeding to territorial defense. During the spawn, nest-guarding fish will strike at the lizard-shaped intrusion with aggressive intent, making this period the most productive window for the presentation. While the technique remains effective year-round, the biological driver during this specific season transforms the lure from a forage imitation into a trigger for protective aggression. You should adjust your retrieval speed to match the metabolic state of the fish, noting that cold water in early spring slows their reactions. A slow-moving lizard becomes more attractive than a fast one in these conditions, allowing the bass time to process the silhouette before striking. This patience is essential when the water is clear, as the fish can see the bait from a distance and require a realistic, unhurried presentation to commit.
>
> Water clarity dictates your color choice and line selection. In clear water, natural patterns like craw or bluegill mimicry work well, especially as spring progresses and fish move up to spawn. If the water is stained or dirty, bright colors such as white, chartreuse, or merthiolate become more effective, cutting through the murk to provide a visible target. Fluorocarbon line is particularly useful here because it sinks and is less visible underwater, which is critical for bottom-contact techniques. When fishing in clear water, the low visibility of the line helps maintain the illusion of a natural creature moving through the water column. This transparency is a significant advantage when targeting wary fish that have seen many lures.
>
> Temperature and depth interact to determine your weight selection. Lighter weights around 1/8 oz or weightless setups are better for shallow water and slower sink rates, allowing the bait to hover just above the bottom. Heavier weights around 1/2 oz are better suited for deeper water and heavier cover, ensuring the bait reaches the strike zone quickly. The Texas rig is primarily fished around cover in water depths of less than 10 feet, while the Carolina rig works best in more than 10 ft of water after the spawn. You must match the weight to the depth to keep the bait in the zone where the bass are holding. This adjustment ensures that the bait moves naturally without dragging excessively or floating too high.
>
> Wind and light further refine your approach. A pegged weight makes the rig more reactive because the entire assembly moves together when action is imparted with the rod tip. This is useful in windy conditions where you need to maintain control over the bait’s movement. In low light, the vibration of the bait becomes more important, and letting the bait rest on the bottom for three seconds can entice a curious bass to investigate. This pause allows the fish to detect the bait through lateral line sense rather than vision. By adjusting your retrieve to include these pauses, you increase the chances of a strike in varying light conditions.
>
> ### Cover and structure
>
> Submerged grass and rock formations are the primary targets for this technique. The Texas rig is well-suited for crawling the bottom around these structures, as the weedless design allows the bait to move through vegetation without getting hung up. The bullet-shaped weight slides through and over cover, keeping the rig weedless and adaptable to multiple bait styles. When approaching heavy vegetation, convert casts to short pitches to effectively catch fish on the rig. This method reduces the chance of the bait getting snagged on the way in and allows for precise placement near the cover. The rig pairs well with worms and creature baits of various shapes and sizes, making it versatile for different cover types.
>
> Rock structures offer a different challenge, requiring a more deliberate approach. The Texas-rigged lizard can be pitched, flipped, and dragged around rocks, using the weight to navigate the irregular bottom. A peg stop on the rig prevents the weight from sliding up the line, keeping the presentation compact for heavy cover. This compactness is crucial when fishing tight to rock piles, where space is limited and the bait needs to stay close to the hook. The rig is effective for finesse fishing in 10 to 15 feet of water around submerged cover like brush piles and rock. This depth range allows the bait to move naturally while staying within the strike zone of the bass.
>
> For deeper water, the Carolina rig becomes the preferred choice. Lizards are recommended to be rigged on a Carolina rig for use in deeper water, where the Texas rig might struggle to maintain the desired presentation. The Carolina rig uses an 18-inch leader between a swivel and a Texas-rigged hook for bottom-dredging presentations. This setup allows the bait to move freely while the weight slides along the bottom, covering water quickly. A brass weight clicking against a glass bead creates noise that helps attract bass on the Carolina Rig, adding an auditory element to the visual presentation. This noise can be particularly effective in deeper water where the fish might be less reactive to visual cues alone.
>
> Avoid casting too far from cover, as bass prefer to stay near structure. This behavior means that the bait needs to be presented close to the cover to trigger a strike. If you are fishing in open water, the split-shot rig suits clear water when other rigs are not getting bites. This finesse look can be effective in situations where the fish are not aggressive enough to strike a larger presentation. By varying your approach based on the cover type, you can maximize your chances of success. The key is to match the bait’s movement to the environment, whether it is crawling through grass, dragging over rock, or hovering in deeper water.
>
> ### Mistakes and fixes
>
> One of the most frequent errors involves using a hook that is too small for the body of the lizard. When this happens, the fish often spits the bait before you can secure a firm hold, resulting in a frustrating series of near misses. The solution is straightforward: match the hook size to the plastic. A 3/0 or 4/0 offset or EWG worm hook is generally the best fit for typical six- or seven-inch soft baits. This size ensures the point penetrates deeply enough to anchor the fish while keeping the rig weedless. If you continue to experience short bites, trimming the bait or removing some appendages can also improve the hookup ratio, especially when using larger creature baits.
>
> Another common pitfall is casting too far from the cover where the bass are holding. Because these fish prefer to stay near structure, a long cast often results in missed strikes as the bait travels through open water. To correct this, convert your long casts into short pitches. This technique allows you to place the lizard precisely at the edge of submerged grass or rock, where the fish are most likely to ambush. By staying close to the structure, you increase the chances of a reactive strike.
>
> Finally, many anglers fail to adjust their retrieve speed to the conditions. In cold water, a fast-moving lizard is often ignored because the bass metabolism is slowed. Instead, let the bait rest on the bottom for a few seconds to entice a curious fish to investigate. Pulsing the rod tip can also mimic a struggling prey item, triggering a reactive strike. If you are fishing in heavy cover, using a pegged weight helps the rig move together, making it more reactive to your rod tip movements. These adjustments ensure the presentation remains effective and natural.
>
> ### Adjusting when it is not working
>
> When the bites stop, the first change to make is often the weight. If you are fishing in shallow water or need a slower sink rate, switch to a lighter weight, such as 1/8 oz, or even a weightless setup. Conversely, if you are targeting deeper water or heavier cover, a heavier weight around 1/2 oz will keep the bait in the strike zone. The choice of weight should always align with the depth and the density of the cover you are fishing.
>
> Next, consider the size of the bait. If you are experiencing short bites, trimming the lizard or removing some appendages can improve the hookup ratio. A smaller profile may also be more effective if the fish are being selective. Adjusting the size of the bait can make a significant difference in how the fish respond to your presentation.
>
> Color is the next variable to tweak. In clear water, natural colors like craw or bluegill patterns are often the most effective. However, in stained or dirty water, bright colors like white, chartreuse, or merthiolate can stand out and attract strikes. During the spawn, bright colors are particularly effective for bedding fish. Experiment with different colors to see what the fish are keying on.
>
> Speed and location are the final adjustments. If the fish are not biting, try slowing down your retrieve. Letting the bait rest on the bottom for a few seconds can entice a curious bass to investigate. If that does not work, move your location. Pitching the lizard to the edge of submerged grass or rock, where the fish are most likely to ambush, can often produce results. By systematically adjusting weight, size, color, speed, and location, you can find the combination that triggers a strike.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Fishing in stained or tannic water requires a different approach than clear water. In these conditions, bass often rely on vibration and contrast to locate prey. A lizard performs exceptionally well in stained water because its big profile and movement create a strong visual and sensory cue. To maximize this, choose a bright color like chartreuse or white, which stands out against the dark, tea-colored water. These colors are particularly effective for bedding fish or in heavily stained environments.
>
> The presence of grass edges and wood provides ideal ambush points for bass. To present the lizard safely in these areas, use a Texas rig with a pegged weight. This setup keeps the hook point nearly buried in the plastic, making it weedless and adaptable to multiple bait styles. The bullet-shaped weight slides through and over cover, keeping the rig weedless and allowing you to fish heavy vegetation without getting hung up. This is crucial for maintaining a consistent presentation in grassy areas.
>
> Retrieve speed is also important in these conditions. A slow, steady drag along the bottom can be very effective, as it allows the lizard to move naturally through the water. Pulsing the rod tip can also mimic a struggling prey item, triggering a reactive strike. In cold water, a slow-moving lizard is often more attractive than fast ones, so adjust your retrieve speed accordingly. By adapting your color, rig, and retrieve to the conditions, you can effectively target bass in stained, grassy, and tannic waters.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Using a worm hook with a straight shank helps the lizard swim straighter in current. *(judge: plausible)*
> **Gear**
> - A 7 to 7.5 foot medium-heavy rod provides the backbone needed to set hooks in heavy cover. *(judge: plausible)*
> - A 10:1 gear ratio reel allows for faster retrieves when covering large areas of water. *(judge: plausible)*
> - Bullet weights between 1/8 and 3/4 ounce are typical for keeping lizards in the strike zone. *(judge: plausible)*
> **Retrieve**
> - Pulsing the rod tip mimics a struggling prey item, which often triggers a reactive strike. *(judge: plausible)*
> - Letting the bait rest on the bottom for three seconds can entice a curious bass to investigate. *(judge: plausible)*
> - Watching the line tip for a sudden twitch helps distinguish a fish bite from debris. *(judge: plausible)*
> **Mistakes**
> - Using a hook that is too small for the lizard body allows the fish to spit the bait. *(judge: supported)*
> - Casting too far from cover often results in missed strikes because bass prefer to stay near structure. *(judge: plausible)*
> **Conditions**
> - Lizards perform exceptionally well in stained water where bass rely on vibration to locate prey. *(judge: plausible)*
> - Cold water in early spring slows bass metabolism, making a slow-moving lizard more attractive than fast ones. *(judge: plausible)*
> - Heavy timber and brush piles offer the ideal ambush points where lizards can be presented safely. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-zoom-5-lizard|Zoom 5" Lizard]]

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: rock, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: rock, submerged-grass)
- [[loc-black-creek|Black Creek]] (cited cover: submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: submerged-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: submerged-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: submerged-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: submerged-grass)

## Field protocols (AI-generated)

- [[proto-lizard|Lizard protocols]]

## Related techniques

- [[tech-texas-rig|Texas Rig]]
- [[tech-carolina-rig|Carolina Rig]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-creature-baits|Creature Baits]]
- [[tech-craw-baits|Craw / Crawdad Baits]]

> [!attention]- Not found / dropped
> - north florida use (no source found)
> - temperature ranges
> - Bassmaster/MLF lizard articles (not found)
> - wired2fish lizard article (403)

> [!methodology-and-sources]- Sources
> - Bass Pro Shops 1Source: A Guide to Soft Baits That Bass Love: https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love (quality: medium)
> - Field & Stream: Four Must-Know Soft Bait Rigs: https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs (quality: medium)
> - Field & Stream: Carolina Rig Fishing for Bass: https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass (quality: medium)
> - Panfish Nation: Tips & Tricks When Using Plastic Lizards For Bass Fishing: https://panfishnation.com/?p=3345 (quality: low)
> - Tackle Warehouse: How-To Rig A Carolina Rig: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html (quality: high)
> - Tackle Warehouse: Zoom Lizards (product page): https://www.tacklewarehouse.com/Zoom_Lizards/descpage-Z6L.html (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.fieldandstream.com: https://www.fieldandstream.com/fishing/texas-rig-fishing-bass/ (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/fishing/four-must-know-soft-bait-rigs (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-texas-rig|Texas Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-carolina-rig|Carolina Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

