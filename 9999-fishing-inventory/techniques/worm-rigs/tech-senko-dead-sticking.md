---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- deadsticking a stickworm
- do-nothing Senko
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-weightless-texas-rig]]'
- '[[tech-wacky-rig]]'
- '[[tech-stickworm-skipping]]'
technique_slug: senko-dead-sticking
family: worm-rigs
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
- stained
depth_min_ft: null
depth_max_ft: 6
cover:
- laydowns
- docks
- shallow-grass
- grass-edges
- wood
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
claim_count: 58
ai_claim_count: 14
source_count: 9
filter_season: pre-spawn
filter_clarity: clear
---
# Senko Dead-Sticking

> [!abstract] Overview
> Dead-sticking a Senko means casting a weightless stickbait (Texas-rigged or wacky) and letting it sit nearly motionless on the bottom or in the cover for long pauses, with only slow drags or twitches between rests. Pros use it on pressured fish and when bass will look but not chase, watching the line for bites.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Senko Dead-Sticking]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 58]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear, stained
> - depth: ? to 6 ft
> - cover: laydowns, docks, shallow-grass, grass-edges, wood

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         laydowns, docks, shallow-grass, grass-edges,   │
│               wood                                           │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bait rests on bottom, no strike felt"| A0["Watch line for jumps; respond with hard hookset immediately."]
  Q -->|"Bass ignore initial drop and rest"| A1["Hot-crank worm several feet to trigger reflex strikes."]
  Q -->|"No rise after a couple of twitches"| A2["Reel worm back in quickly and try another piece of cover."]
  Q -->|"Bait rolls over during twitches"| A3["Rig worm perfectly straight to prevent major line twist."]
  Q -->|"Bass are lethargic or unwilling to chase"| A4["Use weightless wacky worm to pick apart areas."]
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

- Newby rigs the 5-inch Senko Texas style without weight nearly always. (90 percent) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Dead-sticking or light jigging is usually enough to get bites on a wacky rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- The wacky rig is tied by placing a 3/0 Owner Mosquito live-bait hook through the worm's midsection. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- An O-ring rig uses a 1/4-inch inside diameter O-ring placed around the worm's midsection to secure the hook. (1/4 inch) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- To install the O-ring rig, spread the ring with pliers and slip the hook underneath so it is belted at the eye. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Using an O-ring helps keep the Senko worm intact and durable during multiple strikes. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A Texas-rigged Senko is matched with a 1/4-to 5/8-ounce bullet sinker for flipping into dense cover. (1/4 ounce) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Varying the hook size allows the angler to adjust the sinking speed of the Senko to match the depth and mood of the fish. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A Senko is rigged on a light 1/4-ounce Texas rig for effective shallow water fishing. (1/4 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Senkos should be fished weightless to allow them to fall naturally and attract bass. [bassonline.com](https://bassonline.com/successful-fall-bass-fishing-florida/)
- Wacky Senkos are used as a primary presentation for targeting spawning bass on flats. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When Newby fishes a Senko, he rigs the 5-inch size Texas style without a weight 90 percent of the time. (majorleaguefishing.com)
> - Typically, either dead sticking or lightly jigging your wacky rig will be enough to get some bites (outdoorlife.com)
> - fixing a 3/0 Owner Mosquito live-bait hook at the worm’s midsection. This allows both ends of the bait to dance and flutter freely. (fieldandstream.com)
> - placing a 1/4-inch (inside diameter) O-ring around the worm’s midsection like a belt. (fieldandstream.com)
> - Use needle-nose pliers to spread the O-ring, then slip a 3/0 Owner Mosquito live-bait hook underneath so that it’s belted to the worm just at the eye. (fieldandstream.com)
> - Using an O ring helps keep your senko worm intact and more durable during multiple strikes. (fieldandstream.com)
> - Yamamoto matches a Texas-rigged Senko with a 1/4-to 5/8-ounce bullet sinker when he flips and pitches the bait into dense grass (fieldandstream.com)
> - By varying the hook size, you can make the worm sink faster or slower to match the mood and depth of the fish. (fieldandstream.com)
> - Rigging a Senko on a light, ¼-ounce Texas rig and fishing it through shallow areas can be extremely effective. (fieldandstream.com)
> - To get the best results with Senkos, use them weightless to let them fall naturally and attract bass. (bassonline.com)
> - The go-to spring pattern is targeting spawning flats with wacky Senkos and weightless flukes. (fishusa.com)

## Gear and specs

- Bright braid helps you see the small line jump on slack-line bites. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- A 5-inch Senko or YUM Dinger worm is recommended for this technique. (5 inches) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A very small split shot can be added to the line 12 inches above the hook to control depth. (12 inches) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A Gamakatsu Finesse Weedless hook is recommended for wacky-rigging Senkos because its built-in weedguard is effective. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A 6- to 8-inch straight-tail Senko is preferred over a ribbon-tail because it exhibits more erratic movements when twitched. (6-8 inch) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Filling the reel only two-thirds full minimizes line twist by preventing fluorocarbon line from popping off the spool in coils. (two-thirds full) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A 7-foot 2-inch medium action spinning rod is recommended for making long, accurate casts with the rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- A lightweight spinning reel with a high-speed gear ratio is ideal for quickly picking up slack after a bite. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- Gary Yamamoto Senko stick baits are preferred because their high salt content adds action and increases fall rate. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- A 6'10" to 7' medium spinning rod is recommended for working wacky rigs in clear water. (6'10"–7' length) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Brightly colored braided fishing lines are preferred to provide high visibility for easier bite detection, as weightless worms often get bit when falling slowly on a slackline, and a small jump in the line is the only indicator. (tacklewarehouse.com)
> - Many lure companies have introduced Senko spin-offs ranging from 3 to 7 inches, but the 5-inch models work best. (fieldandstream.com)
> - you can add a very small split shot to the line about 12 inches above the hook to get the worm down. (fieldandstream.com)
> - The hook in the photo, by the way, is a Gamakatsu Finesse Weedless model, that comes with a built-in weedguard that actually works. I have never found a better hook for wacky-rigging. (fieldandstream.com)
> - He typically opts for a 6- to 8-inch straight-tail worm, which he says exhibits more erratic movements than a ribbon-tail when twitched. (fieldandstream.com)
> - Yelas minimizes this by filling his reel only two-thirds full, which keeps the fluorocarbon line from popping off the spool in coils. (fieldandstream.com)
> - At 7 feet, 2 inches and a medium action, this rod is specifically designed for making long, accurate casts with a wacky rig. (outdoorlife.com)
> - I would recommend going with a lightweight spinning reel that offers a high-speed gear ratio. That will be important for quickly picking up the slack in your line (outdoorlife.com)
> - I’ve almost exclusively used a Gary Yamamoto Senko . The high salt content in their soft plastic stick bait just seems to add more action and increases the fall rate (outdoorlife.com)
> - Finesse: 6'10"–7' medium spinning rods for wacky rigs, shaky heads, and drop shots in clear water. (fishusa.com)

## Retrieve and presentation

- Newby dead-sticks for 30-45 seconds at a time. (30-45 sec) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Reason: bass swim over, look, and eventually take a taste. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Between rests: slow sideways sweep and dead-stick again, or a twitch or two. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Over submerged grass he repeats sweep and dead-stick until the bait falls off the grass edge. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Rod held level and pointed to the side of the bait after the cast. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Alton Jones drops it, lets it quiver, pulls it ahead and, if ignored, hot-cranks it and kills it. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Let it fall to the bottom then inch it slowly. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/)
- The retrieve involves dropping the bait slowly to let it quiver on the bottom, then pulling it ahead and letting it fall. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- If the initial presentation is ignored, the angler should hot-crank the worm several feet to trigger reflex strikes. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Let the bait sink freely on controlled slack line, responding with a hard hookset when the line jumps. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- If no strike occurs, glide the bait by raising the rod tip, then lower it to let the bait perform a short swan dive. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- After letting the worm sink until almost out of sight, gently twitch the rod tip to make the worm shoot sideways to trigger strikes. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Allowing a green plastic worm to sit motionless for up to two minutes before retrieving can trigger strikes. (2 minutes) [bassonline.com](https://bassonline.com/successful-fall-bass-fishing-florida/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - I normally dead-stick the bait for 30 to 45 seconds (majorleaguefishing.com)
> - A lot of bass swim over and look at it, and they will finally have to take a taste of it. (majorleaguefishing.com)
> - On some days, he must drag the Senko very slowly with a sideways sweep of the rod and dead-stick it again. At other times, bass respond better to a twitch or two before the bait sinks back to the bottom. (majorleaguefishing.com)
> - When fishing over submerged grass, he continues the sweep-dead-stick routine until the Senko falls off the edge of the grass line. (majorleaguefishing.com)
> - After casting the Senko, Newby holds his rod level with the water and points it nearly 90 degrees to the side of the bait. (majorleaguefishing.com)
> - Should bass ignore this, he hot-cranks the worm several feet and kills it, triggering reflex strikes. (fieldandstream.com)
> - Let the bait fall all the way to the bottom on the initial cast, then inch it slowly along the bottom. (outdoorlife.com)
> - dropping it slowly and letting it quiver on the bottom. Then I repeatedly pull the bait ahead and let it fall. (fieldandstream.com)
> - he hot-cranks the worm several feet and kills it, triggering reflex strikes. (fieldandstream.com)
> - let it sink freely on controlled slack line (a tight line will pull the bait ahead unnaturally). When you see the line jump or move, respond with a hard hookset (fieldandstream.com)
> - If no strike occurs on the initial drop, glide the Senko ahead by raising the rod tip. Then lower the tip to let the bait perform a short swan dive (fieldandstream.com)
> - If they aren’t, let the worm sink until it’s almost out of sight, then gently twitch your rod tip to make the worm shoot sideways. (fieldandstream.com)
> - Allowing a green plastic worm to sit for up to two minutes before retrieving can also trigger strikes. (bassonline.com)

## Common mistakes

- Strikes come on the fall or while the bait rests, so watch the line since bites are not felt. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- Yamamoto never sets the hook when casting a Senko, letting the bass hook itself. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- The standard wacky rig often fails because the hook rips through the bait, ruining it after a single catch. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Overfishing the presentation should be avoided; if no rise occurs after a couple of twitches, the worm should be reeled in quickly to try new cover. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Rigging the worm perfectly straight is essential to prevent it from rolling over during twitches, which causes major line twist. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Anglers should avoid sticking to one motion and instead be willing to try different actions with the rod throughout the day. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The strike may come on the initial fall or when the bait rests on the bottom. (majorleaguefishing.com)
> - Gary Yamamoto slams bass with the conventional cross-their-eyes hookset when he flips and pitches a Senko, but he never sets the hook when he casts the bait. (majorleaguefishing.com)
> - One bass is about all you get with the standard wacky rig senko worm because the hook rips through the bait and ruins it. (fieldandstream.com)
> - Don’t overfish it,” Yelas cautions. “If you don’t get a rise out of a bass after a couple of twitches, reel the worm back in quickly and try another piece of cover. (fieldandstream.com)
> - You also have to rig the worm perfectly straight; otherwise it’ll roll completely over when you twitch it—a major cause of line twist. (fieldandstream.com)
> - it’s important to keep an open mind and be willing to try introducing different actions to the bait throughout the day. You never know, you might just find a special motion (outdoorlife.com)

## Conditions: season, clarity, depth, temperature

- Works best for Newby in clear water, still catches in stained. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- In cold water a natural slack-line fall is likely best for a wacky rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- Weightless wacky worm is a pick for lethargic, spooky bass unwilling to chase. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Used where fish are heavily pressured. [majorleaguefishing.com](https://majorleaguefishing.com/?p=157861)
- Cast to shallow cover; grass tops about 6 ft down. (6 ft) [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- The weightless Texas rig works best in clear to somewhat stained water and is less effective in muddy water. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Senkos are deadly around shallow shoreline cover such as stumps, laydown trees, and patchy grass, requiring casts directly to the cover. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Bass typically move to cover in 8 to 12 feet of water to recuperate and feed on easy prey after spawning. (8 to 12 feet) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- Fishing around dock pilings and laydowns during the post-spawn can provide some of the best fishing of the year. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- The technique works well when larger bass are guarding fry in the shallows and treat the bait as an intruder. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/)
- Soft plastic stick baits like Senkos are highly effective for catching large bass in Florida. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Winter is a popular time for Florida bass fishing, with many fish bedding from November to February. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Florida bass are sensitive to cold, and a single cold night can drastically drop water temperatures and shut down the bite. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Anglers should schedule winter fishing days during a warming trend with nightly lows stabilizing in the 60s. (60s Fahrenheit) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- High winds create rough fishing conditions on flat Florida lakes due to a lack of terrain to block the wind. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Bass in Florida prefer sunny weather conditions for optimal activity. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)

> [!evidence]- Source wording (verbatim, verified against the page)
> - works best for me in clear water, but I catch bass with it in stained water, too (majorleaguefishing.com)
> - In cold water, a natural, slack line fall is likely the most effective way to fish it. (outdoorlife.com)
> - the weightless wacky worm is a great alternative for picking apart areas when the fish are lethargic, spooky, or unwilling to chase. (tacklewarehouse.com)
> - Most often, I use it where the fish have been hammered and have seen about every other lure there is. (majorleaguefishing.com)
> - Newby casts the Senko to any shallow cover that holds bass, such as visible aquatic vegetation, laydowns, boat docks and submerged grass that tops out as deep as 6 feet or so beneath the surface. (majorleaguefishing.com)
> - The weightless Texas rig is an all-day tactic that works best in clear to somewhat stained water. It’s not as effective in muddy water. (fieldandstream.com)
> - No matter how you rig them, these worms are deadly around shallow shoreline cover, such as stumps, laydown trees, and patchy grass. Cast right to the cover, not past it. (fieldandstream.com)
> - the bass head to the first piece of cover they can find in 8 to 12 feet of water to recuperate and feed on easy prey. (outdoorlife.com)
> - That’s why fishing a wacky rig during the post spawn around dock pilings and laydowns can be some of the best fishing you’ll experience all year. (outdoorlife.com)
> - When your bait approaches the small school of baby bass, the fry-guarding bigger bass will treat the bait like an intruder and eat it to protect their offspring. (outdoorlife.com)
> - Soft plastic stick baits like Senkos have boated countless big bass in Florida for me over the years. (fieldandstream.com)
> - From November to February, non-resident anglers pour into the state to escape the cold and pursue bass that are often bedding. (fieldandstream.com)
> - A lot of the water in Florida is shallow, so just a single cold night, or especially two, can drop the water temperatures drastically and shut the bite down. (fieldandstream.com)
> - If you’re looking to schedule a day to go fishing in the winter, try to go a few days into a warming trend, looking for nightly lows to stabilize in the 60s before hitting the water. (fieldandstream.com)
> - High winds make for rough fishing on the flat lakes scattered throughout the state. With little terrain to block the wind, beware of big waves on the water. (fieldandstream.com)
> - A little cloud cover and a nice breeze aren’t a bad thing, but the bass like it sunny in Florida. (fieldandstream.com)

## Florida notes

- Senkos are listed as a staple soft plastic lure for Florida bass fishing across all seasons. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Wacky Senkos are a recommended technique for Lake Kissimmee in Florida during spring. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Soft Plastics (Florida Staple) When: All seasons, adaptable to multiple rigs. How: Texas-rigged worms , Senkos wacky-style, or Carolina rigs for deeper structure. (fishusa.com)
> - Lake Kissimmee is part of the Kissimmee Chain and features massive vegetation lines, offshore hydrilla patches, and classic Florida spawning bays. The go-to spring pattern is targeting spawning flats with wacky Senkos and weightless flukes. (fishusa.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The core of this technique relies on deception rather than aggression. You cast the bait into the cover and let it settle, allowing the worm to drift with the current or sit motionless on the bottom. This stationary presentation mimics a wounded or resting prey item that poses no threat to a nearby predator. Bass in clear water often inspect such objects closely, swimming over them to assess the situation. The lack of immediate movement triggers a curious response, leading the fish to hold the bait in its mouth for a taste. This behavior is particularly effective when fish are pressured or lethargic, as they are unwilling to chase a moving lure but will strike at something that appears vulnerable and easy to consume.
>
> The visual appeal of the bait is critical to this process. A straight-tail stickbait exhibits subtle, erratic movements when you apply a slight twitch, which contrasts with the static periods of rest. This combination of stillness and sudden, small bursts of action creates a compelling profile that stands out against the background of grass or wood. The natural fall of the worm, aided by its salt content, further enhances its appeal by mimicking the sinking motion of a real baitfish. You must watch the line closely during these pauses, as the strike often manifests as a subtle jump or slackening rather than a heavy pull. This requires a high level of sensitivity and patience from the angler.
>
> Timing the presentation is essential for success. Allowing the bait to sit for extended periods, sometimes up to two minutes, gives the bass ample time to commit to the strike. This is especially true in cold water, where the metabolism of the fish slows down, and they require more time to process the bait. The technique works best when the bass are holding in shallow cover, such as laydowns or grass edges, where they can easily intercept the stationary bait. By avoiding constant movement, you reduce the risk of spooking the fish and increase the likelihood of a strike. This method capitalizes on the natural feeding behavior of bass, which often prefer to ambush prey rather than actively pursue it.
>
> ### Building the setup
>
> Start by selecting a five-inch Senko or a similar stickbait, as this length provides the ideal balance of profile and action for shallow water. For a Texas rig, thread a light one-quarter-ounce bullet sinker onto your line before attaching the hook, ensuring the weight stays tight against the head to prevent the worm from rolling. If you prefer a wacky rig, thread a size three or four offset hook through the worm's midsection, using a simple clinch knot to secure the line without adding bulk that might spook wary fish. An O-ring rig offers another durable option; spread a one-quarter-inch inside diameter ring with pliers and slip the hook underneath so it is belted at the eye, which keeps the bait intact during multiple strikes. This setup allows the worm to fall naturally, a critical factor for attracting bass that are hesitant to chase.
>
> The choice of hook size directly influences the sinking speed, allowing you to match the presentation to the depth and mood of the fish. A Gamakatsu Finesse Weedless hook is particularly effective for wacky rigs in dense cover because its built-in weedguard reduces hang-ups. When you are ready to test the rig, cast it into clear water and watch the bait's trajectory. If the worm rolls over during twitches, the rig is not straight, which causes major line twist and an unnatural presentation. Adjust the hook alignment until the bait runs true, ensuring it exhibits the erratic movements that trigger strikes. This attention to detail ensures the worm mimics a natural prey item rather than a tangled piece of plastic.
>
> Remember that the standard wacky rig often fails because the hook can rip through the bait after a single catch, so consider the durability of your setup. Using a high-salt-content stickbait like the Gary Yamamoto Senko adds action and increases the fall rate, making the presentation more appealing. The weightless nature of the rig is essential, as it allows the worm to drift and settle into the strike zone where bass hold. By keeping the profile slim and the rig clean, you present a believable lure that encourages bass to take a taste, especially in pressured waters where fish are looking but not chasing.
>
> ### Choosing the gear
>
> A six-foot ten-inch to seven-foot medium action spinning rod is the backbone of this technique, providing the sensitivity needed to detect slack-line strikes. This length allows for long, accurate casts into shallow cover such as laydowns and grass edges, where bass often hold. The medium action gives you enough power to set the hook firmly when the line jumps, yet remains sensitive enough to feel the subtle movements of the worm. Pair this rod with a lightweight spinning reel that has a high-speed gear ratio, which helps you quickly pick up slack after a bite. This combination ensures that you can react instantly to the small line jumps that indicate a strike, rather than waiting for a heavy pull that may never come.
>
> Line choice is critical for maintaining sensitivity and visibility. Bright braid is recommended because it helps you see the small line jump on slack-line bites, which are often the only sign of a strike. If you prefer monofilament or fluorocarbon, choose a light six to eight pound test to offer the stretch and invisibility required in clear water. Filling the reel only two-thirds full minimizes line twist by preventing the line from popping off the spool in coils, a common issue with lighter lines. This attention to line management ensures that your presentation remains smooth and natural, reducing the chance of spooking fish that are already wary.
>
> Weight control is achieved through the rig itself, with a very small split shot added to the line twelve inches above the hook if you need to control depth. This allows you to keep the worm in the strike zone without adding significant weight that would alter its natural fall. The weightless setup ensures that the worm drifts and settles into the cover, where bass are likely to ambush it. By balancing the rod, reel, and line, you create a system that is both sensitive and powerful, allowing you to detect and land fish that are hesitant to commit to a strike. This gear setup transforms a simple worm into a deadly tool for catching bass in shallow, pressured waters.
>
> ### Working the bait
>
> You cast the weightless Senko directly into the cover, letting it drop freely on controlled slack line. The goal is to let the bait quiver on the bottom or rest in the grass for long pauses, often thirty to forty-five seconds at a time. During these rests, you hold the rod level and point it toward the bait, keeping tension off the line so the worm settles naturally. Bass often swim over the presentation, look at it, and eventually take a taste, so you must watch the line closely for small jumps rather than feeling for a heavy pull. Bright braid helps you see these subtle movements, especially when the water is clear and the fish are wary. If the initial presentation is ignored, you can gently twitch the rod tip to make the worm shoot sideways, or perform a slow lateral sweep to mimic a fleeing baitfish. These actions trigger reflex strikes from bass that are unwilling to chase but will react to sudden movement. If no strike occurs after a couple of twitches, you should reel the worm in quickly to try new cover, avoiding overfishing the same spot. The retrieve involves dropping the bait slowly to let it quiver, then pulling it ahead and letting it fall again, creating a consistent cadence that keeps the bait in the strike zone. Depth control is achieved by adding a very small split shot twelve inches above the hook, which helps manage the sink rate without adding significant weight. This setup allows the Senko to fall naturally and attract bass that are holding tight to the bottom or the edges of the grass. When you see the line jump, respond with a hard hookset, but be gentle enough to avoid snapping the thin line or pulling the hook out of the soft body. The key is to let the bass hook itself, as setting the hook too hard often results in lost fish. By varying your actions throughout the day, you keep the presentation fresh and effective against pressured fish that have seen similar lures before.
>
> ### Reading conditions
>
> The Senko dead-stick technique works best in clear to somewhat stained water, where the natural movement of the worm is visible to the bass. In muddy water, the presentation is less effective because the fish cannot see the subtle quiver that triggers their strike. During the pre-spawn, spawn, and post-spawn seasons, bass are often holding in shallow cover, making this technique highly effective. In the winter, bass are sensitive to cold, and a single cold night can drastically drop water temperatures and shut down the bite. Therefore, you should schedule your fishing days during a warming trend with nightly lows stabilizing in the 60s Fahrenheit. Cold water temperatures favor this slow presentation because bass metabolism slows and they stop chasing, preferring to ambush stationary bait. High winds create rough fishing conditions on flat lakes due to a lack of terrain to block the wind, so you should avoid fishing in such conditions. Bass prefer sunny weather for optimal activity, so clear skies and calm winds are ideal for this technique. The weightless wacky worm is a pick for lethargic, spooky bass unwilling to chase, especially when they are heavily pressured. In clear water, you can use a 6'10" to 7' medium spinning rod to work the wacky rig with precision. The high salt content in Gary Yamamoto Senko stick baits adds action and increases the fall rate, making them more attractive to bass. By adjusting your presentation to the conditions, you can keep the bait in the strike zone and trigger strikes from bass that are holding tight to the cover. The key is to be patient and allow the worm to sit motionless for up to two minutes before retrieving, giving the bass time to inspect and strike.
>
> ### Cover and structure
>
> Senkos are deadly around shallow shoreline cover such as stumps, laydown trees, and patchy grass, requiring casts directly to the cover. Grass tops about six feet down are ideal for this technique, as the bass hold tight to the edges and ambush the stationary bait. You should cast to the laydowns, docks, and shallow-grass, letting the worm fall off the grass edge and settle in the strike zone. Over submerged grass, you repeat the sweep and dead-stick until the bait falls off the grass edge, ensuring it is in the right position to trigger strikes. Bass typically move to cover in eight to twelve feet of water to recuperate and feed on easy prey after spawning, so you should target these areas during the post-spawn. Fishing around dock pilings and laydowns during the post-spawn can provide some of the best fishing of the year, as the bass are actively feeding and holding tight to the structure. The technique works well when larger bass are guarding fry in the shallows and treat the bait as an intruder, making them more likely to strike. You should avoid open water or deep, muddy areas where the bass are not holding tight to the cover. The weightless Texas rig works best in clear to somewhat stained water and is less effective in muddy water, so you should skip these areas. By focusing on the right cover and structure, you can keep the bait in the strike zone and trigger strikes from bass that are holding tight to the cover. The key is to cast directly to the cover and let the worm settle naturally, giving the bass time to inspect and strike.
>
> ### Mistakes and fixes
>
> The most frequent error involves setting the hook with excessive force. Because the Senko is a soft, salt-infused plastic, a violent strike often snaps the thin line or pulls the hook completely through the body, leaving you with a ruined bait and a lost fish. The correct approach is to let the bass hook itself. When you see the line jump or slacken, apply a firm but controlled lift of the rod tip rather than a hard yank. This gentle action secures the fish while preserving the integrity of the worm for future casts. If you find your bait is getting destroyed after a single catch, switch to an O-ring rig. By slipping a small ring around the worm’s midsection and securing the hook beneath it, you create a durable anchor point that withstands multiple strikes without tearing the plastic apart.
>
> Another critical mistake is failing to watch the line during pauses. Since the bait is weightless and moves slowly, strikes rarely feel like a heavy pull. Instead, they often manifest as a subtle slackening or a small jump in the line. If you are not staring at the line, you will miss these cues entirely. To fix this, hold your rod tip low and parallel to the water surface, keeping tension off the line so the bait can drift naturally. Use bright braid if possible, as it makes these small line movements easier to spot against the water’s surface. This visual focus is essential for detecting the subtle signs that a bass is taking the bait.
>
> Rigging the worm incorrectly also leads to failure. If the Senko is not aligned perfectly straight on the hook, it will roll over during twitches, causing significant line twist and a unnatural presentation. Before casting, ensure the worm is straight and the hook is seated properly. For Texas rigs, use a light bullet sinker to keep the bait in the strike zone without dragging it through the cover. If the worm is rolling, adjust your hook size or alignment. A straight, natural fall is what attracts the bass, so any deviation from this profile reduces your chances of a strike. Take a moment to check your rig before each cast to ensure the bait is presenting exactly as intended.
>
> ### Adjusting when it is not working
>
> When the bite dries up, the first adjustment should be to your presentation speed and motion. If the bass are ignoring the bait, try varying your retrieve. Instead of just dead-sticking, add a slow sideways sweep or a couple of gentle twitches between rests. This mimics a fleeing baitfish and can trigger a reaction strike. If the fish are still unresponsive, experiment with a hot-crank, pulling the worm several feet to provoke a reflex strike. Changing the action of the bait is often the quickest way to re-engage fish that have become wary of a static presentation.
>
> Next, consider adjusting the size and type of your hook. A larger hook can slow the sinking speed of the Senko, keeping it in the strike zone longer. Conversely, a smaller hook allows for a faster fall, which might be necessary if the fish are holding deeper. You can also switch between a Texas rig and a wacky rig. The wacky rig, with its hook through the midsection, offers a different profile and movement pattern that might appeal to fish that are ignoring the Texas-rigged bait. Pay attention to how the bait falls and moves, and adjust your hook size to match the depth and mood of the fish.
>
> If changing the motion and rig does not yield results, move to a new location. Overfishing a single spot can spook the fish, so if you do not see a rise after a couple of twitches, reel in quickly and try new cover. Look for different types of structure, such as laydowns, docks, or grass edges. The bass are likely holding in a different area, and moving your presentation to a fresh spot can often trigger a bite. Do not stick to one motion or one location; be willing to adapt your approach throughout the day. By systematically changing your speed, rig, and location, you increase your chances of finding the right combination that triggers a strike.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Stained water changes the visual dynamic of dead-sticking because bass rely less on long-distance sight and more on vibration and proximity. While clear water allows a worm to be seen from a distance, tannic or tea-colored conditions compress the strike zone right up to the cover. You are fishing for fish that are holding tight against grass edges or laydowns, waiting for something to come to them. The weightless nature of the Senko becomes critical here, as it allows the bait to drift naturally through the stained column without dragging unnaturally. When you cast into these areas, the goal is to let the worm settle into the strike zone where the bass are ambushing. The lack of long-range visibility means you must place the bait precisely, often directly on top of the grass or against the wood, to trigger a defensive or reflexive response. This proximity compensates for the reduced light penetration, ensuring the fish feel the presence of the bait before they see it clearly.
>
> The interaction between the bait and the cover is where the technique finds its rhythm in these conditions. Grass edges and submerged wood create turbulent micro-currents and visual noise that can spook fish if the presentation is too aggressive. A slow, deliberate approach allows the worm to quiver in the water column, mimicking a struggling baitfish that has been caught in the vegetation. The erratic movement of a straight-tail Senko is particularly effective here, as it creates a subtle wake that draws curious bass out from the dense cover. You should let the bait rest for extended periods, allowing it to sink into the grass or hang just above the bottom. This patience is key, as pressured fish in stained water are often wary and will investigate the bait only when it appears completely at ease. The stillness of the presentation contrasts with the chaotic environment of the grass, making the worm stand out as a vulnerable target.
>
> Adjusting your retrieve to match the water clarity requires a shift in how you interpret bites. In stained water, the line may not show the same subtle jumps as in clear conditions, so you must rely on feel and visual cues from the rod tip. A slight bend or a sudden slackening of the line often indicates a strike, rather than the heavy pull associated with aggressive chasing. You should be prepared to set the hook with a firm but controlled motion, as the soft body of the Senko can be damaged by overly aggressive strikes. The goal is to hook the fish securely without tearing the bait, allowing you to continue fishing the same spot. This methodical approach ensures that each presentation is as natural as possible, increasing the likelihood of a strike from fish that are holding tight to their cover in the stained water.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Using a size 3 or 4 offset hook typically keeps the bait profile slim enough for wary fish. *(judge: plausible)*
> - A simple clinch knot secures the line to the hook eye without adding bulk that spooks bass. *(judge: plausible)*
> **Gear**
> - A 6.5 to 7-foot medium-light rod typically provides the sensitivity needed to detect slack-line strikes. *(judge: plausible)*
> - Light 6 to 8 pound test monofilament or fluorocarbon line usually offers the stretch and invisibility required. *(judge: plausible)*
> - Small split-shot weights are often omitted entirely to maintain the weightless, natural drift of the worm. *(judge: supported)*
> **Retrieve**
> - Hold the rod tip low and parallel to the water to keep tension off the line during pauses. *(judge: supported)*
> - A slow, lateral sweep of the rod tip mimics a fleeing baitfish and triggers reaction strikes. *(judge: supported)*
> - Watch for a sudden slackening of the line rather than a heavy pull to identify the strike. *(judge: supported)*
> **Mistakes**
> - Setting the hook too hard often snaps the thin line or pulls the hook out of the soft body. *(judge: plausible)*
> - Reeling constantly prevents the worm from settling into the strike zone where bass hold. *(judge: plausible)*
> - Using heavy line reduces sensitivity, making it difficult to feel the subtle slack-line bites. *(judge: supported)*
> **Conditions**
> - This technique shines in clear water where bass can see the natural movement of the worm. *(judge: supported)*
> - Cold water temperatures favor this slow presentation because bass metabolism slows and they stop chasing. *(judge: supported)*
> - Heavy cover like grass mats provides the ambush points where bass wait for this stationary bait. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-big-bite-baits-trick-stick|Big Bite Baits Trick Stick]]
- [[cat-gary-yamamoto-senko|Gary Yamamoto Senko]]
- [[cat-strike-king-3x-zero-sinking-stick-worm|Strike King 3X Zero Sinking Stick Worm]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-3x-zero-sinking-stick-worm-01-bama-craw.webp\|140]]<br>[[cat-strike-king-3x-zero-sinking-stick-worm|Strike King 3X Zero Sinking Stick Worm]] |  |  |

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, shallow-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, shallow-grass, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-grandin|Lake Grandin]] (cited cover: docks, grass-edges, shallow-grass)

## Field protocols (AI-generated)

- [[proto-dead-sticking|Dead Sticking protocols]]
- [[proto-senko-stickbait|Senko Style Stickbait protocols]]
- [[proto-follow-up-baits|Follow-Up Baits for Missed Strikes protocols]]

## Related techniques

- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-stickworm-skipping|Stickworm Skipping Under Docks]]
- [[tech-neko-rig|Neko Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-split-shot-rig|Split Shot / Mid-Strolling]]

> [!attention]- Not found / dropped
> - Wired2Fish deadsticking-for-winter and Game & Fish deadstick pieces (403)
> - explicit temperature thresholds
> - forage claims

> [!methodology-and-sources]- Sources
> - Field & Stream: Wacky-style weighted Senko tactics: https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics (quality: medium)
> - Major League Fishing: Rules of the soft stick: https://majorleaguefishing.com/?p=144775 (quality: high)
> - Major League Fishing: unweighted Senko article: https://majorleaguefishing.com/?p=157861 (quality: high)
> - Outdoor Life: 6 of the Best Ways to Rig a Senko (Bassmaster pro): https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/ (quality: medium)
> - Outdoor Life: How to Fish a Wacky Rig: https://www.outdoorlife.com/fishing/how-to-fish-a-wacky-rig/ (quality: medium)
> - Tackle Warehouse: Weightless Wacky Worm Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html (quality: high)
> - fieldandstream.com: https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth (quality: medium)
> - bassonline.com: https://bassonline.com/successful-fall-bass-fishing-florida/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)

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

