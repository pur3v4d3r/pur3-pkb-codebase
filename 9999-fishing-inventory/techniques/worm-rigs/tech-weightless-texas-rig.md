---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Weightless Texas Rig / Texposed
- Weightless Texas rig
- Texposed
- weightless T-rig
- unweighted Senko
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-texas-rig]]'
- '[[tech-wacky-rig]]'
- '[[tech-senko-dead-sticking]]'
technique_slug: weightless-texas-rig
family: worm-rigs
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: 6
cover:
- stumps
- laydowns
- shallow-grass
- grass-edges
- docks
- lily-pads
forage: []
target_species:
- largemouth bass
bait_classes:
- stick-worm
- plastic-worm
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 83
ai_claim_count: 15
source_count: 12
filter_season: pre-spawn
filter_clarity: clear
---
# Weightless Texas Rig / Texposed

> [!abstract] Overview
> A weightless Texas rig is a soft stickbait or worm on an offset worm hook with the point buried so it is weedless and no sinker is used, letting the bait sink slowly and horizontally. It is fished around shallow cover such as pads, laydowns, docks and grass edges, mostly in clear to somewhat stained water, by letting it fall on a slack line and watching the line for a bite.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Weightless Texas Rig / Texposed]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 83]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear, stained
> - depth: ? to 6 ft
> - water temperature: 60 to 75 F
> - cover: stumps, laydowns, shallow-grass, grass-edges, docks, lily-pads

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         stumps, laydowns, shallow-grass, grass-edges,  │
│               docks, lily-pads                               │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Line jumps or moves during the fall"| A0["Set the hook hard immediately."]
  Q -->|"No strike on the initial drop"| A1["Glide bait ahead with rod tip, then lower for a short swan dive."]
  Q -->|"Bites are tough"| A2["Deadstick the bait on the bottom and do nothing."]
  Q -->|"No bite during the fall"| A3["Give the worm a couple of hops off the bottom and repeat."]
  Q -->|"Fishing in and around cover"| A4["Sink bait into cover, lift out, drop back down, and repeat."]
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

- Simplest and most popular way to fish a soft stickbait; weedless and workable through pads, weed clumps, slop edges, docks and laydowns. [si.com](https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass)
- With no weight the stickbait sinks slowly alongside and within vegetation or structure for a natural look. [si.com](https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass)
- Pro Sam Newby rigs the 5-inch Senko Texas style with no weight the large majority of the time. (90 percent) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Tackle Warehouse names the straight, tex-posed weedless Texas rig as a standard way to rig a worm (shown for floating worms). [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/floating-worm-patterns-techniques-for-bass-fishing.html)
- The classic weighted Texas rig uses a bullet-style weight positioned above the hook. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- To make the rig weedless, poke the tip of the hook back through the worm or creature bait to prevent weeds from interfering with the hookset. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact to reduce weeds on the line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The author prefers an unpegged Texas rig in most scenarios to maximize the action of the soft plastic. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- To assemble the rig, thread the bullet weight onto the line and tie the line to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Placing a bobber stopper above the bullet weight keeps the rig together for easier passage through grass holes but reduces bait action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a bobber stopper with a streamlined bait and heavier weight allows the rig to slip through thick grass and reach the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Rig the hook through the middle of the worm to create movement from both ends. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Use an O-ring or silicone tube to reinforce the worm and prevent tearing. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Rig the hook point parallel with the worm for a weedless approach around heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Rig the hook directly through the tubing to expose the hook point and improve hook-up ratios. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A weightless Texas-rig is the simplest and most popular method to fish a soft stickbait. This is a weedless presentation that can be worked through any and all structure, including pads, weed clumps, over the edge of slop, or alongside and under boat docks and laydowns. (si.com)
> - Rigged this way, without any weight, allows the stickbait to slowly sink alongside and within any vegetation or structure (si.com)
> - When Newby fishes a Senko, he rigs the 5-inch size Texas style without a weight 90 percent of the time. (majorleaguefishing.com)
> - The first is a straight version, just like how you would rig on a tex-posed weedless Texas-rig. (tacklewarehouse.com)
> - Perhaps the most classic ways how to Texas rig is with a bullet-style weight above the hook. (mysterytacklebox.com)
> - By poking the tip of your hook back through your worm or creature bait, you can ensure that weeds and algae won’t impact the action of your lure or interfere with your hookset. (dwr.virginia.gov)
> - The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. (outdoorlife.com)
> - sometimes it can help to add a small rubber peg, also known as a bobber stopper, on the line above the bullet weight to keep the weight and bait in contact to reduce the amount of weeds that could get stuck on your line (outdoorlife.com)
> - In most scenarios, however, I prefer to go with an unpegged Texas rig to maximize the action of my soft plastic. (outdoorlife.com)
> - Thread your bullet weight onto your line. Then, using a Palomar knot , tie your line to the Texas rig hook. (outdoorlife.com)
> - Putting a bobber stopper above your bullet weight can keep the entire rig together, allowing it to slip in and out of holes in the grass more easily. The downside is that you don’t get nearly as much action from your soft plastic. (outdoorlife.com)
> - This streamlined bait paired with a bobber stopper and heavier bullet weight allows the Texas rig to slip through thicker grass and find its way to the bottom where hungry bass are waiting to ambush. (outdoorlife.com)
> - To create the unique action that generates movement from both the head and tail, you'll need to rig your finesse hook through the middle of the worm. (tacklewarehouse.com)
> - to maximize the longevity of each worm use an O-ring or silicone tube to reinforce the worm and extend the life of your soft plastics (tacklewarehouse.com)
> - Experiment with rigging your hook point parallel with the worm for a more weedless approach around heavy cover (tacklewarehouse.com)
> - if you need to improve your hook-up ratios, rig the hook directly through the tubing to expose the hook point (tacklewarehouse.com)

## Gear and specs

- Offset shank worm hook sized to the stickbait. (4/0-5/0 hook size) [si.com](https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass)
- Bassmaster pro uses a 5/0 offset shank EWG hook on a 5-inch Senko and 6/0 on a 6-inch. (5/0 (5-in), 6/0 (6-in) hook size) [outdoorlife.com](https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/)
- Newby goes to a 2/0 superline worm hook and 10-lb fluorocarbon when bass are line shy, but misses fewer strikes on a 4/0 hook and 20-lb line when bass tolerate it. (10-20 lb test) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Jay Yelas fishes weightless worms on a 6.5 ft medium spinning outfit with 10 lb fluorocarbon. (10 lb test) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- For a weightless Senko in grass: 30 lb braid for heavy weeds or 15 lb fluorocarbon in open water. (30 braid / 15 fluoro lb test) [majorleaguefishing.com](https://majorleaguefishing.com/?p=157861)
- The size of the weight depends on cover thickness, depth, desired action, and wind conditions. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- For shallow waters between one and five feet deep, use a bullet weight ranging from one-sixteenth ounce to one-eighth ounce to create a slow-falling presentation. (1/16-1/8 ounce) [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Place a bobber stop above the free-sliding bullet weight to keep it in a fixed position when fishing heavy cover like thick brush or grassy banks. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Using an ultralight combo or sensitive rod helps you feel the bottom of the water and react better to bumps and bites. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Typical bullet weights for a Texas rig range from 1/8-ounce to 1/2-ounce, made of lead or tungsten. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Recommended soft plastics for the Texas rig include stick baits, ribbontail worms, creature baits, and crawfish imitators. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A low-profile baitcasting reel with a solid drag is preferred for controlling the rig when casting and fighting bass in grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bullet weights between 1/8 ounce and 1/2 ounce are typically used for Texas rig setups. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- 12-pound fluorocarbon line is suggested because its slow-sinking nature helps the bait's action as it falls through the water column. (12 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 3000-size spinning reel or larger is preferred to pick up line quickly and provide cranking power for larger fish. (3000 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- When using casting gear, a 100-150 size reel with a 7:1 to 8:1 gear ratio is suggested for quick line retrieval. (100-150 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Anglers typically use 10-20 lb braided mainline for strength and 8-15 lb fluorocarbon leaders to disguise the presentation. (10-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- For casting gear used around heavy cover or with larger worms, straight fluorocarbon line in 12-20 lb test is commonly preferred. (12-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Use a wacky hook with a weedguard when fishing around thick vegetation to reduce hang-ups. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- A size #1 or 1/0 wacky worm hook is considered the standard size for fishing a weightless wacky worm. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- A sinking stickbait is the recommended bait type because its slow and subtle fall makes the rig popular. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- A 3/0 EWG hook, such as the Berkley Fusion19 Superline, is a standard choice for Texas rigging due to its sharpness and reliability. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Depending on the size of the stickbait you are tossing, go with a 4/0 or 5/0 offset shank worm hook for best results. (si.com)
> - Use a 5/0 offset shank EWG hook on the 5-inch Senko, and a 6/0 on the 6-inch Senko. (outdoorlife.com)
> - If bass are line shy, he matches the Senko with a 2/0 superline worm hook and 10-pound-test Berkley Vanish fluorocarbon line. But, he misses fewer strikes when bass will tolerate a 4/0 hook and 20-pound line. (majorleaguefishing.com)
> - Yelas fishes his weightless worms on a 6 1/2-foot medium-action spinning outfit with 10-pound-test fluorocarbon line. (fieldandstream.com)
> - I like 30-pound-test braid for heavy weeds, or 15-pound-test fluorocarbon for open water. (majorleaguefishing.com)
> - Long-casting, punching vegetation, pitching, and flipping are the typical styles of fishing that require a weight, the size of which depends on cover thickness, depth, desired action, wind, and a host of other variables. (mysterytacklebox.com)
> - For shallow waters (1 to 5 feet), I recommend a 1/16-ounce to 1/8-ounce bullet weight, which helps create a slow-falling lure. (dwr.virginia.gov)
> - Additionally, using a bobber stop above the free-sliding bullet weight will keep it in a fixed position, which can be useful when fishing heavy cover such as thick brush or grassy banks. (dwr.virginia.gov)
> - Using an ultralight combo or sensitive rod can help you really feel out the bottom of the water and react better to bumps and bites. (dwr.virginia.gov)
> - Typically a lead or tungsten bullet weight from ⅛-ounce to ½-ounce. (outdoorlife.com)
> - I recommend using a stick bait, a ribbontail worm, a creature bait, or a crawfish imitator. (outdoorlife.com)
> - As for the baitcasting reel, I prefer a low-profile reel with a solid drag. The low-profile reel gives me even more control when I’m casting or pitching the Texas rig in and around the grass. (outdoorlife.com)
> - Typically, I stay within ⅛-ounce to ½-ounce for my bullet weights. (outdoorlife.com)
> - look no further than 12-pound Sunline Super FC Sniper Fluorocarbon Line . The fluorocarbon line will be the best option for your Texas rig as the line is slow sinking in and of itself, helping the action of your bait as it falls through the water column. (outdoorlife.com)
> - Try using a 3000-size spinning reel or larger for weightless wacky worms, as every turn of the reel handle will pick up more line than spinning reels with a smaller spool, and the larger handle will also provide increased cranking power for big fish. (tacklewarehouse.com)
> - If you prefer using casting gear for this technique, a 100-150-size casting reel with a 7:1 – 8:1 gear ratio will pick up line quickly and offer plenty of line capacity. (tacklewarehouse.com)
> - Most anglers look for added strength of a no-stretch braided mainline in the 10-20lb range to deliver the power needed for positive hooksets and use fluorocarbon leaders of 8-15lb test to help disguise their presentation. (tacklewarehouse.com)
> - When using casting gear, you are typically fishing a larger worm or around heavy cover, so most anglers prefer straight fluorocarbon in 12-20lb test and will choose line size based on water clarity, species, and thickness of the cover present. (tacklewarehouse.com)
> - If you are fishing around thick vegetation try using a wacky hook with a weedguard to reduce hang-ups (tacklewarehouse.com)
> - A size #1 or 1/0 wacky worm hook is the standard size for fishing a weightless wacky worm. (tacklewarehouse.com)
> - A sinking stickbait is the best type of bait to use with a wacky rig. The slow and subtle fall that is produced with a sinking stickbait is what has made wacky rigging so popular. (tacklewarehouse.com)
> - My choice is almost always a 3/0 Berkley Fusion19 Superline EWG Hook . These hooks are sharp and have never let me down. (outdoorlife.com)

## Retrieve and presentation

- Let it sink on controlled slack line (a tight line pulls it ahead unnaturally) and set hard when the line jumps or moves. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- If there is no strike on the first drop, glide the bait ahead with the rod tip, then lower it for a short swan dive. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Newby lets the line sag in a loose bow so the bait free-falls without resistance. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Cast right at cover rather than past it. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- With weightless versions most bites come on the fall, before the bait reaches bottom. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/)
- The bait stays in the water column longer before gently resting on the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- Deadsticking the bait on the bottom is effective when bites are tough. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- Selecting different bullet weight sizes allows the angler to control the bait's fall rate, making it sink slowly or quickly to the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Without a bobber stopper, the weight sinks to the bottom while the soft plastic glides slowly, creating enticing action as the weight is hopped. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Jigging the rig involves sinking it into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bass typically follow the slow-moving rig and strike when the angler stops the drag, feeling compelled to eat the bait. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Anglers should impart less action during the retrieve to increase the number of bites with this lure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- The lure's subtle action allows for stealthy, pinpoint pitches to specific targets. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Brightly colored braided line is preferred to detect bites, as a small jump in the line is often the only indicator when the worm falls slowly. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Let the worm fall slowly to the bottom and watch the line for bites during the descent. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- If no bite occurs during the fall, give the worm a couple of hops off the bottom and repeat. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Without a bobber stopper, the weight sinks to the bottom while the soft plastic glides slowly, creating enticing action for bass. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)
- Hopping the weight along the bottom causes the soft plastic to dance behind it, creating unique action that is hard to replicate with other techniques. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)
- Jigging the rig involves sinking the bait into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)

> [!evidence]- Source wording (verbatim, verified against the page)
> - After casting the bait to a likely bass lair, let it sink freely on controlled slack line (a tight line will pull the bait ahead unnaturally). When you see the line jump or move, respond with a hard hookset (fieldandstream.com)
> - If no strike occurs on the initial drop, glide the Senko ahead by raising the rod tip. Then lower the tip to let the bait perform a short swan dive (fieldandstream.com)
> - He lets the line sag to the water in a loose bow so the Senko can free fall without any resistance. (majorleaguefishing.com)
> - Cast right to the cover, not past it. (fieldandstream.com)
> - With the weightless versions, most of the bites come in the fall, before the bait hits bottom. (outdoorlife.com)
> - The weightless property of the rig allows an angler to keep the bait in the water column longer before coming to a gentle rest on the bottom. (mysterytacklebox.com)
> - This, coupled with deadsticking (literally letting the bait sit on bottom and do nothing), can be a highly effective technique when the bite is tough. (mysterytacklebox.com)
> - With the ability to select any size bullet weight, you have all of the power to have your soft plastic slowly sink through the water column, or have it rocket to the bottom. (outdoorlife.com)
> - Without a bobber stopper, on a slack line, your bullet weight will sink to the bottom, but your soft plastic will slowly glide towards the bottom while enticing hungry bass into biting. As you hop the weight along, the soft plastic will dance behind it (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. In the same way I would work a football jig in and around cover, allowing the bait to sink down into the cover and then lifting it out, dropping it back down in, and repeating that cycle (outdoorlife.com)
> - As the bass is following the slow moving rig they’re looking for an opportunity to strike, but once you stop the drag, they’ll suddenly be right on top of the bait and feel like they have to eat it. (outdoorlife.com)
> - look into why imparting less action during the retrieve is key to getting more bites with the weightless wacky worm. (tacklewarehouse.com)
> - the subtle action of a weightless wacky worm allows anglers to make pinpoint pitches to targets with a stealthy and methodical approach. (tacklewarehouse.com)
> - Brightly colored braided fishing lines are preferred to provide high visibility for easier bite detection, as weightless worms often get bit when falling slowly on a slackline, and a small jump in the line is the only indicator. (tacklewarehouse.com)
> - Cast towards your target, let the worm fall slowly to the bottom and pay close attention to your line. (tacklewarehouse.com)
> - If you don't get bit as the worm is falling, give it a couple of hops off the bottom, reel up, and repeat. (tacklewarehouse.com)
> - Without a bobber stopper, on a slack line, your bullet weight will sink to the bottom, but your soft plastic will slowly glide towards the bottom while enticing hungry bass into biting. (outdoorlife.com)
> - As you hop the weight along, the soft plastic will dance behind it, leaving space between the weight and the bait, causing action in the soft plastic that’s hard to replicate using any other technique. (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. In the same way I would work a football jig in and around cover, allowing the bait to sink down into the cover and then lifting it out, dropping it back down in, and repeating that cycle seems to trigger their predatory feeding response. (outdoorlife.com)

## Common mistakes

- Yamamoto uses a pressure set (no sweeping hookset) when casting a Senko; the bass hooks itself as it swims off. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Using a weight that is too heavy causes the lure to drag the bottom and risk getting snagged, while a weight that is too light may not reach the target depth. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Losing fish in thick grass is common, but the Texas rig leads to fewer lost fish compared to other popular grass fishing options. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a lighter action rod when fishing in heavier grass is less safe than using a heavier action rod. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Gary Yamamoto slams bass with the conventional cross-their-eyes hookset when he flips and pitches a Senko, but he never sets the hook when he casts the bait. (majorleaguefishing.com)
> - If the weight is too heavy, the lure will drag the bottom and risk getting snagged; conversely, a weight that is too light may not reach the depth you are targeting. (dwr.virginia.gov)
> - Not every hooked fish will end up in your hands, they’re pretty good at digging into the thickest weed patch they can find to avoid capture. The Texas rig, however, seems to be a technique that leads to fewer lost fish than other popular grass fishing options. (outdoorlife.com)
> - But, if you plan to fish in heavier grass, a heavier action rod will always be a safer bet. (outdoorlife.com)

## Conditions: season, clarity, depth, temperature

- Weightless Texas rig works best in clear to somewhat stained water. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Yelas says weightless worms catch bass in water from 60 to 75 degrees F. (60-75 F) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Shallow cover holding bass, including grass topping out about 6 ft down. (6 ft) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Unweighted Senko is used on heavily pressured fish. [majorleaguefishing.com](https://majorleaguefishing.com/?p=157861)
- Fine around shallow shoreline cover like stumps, laydowns and patchy grass. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Heavier weights work well in warmer water because bass are more active and willing to chase the lure. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- In dirty water, a quicker, heavier Texas rig is ideal because bass rely on their lateral line to detect vibrations. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- This technique is particularly useful in clear or cold water where fish are finicky. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- The rig is effective for sight fishing in calm, shallow water or holes in vegetation. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted)
- The Texas rig is effective for fishing warm water ponds from the bank or targeting deep underwater structures from a boat. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- The rig shines when fished in and around underwater vegetation or in laydowns along the bank. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The best grass lines for this technique consist of two different types of grass converging together, such as milfoil and hydrilla. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Creature baits like the Zoom Baby Brush Hog are effective around laydowns during early summer. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 7-inch worm rigged with a smaller bullet weight works well in younger, emergent grasses by dancing just above the grass. (7 inch) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The weightless wacky worm is effective during spring and early summer when bass are shallow, bedding, or guarding fry. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Target shallow water areas with vegetation, deep water access near spawning grounds, docks, brush piles, or reeds. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Worms with less salt sink slower, ideal for skipping under docks and overhanging cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Worms packed with salt fall faster and allow anglers to work them more aggressively. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Use natural colors in clear water and dark or bright variations for dirty water situations. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Introduce natural shad patterns with purple and orange accents in spring to match prominent forage. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- The Texas rig is described as a best option for early summer action. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)

> [!evidence]- Source wording (verbatim, verified against the page)
> - works best in clear to somewhat stained water (fieldandstream.com)
> - catch bass in water temperatures ranging from 60 to 75 degrees. (fieldandstream.com)
> - Newby casts the Senko to any shallow cover that holds bass, such as visible aquatic vegetation, laydowns, boat docks and submerged grass that tops out as deep as 6 feet or so beneath the surface. (majorleaguefishing.com)
> - Most often, I use it where the fish have been hammered and have seen about every other lure there is. (majorleaguefishing.com)
> - No matter how you rig them, these worms are deadly around shallow shoreline cover, such as stumps, laydown trees, and patchy grass. (fieldandstream.com)
> - Typically, when the water is warmer bass are more active and willing to chase a lure. Thus, a heavier weight works well in these conditions. (mysterytacklebox.com)
> - Likewise, in dirty water bass rely more heavily on their lateral line which detects vibrations and movements in the water. This is also an ideal time for a quicker, heavier Texas rig. (mysterytacklebox.com)
> - This is particularly useful in clear or cold water where fish may be more finicky. (mysterytacklebox.com)
> - Weightless Texas rigs are also great for sight fishing in calm, shallow water or fishing holes in vegetation. (mysterytacklebox.com)
> - The Texas rig is a great setup for fishing warm water ponds from the bank or hitting deep underwater structures off your johnboat. (dwr.virginia.gov)
> - it truly shines in and around underwater vegetation or in laydowns along the bank (outdoorlife.com)
> - I’ve found over the years that the best grass line or weed bed consists of two types of grass converging together. Whether that’s milfoil and hydrilla, eelgrass and waterweed, or any other combination you can dream up (outdoorlife.com)
> - When fishing around laydowns in the early summer, I often find myself reaching for some type of creature bait like a Zoom Baby Brush Hog . (outdoorlife.com)
> - When fishing in younger, emergent grasses, I tend to rig up a 7-inch Berkley PowerBait Power Worm . The action in the tail is unbeatable, and when I put on a smaller bullet weight, this worm dances through the water column just above the grass (outdoorlife.com)
> - A powerful lure during the Spring and early Summer, weightless wacky worms are ideal for skipping into shallow areas where bass are bedding, tempting fry guarders, or targeting post-spawn fish that have moved off the bank and are keyed in on the shad spawn. (tacklewarehouse.com)
> - Try targeting shallow water areas with vegetation, deep water access near spawning grounds, docks, brush piles, or reeds. (tacklewarehouse.com)
> - The slower sinking action of worms with less salt is ideal for skipping under docks and overhanging cover (tacklewarehouse.com)
> - while worms packed with salt fall faster and allow anglers to work them more aggressively. (tacklewarehouse.com)
> - typically you want to lean toward natural colors in clear water and switch to dark or bright variations for dirty water situations. (tacklewarehouse.com)
> - As shad and bluegill start to become more prominent in shallow waters during the Spring, don't be afraid to introduce some natural shad patterns or colors with purple and orange accents to match the hatch. (tacklewarehouse.com)
> - The Texas rig just might be a bass angler’s best option for early summer action. (outdoorlife.com)

## Florida notes

- Docks ringed by hydrilla and milfoil are cited as places to fish stickbaits with weedless hooks (source does not mention Florida). [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - laydowns, or docks that are surrounded by grasses like hydrilla and milfoil. (outdoorlife.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The weightless Texas rig relies on gravity and drag to move a soft stickbait through the water column without the artificial pull of a sinker. By burying the hook point deep inside the plastic, you create a weedless profile that slides over submerged wood and vegetation without catching. This design allows the bait to sink slowly and horizontally, mimicking the natural drift of a small forage fish or worm moving through the current. In clear to somewhat stained water, this subtle, unweighted presentation is less likely to spook wary fish that are holding tight to cover such as stumps, laydowns, and grass edges. The bait’s slow descent gives it time to settle naturally into pockets of grass where bass hold, presenting a natural look that triggers feeding responses in fish that might ignore a faster, weighted presentation.
>
> Bass often follow the slow-moving rig and strike when the angler stops the drag, feeling compelled to eat the bait. Most bites come on the fall, before the bait reaches the bottom, because the fish are reacting to the subtle action and the bait's position in the water column. This technique is particularly useful in clear or cold water where fish are finicky, as the unweighted bait moves with the water rather than against it. The rig is effective for sight fishing in calm, shallow water or holes in vegetation, allowing you to target specific ambush points with precision. The natural swimming action of the bait, combined with the lack of a visible weight, makes it an ideal choice for heavily pressured fish that have learned to avoid unnatural presentations.
>
> When you cast right at cover rather than past it, the bait moves directly into the bass's strike zone. This pinpoint accuracy is crucial for triggering feeding responses, as the fish are more likely to strike a bait that appears to be in their immediate environment. The rig's ability to work through pads, weed clumps, and slop edges without snagging allows you to fish areas that are otherwise inaccessible. The slow, subtle action of the bait, combined with the weedless design, creates a presentation that is both effective and reliable, making it a go-to technique for anglers targeting bass in shallow, vegetated areas.
>
> ### Building the setup
>
> Rigging the weightless Texas rig starts with selecting an offset shank worm hook sized to match your stickbait, typically ranging from 4/0 to 5/0 for a 5-inch bait. You thread the line through the hook eye and tie it using a Palomar knot to ensure a secure connection with minimal bulk. Next, you insert the hook into the middle of the worm to create movement from both ends, then bury the hook point back through the plastic to make the rig weedless. This step is critical for preventing snags on submerged wood and vegetation, allowing the bait to slide over cover without catching. The hook should be positioned so the point faces the bait's belly, creating a weedless profile that maintains a natural swimming action.
>
> Choosing the right hook size is essential for hooking up with fish. A 5/0 offset shank EWG hook works well with a 5-inch Senko, while a 6/0 is better suited for a 6-inch bait. If you are fishing in clear water where bass are line shy, you might opt for a smaller 2/0 superline worm hook paired with 10-lb fluorocarbon. However, if the bass tolerate a heavier setup, a 4/0 hook with 20-lb line can improve your hook-up ratio. The key is to balance the hook size with the bait and the line strength to ensure you can set the hook firmly without tearing the bait out of the fish's mouth.
>
> To check that the bait runs true, you should cast it into the water and observe its fall. The bait should sink slowly and horizontally, without twisting or diving. If it moves unnaturally, adjust the hook position or the way it is buried in the plastic. A properly rigged bait will glide through the water, mimicking the natural movement of forage. This natural presentation is what triggers the feeding responses in bass, making the weightless Texas rig an effective choice for fishing in shallow, vegetated areas.
>
> ### Choosing the gear
>
> Selecting the right rod and reel is fundamental to the success of the weightless Texas rig. A 7-foot medium power spinning rod provides the sensitivity needed to feel subtle strikes and the backbone to set hooks in thick cover. This setup allows you to detect the small jumps in the line that indicate a bite, which is crucial when fishing a bait that moves slowly and subtly. A low-profile baitcasting reel with a solid drag is also a good option, especially when fishing in grass, as it gives you better control over the rig during casting and fighting. The gear ratio of the reel should be fast enough to retrieve line quickly, but not so fast that it compromises your ability to feel the bait's action.
>
> Line choice is another critical factor. Fluorocarbon line between 10 and 20 pounds is typically chosen for its low visibility and abrasion resistance against rough wood and rocks. In clear water, a lighter line like 10-lb fluorocarbon can help you present the bait more naturally, while in heavier cover, a stronger 20-lb line provides the necessary strength to fight fish. The slow-sinking nature of fluorocarbon also helps the bait's action as it falls through the water column, making it more effective in triggering bites. If you are fishing in dirty water, a heavier line might be necessary to ensure the bait reaches the bottom and maintains its action.
>
> Weight selection is minimal in this setup, as the rig is unweighted. However, if you need to add a small weight to reach deeper water, a bullet weight ranging from one-sixteenth ounce to one-eighth ounce can create a slow-falling presentation. This weight should be small enough to not alter the bait's natural action but heavy enough to help it reach the target depth. The key is to balance the weight with the bait and the line to ensure the rig moves naturally and effectively through the water. By choosing the right gear, you can maximize the effectiveness of the weightless Texas rig and increase your chances of catching bass in shallow, vegetated areas.
>
> ### Working the bait
>
> The primary action for this presentation is the fall. Because there is no weight dragging the bait, it sinks slowly and horizontally through the water column. This natural descent is where most strikes occur, often before the plastic even touches the bottom. You should cast directly at the target cover rather than past it, allowing the bait to drop into the zone where bass are holding. Keep the line in a loose bow so the bait free-falls without resistance. A tight line pulls the bait ahead unnaturally, disrupting its subtle movement and making it look suspicious to wary fish. Watch the line closely, as a small jump or sudden twitch is frequently the only sign of a strike. When you see that movement, set the hook hard. Many anglers prefer a pressure set, letting the bass hook itself as it swims off, which is particularly effective with soft stickbaits that have a natural swimming action.
>
> If the bait does not draw a strike during the initial drop, you can introduce slight movement to trigger a reaction. Glide the bait ahead with the rod tip, then lower it for a short swan dive. This imparts a subtle action that mimics a struggling prey item without being overly aggressive. Alternatively, you can deadstick the bait on the bottom, letting it rest quietly in the vegetation. This approach is effective when bites are tough and fish are less willing to chase. The key is to impart less action during the retrieve, as the lure's subtle movement allows for stealthy, pinpoint pitches to specific targets. Bass often follow the slow-moving rig and strike when the angler stops the drag, feeling compelled to eat the bait.
>
> Depth control is achieved by selecting the right bait and line combination. A sinking stickbait is recommended because its slow and subtle fall makes the rig popular. Using a lighter line, such as 10 to 15 pound test fluorocarbon, helps the bait sink more slowly, which is ideal for clear water where fish are finicky. In heavier cover, you might use 30 pound braid for strength, but be aware that this can affect the bait's fall rate. The goal is to let the bait stay in the water column longer before gently resting on the bottom. This extended time in the strike zone increases your chances of a bite. Remember that the size of the weight, if used, depends on cover thickness and desired action, but for a weightless rig, the bait's natural buoyancy and shape dictate the presentation.
>
> ### Reading conditions
>
> This technique excels in clear to somewhat stained water, where the natural look of the unweighted bait is less likely to spook wary fish. It is particularly useful in clear or cold water where fish are finicky and less likely to commit to a presentation. Water temperatures between 60 and 75 degrees Fahrenheit are ideal for this approach, as bass are actively feeding in shallow, vegetated areas during these conditions. The rig works well from pre-spawn through post-spawn, summer, and fall, but it shines during spring and early summer when bass are shallow, bedding, or guarding fry. During these periods, the subtle action of the weightless rig is less likely to spook fish that are highly alert to movement.
>
> Clarity plays a significant role in how you present the bait. In clear water, natural colors are preferred, as they blend in with the environment and reduce the chance of spooking fish. In stained or dirty water, you might use dark or bright variations to make the bait more visible, as bass rely more on their lateral line to detect vibrations in low-visibility conditions. However, the weightless presentation is still effective in stained water, provided the bait is visible enough to attract attention. Wind and light also influence the effectiveness of the rig. Calm conditions are ideal for sight fishing in shallow water or holes in vegetation, as the bait's subtle movement is more apparent. In windy conditions, the bait may be pushed around more, which can either help or hinder your presentation depending on the situation.
>
> Seasonal changes affect where and how you fish the rig. In early summer, the rig is a best option for targeting shallow cover holding bass, including grass topping out about 6 ft down. During the spawn and post-spawn periods, the rig is effective for fishing around docks, laydowns, and grass edges, where bass are holding. In the fall, as water temperatures drop, the rig remains effective, but you may need to adjust your presentation to account for the fish's reduced activity. The key is to match the bait's action to the conditions, using a slower, more subtle presentation in clear, cold water and a slightly more aggressive approach in warmer, stained water. By reading the conditions and adjusting your presentation accordingly, you can maximize your chances of success with this versatile technique.
>
> ### Cover and structure
>
> The weightless Texas rig is designed to work through heavy cover, including stumps, laydowns, shallow-grass, grass-edges, docks, and lily-pads. It is weedless and workable through pads, weed clumps, slop edges, docks, and laydowns, making it ideal for fishing around shallow cover. The lack of weight allows the bait to sink slowly alongside and within vegetation or structure, providing a natural look that is less likely to spook fish. This makes it particularly effective for fishing in and around underwater vegetation or in laydowns along the bank. The rig is also suitable for fishing around docks ringed by hydrilla and milfoil, where bass often hold. The best grass lines for this technique consist of two different types of grass converging together, such as milfoil and hydrilla, as these areas often hold more fish.
>
> When approaching cover, cast right at the target rather than past it. This ensures the bait drops into the zone where bass are holding and reduces the chance of it moving away from the fish's ambush zone. For example, when fishing around lily-pads, cast the bait into the holes between the pads, allowing it to sink slowly into the vegetation. When fishing around docks, cast the bait under the structure, letting it fall into the water column below. For grass edges, cast the bait into the edge of the grass, allowing it to sink slowly into the vegetation. The key is to let the bait settle naturally into pockets of grass where bass hold, as this increases your chances of a bite.
>
> There are some cover types that you might skip when using this rig. For example, very thick, matted grass that is difficult to penetrate may not be suitable for this presentation, as the bait may get tangled or lost. Similarly, very deep water areas where the bait is unlikely to reach the bottom may not be ideal, as the weightless presentation is most effective in shallow water. However, the rig can be used in deeper water if you adjust your presentation, such as using a heavier bait or a different retrieve style. The key is to match the bait and presentation to the cover, ensuring that the bait is presented in a way that is natural and attractive to bass. By selecting the right cover and approaching it with the right technique, you can maximize your chances of success with this versatile rig.
>
> ### Mistakes and fixes
>
> The most frequent error involves failing to bury the hook point properly, which leads to frequent snags on vegetation. When you cast into a laydown or grass edge, the exposed point catches on stems and twigs, wasting time and potentially losing the bait. To correct this, ensure you poke the tip of the hook back through the worm or creature bait to create a weedless profile. This modification allows the rig to slide over submerged wood and vegetation without catching, maintaining a natural swimming action while preventing the hook from snagging on the structure you are targeting.
>
> Another common mistake is using a line that is too heavy for your rod, which causes casting issues and reduces sensitivity to light bites. If your setup feels stiff, you may miss subtle twitches or slack in the line that indicate a strike. Switching to a lighter fluorocarbon line, such as 10 or 12 pounds, improves your ability to feel the bottom and react to bumps. This sensitivity is critical because bass often follow the slow-moving rig and strike only when the angler stops the drag, feeling compelled to eat the bait. A sensitive rod helps you detect these small movements before the fish spits the hook.
>
> Casting too far past the target cover is a third significant error, resulting in missed strikes because the bait moves away from the fish's ambush zone. Bass hold in specific pockets near stumps, docks, or grass edges, and a bait that drifts beyond this zone loses its effectiveness. Instead of casting past the cover, aim right at it. This precision allows the bait to fall slowly alongside and within the vegetation, presenting a natural look that triggers feeding responses. By keeping the bait close to the structure, you increase the likelihood of a strike during the descent.
>
> Finally, using a pressure set rather than a sweeping hookset can lead to missed opportunities. When a bass strikes a weightless rig, it often hooks itself as it swims off. A hard, sweeping motion can pull the hook out of the fish's mouth. Instead, apply a firm pressure set to secure the fish. This technique works well with the offset hook design, which allows the point to embed itself in the fish's jaw without the need for aggressive manipulation. By adjusting your hookset technique, you reduce the number of lost fish and improve your overall success rate.
>
> ### Adjusting when it is not working
>
> When bites stop coming, the first adjustment to consider is the weight of your rig. Using a weight that is too heavy causes the lure to drag the bottom and risk getting snagged, while a weight that is too light may not reach the target depth. For shallow waters between one and five feet deep, try a bullet weight ranging from one-sixteenth ounce to one-eighth ounce to create a slow-falling presentation. This lighter weight allows the bait to sink slowly, giving bass more time to react to the natural movement. If the water is deeper or the cover is thicker, you may need to increase the weight slightly to maintain control and reach the bottom.
>
> Next, adjust the size of your bait. A 5-inch stickbait is a standard choice, but if bass are not responding, try a smaller or larger option. A 7-inch worm rigged with a smaller bullet weight works well in younger, emergent grasses by dancing just above the grass. The size of the bait should match the forage available in the area, and a smaller bait can sometimes trigger more strikes when fish are being selective. Experiment with different sizes to find the one that best mimics the local prey.
>
> Color is the third adjustment to consider. In clear water, use natural colors to match the environment and avoid spooking wary fish. In dirty or stained water, switch to dark or bright variations to increase visibility. Bass rely on their lateral line to detect vibrations in murky conditions, so a high-contrast color can help them find the bait. Introduce natural shad patterns with purple and orange accents in spring to match prominent forage, and use darker colors in the fall when water clarity decreases.
>
> Speed is the fourth adjustment. Impart less action during the retrieve to increase the number of bites with this lure. The subtle action allows for stealthy, pinpoint pitches to specific targets. If you are jigging the rig, sink it into cover, lift it out, drop it back down, and repeat the cycle to trigger feeding responses. This slow, methodical approach keeps the bait in the water column longer, giving bass more opportunities to strike. Adjust your retrieve speed based on the activity level of the fish, slowing down when they are less aggressive.
>
> Finally, change your location. Move to different shallow cover holding bass, including grass topping out about 6 ft down, stumps, laydowns, and patchy grass. The best grass lines for this technique consist of two different types of grass converging together, such as milfoil and hydrilla. By targeting these specific areas, you increase your chances of finding active fish. If one spot is not producing, move to another and continue to adjust your presentation based on the conditions.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Fishing in stained or tannic water requires a different approach than clear water, as bass rely more on their lateral line to detect vibrations. In these conditions, a quicker, heavier Texas rig is ideal because it creates more movement and vibration, helping the fish locate the bait. However, the weightless version can still be effective if you adjust your retrieve to impart more action. Jigging the rig involves sinking it into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. This method creates enticing action that is hard to replicate with other techniques, and it works well in stained water where visibility is limited.
>
> Grassy edges and wood are prime targets in stained water, as bass often hold near these structures to ambush prey. The weightless rig allows the bait to sink slowly alongside and within the vegetation, presenting a natural look that is less likely to spook wary fish. Cast right at the cover rather than past it, and let the bait fall on a controlled slack line. This technique allows the bait to settle naturally into pockets of grass where bass hold, increasing the likelihood of a strike. If there is no strike on the first drop, glide the bait ahead with the rod tip, then lower it for a short swan dive.
>
> Color selection is critical in stained water. Use dark or bright variations to increase visibility, as bass rely on their lateral line to detect vibrations. Natural colors may not be as effective in these conditions, so switch to high-contrast colors that stand out against the background. Introduce natural shad patterns with purple and orange accents in spring to match prominent forage, and use darker colors in the fall when water clarity decreases. The right color can make a significant difference in your success rate.
>
> Speed and location are also important factors. Impart less action during the retrieve to increase the number of bites with this lure, but be prepared to adjust your speed based on the activity level of the fish. Move to different shallow cover holding bass, including grass topping out about 6 ft down, stumps, laydowns, and patchy grass. The best grass lines for this technique consist of two different types of grass converging together, such as milfoil and hydrilla. By targeting these specific areas and adjusting your presentation, you can adapt the weightless Texas rig to succeed in stained, grassy, and tannic waters.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Burying the hook point deep inside the plastic prevents snags on submerged wood while maintaining a natural swimming action. *(judge: plausible)*
> - Using a Palomar knot secures the line to the eyelet with minimal bulk, ensuring smooth casting and reliable strength. *(judge: plausible)*
> - Positioning the hook so the point faces the bait's belly creates a weedless profile that slides over vegetation without catching. *(judge: supported)*
> **Gear**
> - A 7-foot medium power spinning rod provides the sensitivity needed to feel subtle strikes and the backbone to set hooks in thick cover. *(judge: plausible)*
> - Fluorocarbon line between 10 and 20 pounds is typically chosen for its low visibility and abrasion resistance against rough wood and rocks. *(judge: supported)*
> - Offset worm hooks ranging from 3/0 to 6/0 are standard, with larger sizes accommodating bigger baits and stronger fish. *(judge: supported)*
> **Retrieve**
> - Allowing the bait to drift freely on slack line lets it settle naturally into pockets of grass where bass hold. *(judge: supported)*
> - Watching the line for sudden twitches or slack indicates a strike, prompting an immediate hookset to secure the fish. *(judge: supported)*
> - Pausing the bait after a short twitch gives it time to sink deeper, covering more vertical water column effectively. *(judge: plausible)*
> **Mistakes**
> - Casting too far past the target cover often results in missed strikes because the bait moves away from the fish's ambush zone. *(judge: supported)*
> - Using a line that is too heavy for the rod can cause casting issues and reduce sensitivity to light bites. *(judge: plausible)*
> - Failing to bury the hook point properly leads to frequent snags on vegetation, wasting time and potentially losing the bait. *(judge: plausible)*
> **Conditions**
> - This technique excels during spring and early summer when bass are actively feeding in shallow, vegetated areas. *(judge: plausible)*
> - Clear water conditions favor this presentation because the natural look of the unweighted bait is less likely to spook wary fish. *(judge: supported)*
> - Temperatures between 65 and 75 degrees Fahrenheit typically see increased activity, making weightless presentations highly effective for catching bass. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-big-bite-baits-tour-swim-worm|Big Bite Baits Tour Swim Worm]]
- [[cat-big-bite-baits-trick-stick|Big Bite Baits Trick Stick]]
- [[cat-gary-yamamoto-senko|Gary Yamamoto Senko]]
- [[cat-strike-king-3x-zero-sinking-stick-worm|Strike King 3X Zero Sinking Stick Worm]]
- [[cat-strike-king-kvd-perfect-plastics-ocho|Strike King KVD Perfect Plastics Ocho]]
- [[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]]
- [[cat-zoom-trick-worm|Zoom Trick Worm]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-3x-zero-sinking-stick-worm-01-bama-craw.webp\|140]]<br>[[cat-strike-king-3x-zero-sinking-stick-worm|Strike King 3X Zero Sinking Stick Worm]] | ![[cat-strike-king-kvd-perfect-plastics-ocho-01-blue-craw.webp\|140]]<br>[[cat-strike-king-kvd-perfect-plastics-ocho|Strike King KVD Perfect Plastics Ocho]] | ![[cat-strike-king-rage-db-craw-01-bama-craw.webp\|140]]<br>[[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]] |

## Waters with matching cited cover

- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, lily-pads, shallow-grass, stumps)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, lily-pads, shallow-grass, stumps)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps)
- [[loc-orange-lake|Orange Lake]] (cited cover: docks, grass-edges, lily-pads, shallow-grass)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, shallow-grass, stumps)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, shallow-grass)

## Field protocols (AI-generated)

- [[proto-weightless-texas-rig|Weightless Texas Rig protocols]]
- [[proto-trick-worm|Trick Worm protocols]]

## Related techniques

- [[tech-texas-rig|Texas Rig]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-senko-dead-sticking|Senko Dead-Sticking]]
- [[tech-stickworm-skipping|Stickworm Skipping Under Docks]]
- [[tech-neko-rig|Neko Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-carolina-rig|Carolina Rig]]
- [[tech-ned-rig|Ned Rig]]

> [!attention]- Not found / dropped
> - Texposed-specific hook/line guidance
> - Weightless-specific North Florida tannic/tidal guidance
> - Wired2Fish/Bassmaster pages (403/404 to plain HTTP)

> [!methodology-and-sources]- Sources
> - Field & Stream: Wacky-style weighted Senko tactics: https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics (quality: medium)
> - Major League Fishing: Rules of the soft stick: https://majorleaguefishing.com/?p=144775 (quality: high)
> - Major League Fishing: unweighted Senko article: https://majorleaguefishing.com/?p=157861 (quality: high)
> - Outdoor Life: 6 of the Best Ways to Rig a Senko (Bassmaster pro): https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/ (quality: medium)
> - Outdoor Life: How to Fish a Wacky Rig: https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/ (quality: medium)
> - Sports Illustrated Outdoors: 6 best rigs for soft stickbaits: https://www.si.com/onsi/fishing/bass-fishing/6-best-rigs-soft-stickbait-senko-catch-more-bass (quality: medium)
> - Tackle Warehouse: Floating Worm Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/floating-worm-patterns-techniques-for-bass-fishing.html (quality: high)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/how-to-texas-rig-weighted-unweighted (quality: medium)
> - dwr.virginia.gov: https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/ (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/ (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/texas-rig-explained (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-texas-rig|Texas Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-wacky-rig|Wacky Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

